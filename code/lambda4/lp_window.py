"""(d) Windowed LP.  For theta in the octave O_j = [2^-(j+1), 2^-j] (j = 1 .. K-1) only the terms with
h <= 2^(j+1+D) are counted:
      lambda_D(K) = max_mu min_j min_{theta in O_j} sum_{h <= 2^(j+1+D)} mu(h) f_h(theta)   <=  lambda(2^K, 1).
Any mu is a probability measure on T_M and every truncated sum is <= F_mu, so a certified lower bound for the
truncated sums is a certified lower bound for lambda.  The point of the truncation: in the branch and bound for
O_j every term is resolved at depth j + D + 4, so the tree in O_j has at most ~2^(D+3) nodes.
This script: cutting planes with the heuristic beam oracle (no certificate).  It writes the measure to
wmu_K{K}_D{D}.json;  certification is done by wcert.py.
usage: python lp_window.py K D [gap] [tlimit] [B]"""
import sys, time, json, os, math
from fractions import Fraction
import numpy as np
from lam import initial_thetas, solve_lp
from core import Problem, f_rows

HERE = os.path.dirname(os.path.abspath(__file__))

def octave_of(th):
    """j with 2^-(j+1) <= th < 2^-j  (th = 1/2 -> 1)"""
    j = 0
    x = Fraction(1, 1)
    while th < x / 2 or (j == 0):
        if j >= 1 and th >= Fraction(1, 2 ** (j + 1)) and th < Fraction(1, 2 ** j):
            break
        j += 1
        x = Fraction(1, 2 ** j)
        if th >= Fraction(1, 2 ** (j + 1)) and (th < x or j == 1):
            break
    return j

def run(K, D, gap=0.003, tl=1200, B=1024, maxit=80, log=print, warm=None):
    t0 = time.time()
    P = Problem(K, 0)
    hs = P.hs
    lg = np.array([h.bit_length() - 1 + (0 if h & (h - 1) == 0 else 1e-9) for h in hs])  # floor(log2 h) (+eps if not a power of 2)
    def mask(j):
        return (lg <= j + 1 + D)          # h <= 2^(j+1+D)
    cuts = []                             # (theta, j)
    for th in sorted(initial_thetas(K, K)):
        cuts.append((th, min(octave_of(th), K - 1)))
    if warm:
        cuts += warm
    known = set(cuts)
    def rows(cl):
        A = f_rows(hs, [(t.numerator, t.denominator) for t, j in cl])
        for i, (t, j) in enumerate(cl):
            A[i, ~mask(j)] = 0.0
        return A
    A = rows(cuts)
    best = None
    for it in range(maxit):
        t, mu, nu = solve_lp(A)
        tot = math.fsum(mu)
        new = []; minf = 1e9
        groups = {}
        for j in range(1, K):
            groups.setdefault(min(j + 1 + D, K), []).append(j)
        for e, js in sorted(groups.items()):
            mj = np.where(lg <= e, mu, 0.0)
            if mj.sum() <= 0:
                minf = 0.0; continue
            for j in js:
                pts = P.beam(mj, B=B, thr=(1 - gap) * t, keep=60, octave=j, total=tot)
                if pts:
                    minf = min(minf, pts[0][0])
                for f, n, d in pts:
                    if f < (1 - gap) * t:
                        c = (Fraction(n, 1 << d), j)
                        if c not in known:
                            known.add(c); new.append(c)
        log(f"   it={it} rows={A.shape[0]} LP={t:.5f} supp={int((mu>0).sum())} new={len(new)} minF={minf:.5f} [{time.time()-t0:.0f}s]", flush=True)
        best = (t, minf, mu, nu)
        if not new or time.time() - t0 > tl:
            break
        A = np.vstack([A, rows(new)]); cuts += new
        if A.shape[0] > 6000:
            slack = A @ mu - t
            keep = np.argsort(slack)[:3500]
            keepset = set(keep.tolist()) | set(range(len(cuts) - len(new), len(cuts)))
            ks = sorted(keepset)
            for i in range(len(cuts)):
                if i not in keepset:
                    known.discard(cuts[i])
            A = A[ks]; cuts = [cuts[i] for i in ks]
    t, minf, mu, nu = best
    out = dict(K=K, D=D, LP=t, heur_min=minf, mu=[[P.T[i][1], P.T[i][2], float(mu[i])] for i in np.nonzero(mu > 0)[0]],
               cuts=[[str(c.numerator), str(c.denominator), j] for (c, j), s in zip(cuts, A @ mu - t) if s < 0.02])
    json.dump(out, open(os.path.join(HERE, f'wmu_K{K}_D{D}.json'), 'w'))
    return t, minf

if __name__ == '__main__':
    K = int(sys.argv[1]); D = int(sys.argv[2])
    gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.003
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 1200
    B = int(sys.argv[5]) if len(sys.argv) > 5 else 1024
    t, mf = run(K, D, gap, tl, B)
    print(f"RESULT windowed LP K={K} D={D}: LP~{t:.5f} beam-min={mf:.5f}", flush=True)
