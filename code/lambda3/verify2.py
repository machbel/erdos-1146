"""Independent verification of the certificates certs/c2_K*_D*.json written by lam2.py.

usage: python verify2.py [--new] [--old JMIN] [--iv] [--ub] FILE [FILE ...]

Claim of a certificate (K, D, L, mu_cert):  with mu^ = mu_cert / sum(mu_cert) and e_j = min(j+1+D, K) (e_j = K if
D is null),
        sum_{h <= 2^e_j} mu^(h) 4 sin^2(pi h theta) >= L    for all theta in [2^-(j+1), 2^-j],  j = 1 .. K-1,
hence  lambda(2^K, 1) >= L.
 --new       second run of the fast kernel (core2) with another root depth (s = 9 instead of 11) and another order
 --old JMIN  run of the OLD kernel core.dfs (libm sin, no inherited minorant, other grouping of the terms) on the
             octaves j >= JMIN (JMIN = 1: everything; slow)
 --iv        third, separate code path: pure Python, exact rational endpoints, mpmath interval arithmetic,
             endpoint bound only (feasible for K <= 16)
 --ub        upper bound from the stored nu in interval arithmetic (exact residues)
"""
import sys, json, os, time, math
from fractions import Fraction
import numpy as np
from mpmath import iv
import core, core2
from core import Problem, MASK64
from verify import load_mu, upper_iv

iv.prec = 80


def old_octave(P, mu, j, L, D, s=10, seed=99):
    K = P.K
    e = K if D is None else min(j + 1 + D, K)
    idx, Hhi, Hlo, hf, w = core2.weights(P, mu, None, e if e < K else None)
    s = max(1, min(s, 118 - j)); d0 = j + 1 + s
    dmax = max(min(e + 14, 120), d0)
    roots = np.arange(1 << s, 2 << s, dtype=np.uint64)
    np.random.default_rng(seed + j).shuffle(roots)
    Ns = [int(n) << (128 - d0) for n in roots]
    Rhi = np.array([(N >> 64) & MASK64 for N in Ns], dtype=np.uint64)
    Rlo = np.array([N & MASK64 for N in Ns], dtype=np.uint64)
    st, bf, ohi, olo, od, nn, un = core.dfs_many(Rhi, Rlo, d0, dmax, K, L, 1e-4, 10 ** 12, Hhi, Hlo, hf, w)
    return bool((st == 0).all()), int(nn.sum())


def iv_octave(K, D, mus, tot, j, L):
    """separate interval branch and bound on [2^-(j+1), 2^-j]; mus = [(h, iv weight)] (all terms)"""
    e = K if D is None else min(j + 1 + D, K)
    cap = 1 << e
    ms = [(h, m) for h, m in mus if h <= cap]
    Lf = (iv.mpf(L) * tot).b
    four = iv.mpf(4)
    def f(x):
        return four * iv.sin(iv.pi * iv.mpf(x.numerator) / iv.mpf(x.denominator)) ** 2
    stack = [(Fraction(1, 1 << (j + 1)), Fraction(1, 1 << (j + 1)))]
    nodes = 0
    while stack:
        t0, w = stack.pop()
        nodes += 1
        s = iv.mpf(0)
        for h, m in ms:
            l = h * w
            if l >= 1:
                continue
            y = (h * t0) % 1
            if y + l >= 1:
                continue
            s += m * min(f(y).a, f(y + l).a)
        if s.a >= Lf:
            continue
        if w.denominator > (1 << (K + 40)):
            return False, nodes
        stack.append((t0 + w / 2, w / 2)); stack.append((t0, w / 2))
    return True, nodes


if __name__ == '__main__':
    args = sys.argv[1:]
    do_new = do_iv = do_ub = False; jold = None
    while args and args[0].startswith('--'):
        a = args.pop(0)
        if a == '--new': do_new = True
        elif a == '--iv': do_iv = True
        elif a == '--ub': do_ub = True
        elif a == '--old': jold = int(args.pop(0))
    for fn in args:
        cert = json.load(open(fn)); K = cert['K']; D = cert['D']
        P = Problem(K, 0)
        msg = f"{os.path.basename(fn)}: K={K} D={D}"
        t0 = time.time()
        rec = dict(file=os.path.basename(fn), K=K, D=D, L=cert.get('L'), profile=cert.get('profile'))
        if cert.get('L') is not None:
            mu = load_mu(P, cert['mu_cert']); L = cert['L']
            msg += f" L={L:.9f}"
            if do_new:
                ok = True; nodes = 0
                for j in range(1, K):
                    r = core2.certify_octave(P, mu, j, L, D=D, s=9, seed=1000)
                    ok &= r['certified']; nodes += r['nodes']
                msg += f"; core2 re-run (s=9): certified={ok} nodes={nodes:.3e}"
                rec['rerun_core2'] = ok; rec['rerun_nodes'] = nodes
            if jold is not None:
                ok = True; nodes = 0
                for j in range(K - 1, jold - 1, -1):
                    o, n = old_octave(P, mu, j, L, D)
                    ok &= o; nodes += n
                msg += f"; OLD kernel octaves {jold}..{K-1}: certified={ok} nodes={nodes:.3e}"
                rec['old_kernel'] = ok; rec['old_kernel_jmin'] = jold; rec['old_nodes'] = nodes
            if do_iv:
                mus = [((1 << a) * 3 ** b, iv.mpf(w)) for a, b, w in cert['mu_cert']]
                tot = sum(m for _, m in mus)
                ok = True; nodes = 0
                for j in range(1, K):
                    o, n = iv_octave(K, D, mus, tot, j, L * (1 - 1e-6))
                    ok &= o; nodes += n
                msg += f"; interval B&B: {ok} (nodes {nodes})"
                rec['interval_bnb'] = ok
        if do_ub and cert.get('nu'):
            U, bh = upper_iv(cert)
            msg += f"; U_iv={U:.9f} (float U={cert.get('U_float', float('nan')):.9f})"
            rec['U_iv'] = U
        print(msg + f"  [{time.time()-t0:.0f}s]", flush=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_log.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
