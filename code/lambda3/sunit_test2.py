import sys, json, random, numpy as np, time
from fractions import Fraction
import ub3, mpk
fn = sys.argv[1]; c = json.load(open(fn)); K = c['K']; pr = ub3.Prob(K)
mu = np.zeros(len(pr.cols))
for a, b, w in c['mu']:
    mu[pr.index[(b, a)]] = w
t = c['LP']; sup = pr.support(mu)
units = [(i, j) for i in range(0, K + 3) for j in range(0, pr.bmax + 3) if 2 <= (1 << i) * 3 ** j <= (1 << (K + 2))]
def N1(i, j, r=1):
    return (r << pr.P) // ((1 << i) * 3 ** j)
t0 = time.time()
# all two-term sums with one term 'large' -- exhaustive over pairs is |units|^2 = big; do exhaustive for K<=64 in chunks
res = []
U = units; n = len(U)
vals = [N1(i, j) for i, j in U]
import itertools
best = []
for sgn in (1, -1):
    for q1 in range(n):
        Ns = [pr.reflect(vals[q1] + sgn * vals[q2]) for q2 in range(q1 + 1, n)]
        idx = [q2 for q2, N in zip(range(q1 + 1, n), Ns) if pr.lo <= N <= pr.hi]
        Ns = [N for N in Ns if pr.lo <= N <= pr.hi]
        if not Ns: continue
        Fv = pr.F(Ns, sup)
        for q in np.nonzero(Fv < 1.002 * t)[0]:
            best.append((float(Fv[q]), U[q1], U[idx[q]], sgn, Ns[q]))
print(f"exhaustive two-term: {n} units, {len(best)} raw points below 1.002 LP  [{time.time()-t0:.0f}s]")
best.sort()
Fp, Np = ub3.polish(pr, [b[4] for b in best[:600]], sup)
o = np.argsort(Fp)
for q in o[:25]:
    f, u1, u2, sgn, N = best[q]
    print(f"  raw {f/t:.4f} polished {Fp[q]/t:.4f}  1/(2^{u1[0]} 3^{u1[1]}) {'+' if sgn>0 else '-'} 1/(2^{u2[0]} 3^{u2[1]})   theta*M={float(Fraction(Np[q], 1 << pr.P) * (1 << K)):.4g}")
