"""experiment: are there minima of F_mu at sparse S-unit sums  theta = sum of few +-r/(2^i 3^j)  (deep mixed denominators)
that the 2-adic / 3-adic oracles miss?"""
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
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
def report(name, Ns):
    Ns = sorted({pr.reflect(N) for N in Ns}); Ns = [N for N in Ns if pr.lo <= N <= pr.hi]
    Fv = pr.F(Ns, sup)
    o = np.argsort(Fv)[:400]
    Fp, Np = ub3.polish(pr, [Ns[q] for q in o], sup)
    print(f"{name}: {len(Ns)} points, raw min {Fv.min()/t:.4f} LP, polished min {Fp.min()/t:.4f} LP; below LP: raw {(Fv<t).sum()}, polished {(Fp<0.999*t).sum()}", flush=True)
    return sorted(zip(Fp.tolist(), Np))[:20]
best = []
best += report("one term r/(2^i 3^j), r<=25", [N1(i, j, r) for i, j in units for r in range(1, 26)])
n2 = int(sys.argv[3]) if len(sys.argv) > 3 else 1500000
S = []
for _ in range(n2):
    (i1, j1), (i2, j2) = rng.choice(units), rng.choice(units)
    S.append(N1(i1, j1) + rng.choice((1, -1)) * N1(i2, j2))
best += report("two terms", S)
S = []
for _ in range(n2):
    u = [rng.choice(units) for _ in range(3)]
    S.append(sum(rng.choice((1, -1)) * N1(i, j) for i, j in u))
best += report("three terms", S)
# two terms, one of them on an axis
S = []
for _ in range(n2):
    (i1, j1) = rng.choice(units); 
    if rng.random() < 0.5:
        S.append(N1(rng.randrange(1, K + 1), 0) + rng.choice((1, -1)) * N1(i1, j1))
    else:
        S.append(N1(0, rng.randrange(1, pr.bmax + 1)) + rng.choice((1, -1)) * N1(i1, j1))
best += report("axis term + one term", S)
best.sort()
for f, N in best[:8]:
    print(f"   F={f/t:.4f} LP at theta={float(Fraction(N, 1 << pr.P)):.6g}")
