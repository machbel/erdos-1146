"""Upper bounds from an explicit STRUCTURED family S*(K) of atoms (rigorous like any other nu; cheap for large K).

S*(K) (all reduced mod 1 and reflected into [1/M, 1/2]; M = 2^K, beta = log2 3):
  (1) k/h,  h = 2^i 3^j <= 4M,  k in KS (small numerators coprime to 6);
  (2) "dyadic staircase atoms"  theta = k (3^-b0 mod 2^L) / 2^i,  1 <= L <= i <= K, b0 = ceil((K + c - i)/beta), c in CS, k in K2:
          theta is a dyadic rational (so f_h = 0 for a >= i), theta < k 2^(L-i) is small, and
          theta = k/(2^i 3^b0) + m/(2^(i-L) 3^b0):  within k 2^-(K+c) of a fraction with denominator 2^(i-L) 3^b0;
          L = i: the bad set is the rectangle a < i, b < b0;  L = 0 would be 2^-i.
  (3) the mirror family  theta = k (2^-a0 mod 3^L) / 3^j,  a0 = K + c - ceil(beta j);
  (4) n/(8M), 8 <= n <= 512;
  (5) k/2^i (k odd < 2^12) and k/3^j (k < 3^7), all i, j with denominator <= 4M.
The LP  min_nu max_h int f_h dnu  over nu supported on S*(K) is solved by cutting planes; the separation oracle is
the exhaustive evaluation of F_mu on S*(K), so the result U*(K) is the exact optimum over S*(K) (up to `gap`).
lambda(2^K, 1) <= U(K) <= U*(K).   usage: python ubstruct.py K [tl=1800] [gap=1e-4] [cs=0,2,4,6]
Output certs/struct_K{K}.json (same format as ub3.py: verify_ub.py and ub_check3.py apply)."""
import sys, os, json, time, math
import numpy as np
import mpk
from ub3 import Prob, HERE
from ubfam import lp_loop

BETA = math.log2(3)


def family(pr, CS, KS=(1, 5, 7, 11, 13, 17, 19, 23), K2=(1, 3, 5, 7, 9, 11, 13, 27), mode='full'):
    """mode 'full': S*(K);  's1': {1/h: h = 2^i 3^j <= M};
    'three': {2^-s} u {3^-j} u {rectangle atoms (3^-b0 mod 2^i)/2^i and (2^-a0 mod 3^j)/3^j, c in CS} u {n/(8M)}"""
    K = pr.K; P = pr.P; S = set()
    def add(N):
        N = pr.reflect(N)
        if pr.lo <= N <= pr.hi:
            S.add(N)
    if mode == 's1':
        for i in range(0, K + 1):
            for j in range(0, pr.bmax + 1):
                h = (1 << i) * 3 ** j
                if 2 <= h <= (1 << K):
                    add((1 << P) // h)
        return sorted(S)
    if mode == 'three':
        for i in range(1, K + 1):
            add(1 << (P - i))
            for c in CS:
                b0 = max(0, math.ceil((K + c - i) / BETA))
                add(pow(3, -b0, 1 << i) << (P - i))
        j = 1
        while 3 ** j <= (1 << K):
            q = 3 ** j
            add((1 << P) // q)
            for c in CS:
                a0 = max(0, K + c - math.ceil(BETA * j))
                add((pow(2, -a0, q) << P) // q)
            j += 1
        for n in range(8, 513):
            add(n << (P - K - 3))
        return sorted(S)
    for i in range(0, K + 3):
        for j in range(0, pr.bmax + 3):
            h = (1 << i) * 3 ** j
            if 2 <= h <= (1 << (K + 2)):
                for k in KS:
                    add((k << P) // h)
    for i in range(1, K + 1):
        for c in CS:
            b0 = max(0, math.ceil((K + c - i) / BETA))
            inv = pow(3, -b0, 1 << i)
            for L in range(1, i + 1):
                u = inv & ((1 << L) - 1)
                for k in K2:
                    add(((k * u) % (1 << L)) << (P - i))
    j = 1
    while 3 ** j <= (1 << K):
        q = 3 ** j
        for c in CS:
            a0 = max(0, K + c - math.ceil(BETA * j))
            inv = pow(2, -a0, q)
            for L in range(1, j + 1):
                m = 3 ** L
                v = inv % m
                for k in (1, 2, 4, 5):
                    add((((k * v) % m) << P) // q)
        j += 1
    for n in range(8, 513):
        add(n << (P - K - 3))
    for i in range(1, K + 3):                       # (5) small numerators on the axes
        for k in range(1, 1 << 12, 2):
            add((k << P) >> i)
    j = 1
    while 3 ** j <= (1 << (K + 2)):
        for k in range(1, 3 ** 7):
            if k % 3:
                add((k << P) // 3 ** j)
        j += 1
    return sorted(S)


def run(K, tl=1800.0, gap=1e-4, CS=(0, 2, 4, 6), log=print, f32=False, K2=(1, 3, 5, 7, 9, 11, 13, 27), maxnew=1500, tag='', mode='full'):
    t0 = time.time()
    pr = Prob(K); nc = len(pr.cols)
    fam = family(pr, CS, K2=K2, mode=mode)
    def rows(Ns):
        if not f32:
            return pr.rows(Ns)
        return np.vstack([pr.rows(Ns[q:q + 100]).astype(np.float32) for q in range(0, len(Ns), 100)])
    V = mpk.limbs_matrix_fast(fam, pr.nl); n = len(fam)
    log(f"struct K={K}: |T|={nc}, family of {n} atoms (c in {CS}) [{time.time()-t0:.0f}s]")
    rng = np.random.default_rng(1)
    start = set(rng.choice(n, size=min(n, maxnew), replace=False).tolist())
    rowidx = sorted(start)                      # indices into fam of the rows held
    A = rows([fam[i] for i in rowidx])
    cact = np.zeros(nc, dtype=bool); ract = np.ones(len(rowidx), dtype=bool)
    cact[rng.choice(nc, size=min(nc, 2000), replace=False)] = True
    for a in range(K + 1): cact[pr.index[(0, a)]] = True
    for b in range(pr.bmax + 1): cact[pr.index[(b, 0)]] = True
    I2 = np.full(n, -1, dtype=np.int64); S1 = np.ones(n, dtype=np.int64); I1 = np.arange(n, dtype=np.int64)
    fn = os.path.join(HERE, 'certs', f"{'struct' if mode == 'full' else mode}_K{K}{tag}.json")
    it = 0
    while True:
        it += 1
        t, mu, nu, s, slack, rounds, lpok = lp_loop(A, ract, cact, nc)
        U = float(s.max())
        cact = (mu > 0) | (s > t - 0.02)
        sb, sa, sw = pr.support(mu)
        o = np.argsort(-sw)
        thr = (1 - gap) * t
        Fv = mpk.combo_F(V, I1, I2, I2, S1, S1, pr.P, K, sb[o].astype(np.int64), sa[o].astype(np.int64), sw[o].copy(), int(sb.max()), thr)
        have = set(rowidx)
        viol = [q for q in np.argsort(Fv)[:4000] if Fv[q] < thr and q not in have]
        minF = float(Fv.min())
        log(f"  it={it} rows={len(rowidx)} cols={int(cact.sum())} LP={t:.6f} U={U:.6f} supp(nu)={int((nu>0).sum())} violators={len(viol)} min/LP={min(minF, t)/t:.5f} [lp rounds {rounds}; {time.time()-t0:.0f}s]")
        nz = np.nonzero(nu > 0)[0]
        exact = bool(lpok and not viol)
        out = dict(K=K, P=pr.P, family=mode, CS=list(CS), nfam=n, LP=t, U_float=U + 1e-9, ratio=min(minF, t) / t, minF=minF, exact=exact,
                   time=time.time() - t0, nu=[[format(fam[rowidx[i]], 'x'), float(nu[i])] for i in nz],
                   mu=[[int(pr.cola[i]), int(pr.colb[i]), float(mu[i])] for i in np.nonzero(mu > 0)[0]])
        json.dump(out, open(fn, 'w'))
        if not viol or time.time() - t0 > tl:
            break
        # keep only the rows that matter (the family is scanned exhaustively at every iteration)
        keep = np.nonzero((nu > 0) | (slack < 0.01))[0]
        A = A[keep]; rowidx = [rowidx[i] for i in keep]
        new = viol[:maxnew]
        A = np.vstack([A, rows([fam[q] for q in new])]); rowidx += [int(q) for q in new]
        ract = np.ones(len(rowidx), dtype=bool)
    log(f"RESULT struct K={K}: U*={U:.6f} LP={t:.6f} exact optimum over the family={exact} atoms={len(nz)} time={time.time()-t0:.0f}s")


if __name__ == '__main__':
    kw = dict(a.split('=', 1) for a in sys.argv[2:])
    run(int(sys.argv[1]), tl=float(kw.get('tl', 1800)), gap=float(kw.get('gap', 1e-4)),
        CS=tuple(int(x) for x in kw.get('cs', '0,2,4,6').split(',')), log=lambda s: print(s, flush=True),
        f32=bool(int(kw.get('f32', 0))), K2=tuple(int(x) for x in kw.get('k2', '1,3,5,7,9,11,13,27').split(',')),
        maxnew=int(kw.get('maxnew', 1500)), tag=kw.get('tag', ''), mode=kw.get('mode', 'full'))
