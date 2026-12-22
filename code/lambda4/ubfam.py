"""Upper bounds from STRUCTURED dual measures only (rigorous for the same reason as any other nu):
   U_1(K) = min over probability measures nu on S_1 = {1/(2^i 3^j): 2 <= 2^i 3^j <= M} of max_h int f_h dnu,
   U_2(K) = the same on S_2 = S_1 u {+-1/h1 +- 1/h2 mod 1 in [1/M, 1/2]: h1 != h2, 2 <= h = 2^i 3^j <= 4M}.
lambda(2^K,1) <= U(K) <= U_2(K) <= U_1(K).  For S_2 the separation oracle is the EXHAUSTIVE scan of all pairs
(mpk.combo_F), so the LP value is the exact optimum over S_2 up to the tolerance `gap` (float arithmetic).
The atoms are stored as floor(2^P theta) / 2^P (the certified number is for these rounded atoms).
usage: python ubfam.py K r [tl=1200] [gap=1e-5]   ->  certs/fam{r}_K{K}.json"""
import sys, os, json, time
import numpy as np
import mpk
from ub3 import Prob, solve_lp, HERE


def lp_loop(A, ract, cact, nc):
    rounds = 0
    while True:
        rounds += 1
        ri = np.nonzero(ract)[0]; ci = np.nonzero(cact)[0]
        t, mua, nua = solve_lp(A[np.ix_(ri, ci)].astype(np.float64))
        mu = np.zeros(nc); mu[ci] = mua
        nu = np.zeros(A.shape[0]); nu[ri] = nua
        s = nu @ A; slack = A @ mu - t
        tolp = 1e-8 if A.dtype == np.float64 else 3e-6
        badc = np.nonzero((s > t + tolp) & ~cact)[0]
        badr = np.nonzero((slack < -tolp) & ~ract)[0]
        if (len(badc) == 0 and len(badr) == 0) or rounds > 60:
            break
        cact[badc[np.argsort(-s[badc])[:800]]] = True
        ract[badr[np.argsort(slack[badr])[:1500]]] = True
    return t, mu, nu, s, slack, rounds, (len(badc) == 0 and len(badr) == 0)


def run(K, r, tl=1200.0, gap=1e-5, log=print):
    t0 = time.time()
    pr = Prob(K); nc = len(pr.cols); M = 1 << K
    u1 = [(i, j) for i in range(K + 1) for j in range(pr.bmax + 1) if 2 <= (1 << i) * 3 ** j <= M]
    cuts = sorted({(1 << pr.P) // ((1 << i) * 3 ** j) for i, j in u1})
    known = set(cuts)
    A = pr.rows(cuts)
    rng = np.random.default_rng(1)
    cact = np.zeros(nc, dtype=bool); ract = np.zeros(len(cuts), dtype=bool)
    if nc <= 2500:
        cact[:] = True; ract[:] = True
    else:
        cact[rng.choice(nc, size=2500, replace=False)] = True
        ract[rng.choice(len(cuts), size=2500, replace=False)] = True
    units = [(i, j) for i in range(0, K + 3) for j in range(0, pr.bmax + 3) if 2 <= (1 << i) * 3 ** j <= (1 << (K + 2))]
    vals = [(1 << pr.P) // ((1 << i) * 3 ** j) for i, j in units]
    V = mpk.limbs_matrix_fast(vals, pr.nl); n = len(vals)
    fn = os.path.join(HERE, 'certs', f'fam{r}_K{K}.json')
    it = 0; exact = False
    while True:
        it += 1
        t, mu, nu, s, slack, rounds, lpok = lp_loop(A, ract, cact, nc)
        U = float(s.max())
        cact = (mu > 0) | (s > t - 0.02); ract = (nu > 0) | (slack < 0.02)
        new = []; minF = t
        if r == 2:
            sb, sa, sw = pr.support(mu)
            o = np.argsort(-sw)
            tb = sb[o].astype(np.int64); ta = sa[o].astype(np.int64); tw = sw[o].copy(); bm = int(sb.max())
            thr = (1 - gap) * t
            res = []
            blk = max(1, int(4e6 // n))
            for s0 in range(0, n, blk):
                I1 = np.concatenate([np.full(n - 1 - q, q, dtype=np.int64) for q in range(s0, min(s0 + blk, n))])
                I2 = np.concatenate([np.arange(q + 1, n, dtype=np.int64) for q in range(s0, min(s0 + blk, n))])
                if len(I1) == 0:
                    continue
                I3 = np.full(len(I1), -1, dtype=np.int64)
                for sg in (1, -1):
                    S = np.full(len(I1), sg, dtype=np.int64)
                    Fv = mpk.combo_F(V, I1, I2, I3, S, S, pr.P, K, tb, ta, tw, bm, thr)
                    for q in np.nonzero(Fv < thr)[0]:
                        N = pr.reflect(vals[I1[q]] + sg * vals[I2[q]])
                        if pr.lo <= N <= pr.hi and N not in known:
                            res.append((float(Fv[q]), N))
            res.sort()
            seen = set()
            for f, N in res:
                if N not in seen:
                    seen.add(N); new.append((f, N))
            if new:
                minF = new[0][0]
        log(f"  fam{r} K={K} it={it} rows={len(cuts)} LP={t:.6f} U={U:.6f} supp(nu)={int((nu>0).sum())} violating pairs={len(new)} min/LP={minF/t:.5f} [lp rounds {rounds}; {time.time()-t0:.0f}s]")
        exact = lpok and not new
        nz = np.nonzero(nu > 0)[0]
        out = dict(K=K, P=pr.P, family=r, LP=t, U_float=U + 1e-9, ratio=minF / t, minF=minF, exact=bool(exact), time=time.time() - t0,
                   nu=[[format(cuts[i], 'x'), float(nu[i])] for i in nz],
                   mu=[[int(pr.cola[i]), int(pr.colb[i]), float(mu[i])] for i in np.nonzero(mu > 0)[0]])
        json.dump(out, open(fn, 'w'))
        if not new or time.time() - t0 > tl:
            break
        newN = [N for f, N in new[:3000]]
        A = np.vstack([A, pr.rows(newN)]); cuts += newN; known.update(newN)
        ract = np.concatenate([ract, np.ones(len(newN), dtype=bool)])
    log(f"RESULT fam{r} K={K}: U_{r}={U:.6f} LP={t:.6f} exact optimum over the family={exact} atoms={len(nz)} time={time.time()-t0:.0f}s")


if __name__ == '__main__':
    kw = dict(a.split('=', 1) for a in sys.argv[3:])
    run(int(sys.argv[1]), int(sys.argv[2]), tl=float(kw.get('tl', 1200)), gap=float(kw.get('gap', 1e-5)), log=lambda s: print(s, flush=True))
