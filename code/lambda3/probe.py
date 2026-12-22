import sys, json, numpy as np, bisect
from fractions import Fraction
import ub3
fn = sys.argv[1]; num = int(sys.argv[2]); d = int(sys.argv[3])
c = json.load(open(fn)); K = c['K']; pr = ub3.Prob(K)
mu = np.zeros(len(pr.cols))
for a, b, w in c['mu']:
    mu[pr.index[(b, a)]] = w
sup = pr.support(mu); t = c['LP']
N = num << (pr.P - d)
Fp, Np = ub3.polish(pr, [N], sup)
print("raw", pr.F([N], sup)[0] / t, "polished", Fp[0] / t, "theta*M", float(Fraction(Np[0], 1 << pr.P) * (1 << K)))
th = Fraction(Np[0], 1 << pr.P); M = 1 << K
# continued-fraction-free probing: nearest fractions with denominators 2^i 3^j
best = []
for i in range(0, K + 3):
    for j in range(0, 45):
        D = (1 << i) * 3 ** j
        if D > 16 * M: break
        k = round(th * D)
        if k >= 1:
            err = abs(th - Fraction(k, D)) * M
            best.append((float(err), i, j, k))
best.sort(key=lambda x: (x[1] + 1.585 * x[2]) if x[0] < 2 else 1e9)
for e, i, j, k in best[:8]:
    print(f"   theta = {k}/(2^{i} 3^{j}) + {e:.3f}/M   (k has {bin(k).count('1')} binary ones, k={k if k < 10**12 else '...'})")
