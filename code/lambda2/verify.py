"""Independent verification of the certificates in certs/.

usage: python verify.py [--iv KMAX] K:lw [K:lw ...]      (or "all")

(1) Upper bound.  For the stored measure nu = sum_j nu_j delta_{p_j/q_j} the script checks that every p_j/q_j lies
    in [omega/M, 1/2] (exact rationals) and evaluates
          U_iv = max_{h in T_M} sum_j nu_j 4 sin^2(pi ((h p_j) mod q_j) / q_j) / sum_j nu_j
    in mpmath interval arithmetic (the residue is exact; everything after it is an interval).
    The upper end of U_iv is a rigorous upper bound for lambda(M, omega).
(2) Lower bound.  The branch and bound of core.py is run again on the stored mu_cert and the stored L
    (different random order of the subtrees).
(3) With --iv KMAX, for K <= KMAX a second, completely separate branch and bound is run: pure Python, exact
    rational endpoints, mpmath interval arithmetic for the sines, endpoint bound only.  It does not share
    code with core.py.
"""
import sys, json, glob, os, time
from fractions import Fraction
import numpy as np
from mpmath import iv, mp
from core import Problem

HERE = os.path.dirname(os.path.abspath(__file__))
iv.prec = 80


def upper_iv(cert):
    K, lw = cert['K'], cert['lw']
    P = Problem(K, lw)
    lo = Fraction(1, 1 << (K - lw))
    nus = []
    for p, q, w in cert['nu']:
        p = int(p); q = int(q)
        assert lo <= Fraction(p, q) <= Fraction(1, 2), "theta outside the domain"
        assert w > 0
        nus.append((p, q, iv.mpf(w)))
    tot = sum(w for _, _, w in nus)
    best = iv.mpf(0); bh = None
    ub = 0
    for h in P.hs:
        s = iv.mpf(0)
        for p, q, w in nus:
            r = (h * p) % q
            s += w * 4 * iv.sin(iv.pi * iv.mpf(r) / iv.mpf(q)) ** 2
        s = s / tot
        if float(s.b) > ub:
            ub = float(s.b); bh = h
    # round up
    return float(np.nextafter(ub, 2 * ub)), bh


def lower_iv(cert, L):
    """separate interval branch and bound; returns (ok, nodes)"""
    K, lw = cert['K'], cert['lw']
    lo = Fraction(1, 1 << (K - lw)); half = Fraction(1, 2)
    mus = [((1 << a) * 3 ** b, iv.mpf(w)) for a, b, w in cert['mu_cert']]
    tot = sum(w for _, w in mus)
    Liv = iv.mpf(L) * tot.b          # compare  sum_h mu_h f_h >= L * (sum mu_h)   (unnormalised)
    Lf = Liv.b
    four = iv.mpf(4)
    def f(x):                        # x exact Fraction in [0,1]
        return four * iv.sin(iv.pi * iv.mpf(x.numerator) / iv.mpf(x.denominator)) ** 2
    stack = [(Fraction(0), Fraction(1, 2))]
    nodes = 0
    while stack:
        t0, w = stack.pop()
        t1 = t0 + w
        if t1 <= lo or t0 >= half:
            continue
        nodes += 1
        a0 = max(t0, lo); a1 = min(t1, half)       # clip to the domain (exact)
        s = iv.mpf(0)
        for h, m in mus:
            l = h * (a1 - a0)
            if l >= 1:
                continue
            y = (h * a0) % 1
            if y + l >= 1:
                continue
            v0 = f(y); v1 = f(y + l)
            s += m * min(v0.a, v1.a)
        if s.a >= Lf:
            continue
        if w.denominator > (1 << (K + 40)):
            return False, nodes
        stack.append((t0 + w / 2, w / 2)); stack.append((t0, w / 2))
    return True, nodes


def load_mu(P, lst):
    pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
    mu = np.zeros(P.nT)
    for a, b, w in lst:
        mu[pos[(a, b)]] = w
    return mu


if __name__ == '__main__':
    args = sys.argv[1:]
    ivmax = 0
    MAXRERUN = 2.5e8
    if args and args[0] == '--iv':
        ivmax = int(args[1]); args = args[2:]
    if args == ['all'] or not args:
        files = sorted(glob.glob(os.path.join(HERE, 'certs', 'cert_K*_w*.json'))
                       + glob.glob(os.path.join(HERE, 'certs', 'ladder_K*_w*.json')),
                       key=lambda s: (int(s.split('_K')[1].split('_')[0]), s))
    else:
        files = [os.path.join(HERE, 'certs', a if a.endswith('.json') else f'cert_K{a.split(":")[0]}_w{a.split(":")[1]}.json') for a in args]
    for fn in files:
        cert = json.load(open(fn))
        K, lw = cert['K'], cert['lw']
        t0 = time.time()
        U, bh = upper_iv(cert)
        msg = f"{os.path.basename(fn)}: K={K} omega=2^{lw}: U_iv={U:.9f} (stored U={cert['U']:.9f}, ok={U <= cert['U']})"
        if cert.get('L') is not None:
            P = Problem(K, lw)
            mu = load_mu(P, cert['mu_cert'])
            if (cert.get('cert_nodes') or 0) <= MAXRERUN:
                r = P.bnb(mu, cert['L'], seed=12345)
                msg += f"; L={cert['L']:.9f} re-certified={r['certified']} (nodes {r['nodes']})"
            else:
                msg += f"; L={cert['L']:.9f} (not re-run: {cert['cert_nodes']} nodes)"
            if K <= ivmax:
                ok, nodes = lower_iv(cert, cert['L'] * (1 - 1e-6))
                msg += f"; interval B&B: {ok} (nodes {nodes})"
        print(msg + f"  [{time.time()-t0:.0f}s]", flush=True)
