"""Tests of mpk.py against exact rational arithmetic (mpmath, 60 digits)."""
import random, math, sys
from fractions import Fraction
import numpy as np
from mpmath import mp, mpf, sin, pi
import mpk, ub3
mp.dps = 60
rng = random.Random(5)
def Fex(th, sup):
    return float(sum(mpf(w) * 4 * sin(pi * mpf(((1 << a) * 3 ** b * th.numerator) % th.denominator) / th.denominator) ** 2 for b, a, w in sup))
for K in (20, 64, 100, 160, 256):
    pr = ub3.Prob(K)
    nc = len(pr.cols)
    mu = np.zeros(nc); idx = rng.sample(range(nc), 60); mu[idx] = [rng.random() for _ in idx]; mu /= mu.sum()
    sup = pr.support(mu); supl = list(zip(*[x.tolist() for x in sup]))
    # 1. rows and fbatch at random dyadic points
    Ns = [rng.randrange(pr.lo, pr.hi) for _ in range(20)]
    A = pr.rows(Ns); Fv = pr.F(Ns, sup)
    e1 = max(abs(float(A[t] @ mu) - Fex(Fraction(N, 1 << pr.P), supl)) for t, N in enumerate(Ns))
    e2 = max(abs(Fv[t] - Fex(Fraction(N, 1 << pr.P), supl)) for t, N in enumerate(Ns))
    # 2. beams: exhaustive tree values against exact values at k/2^i, k/3^j (and mixed)
    Wcol = []; Wrow = []
    sb, sa, sw = sup
    for a in range(K + 1):
        m = sa == a; Wcol.append((sb[m].astype(np.int64), sw[m].copy()))
    for b in range(pr.bmax + 1):
        m = sb == b; Wrow.append((sa[m].astype(np.int64), sw[m].copy()))
    e3 = 0; e4 = 0; cnt = 0
    for (i, c, j) in ((9, 0, 0), (12, 0, 0), (min(K, 70), 0, 0), (10, 1, 1), (11, 4, 2), (min(K, 90), 2, 2)):
        r, comp = ub3.beam2(pr, Wcol, i, 99.0, 4096, 40, c=c, j=j)
        for f, N in r:
            # recover the exact fraction: theta = k/2^i + c/3^j
            den = (1 << i) * 3 ** j
            k = round(Fraction(N, 1 << pr.P) * den)
            th = Fraction(k, den)
            assert abs(th - Fraction(N, 1 << pr.P)) < Fraction(1, 1 << (pr.P - 2)), (i, c, j)
            e3 = max(e3, abs(f - Fex(th, supl))); cnt += 1
    for (j, c, i) in ((5, 0, 0), (8, 0, 0), (int(min(K, 70) / 1.6), 0, 0), (6, 1, 1), (7, 1, 2), (int(min(K, 90) / 1.6), 1, 2)):
        r, comp = ub3.beam3(pr, Wrow, j, 99.0, 4096, 40, c=c, i=i)
        for f, N in r:
            den = (1 << i) * 3 ** j
            k = round(Fraction(N, 1 << pr.P) * den)
            th = Fraction(k, den)
            assert abs(th - Fraction(N, 1 << pr.P)) < Fraction(1, 1 << (pr.P - 3)), (j, c, i)
            e4 = max(e4, abs(f - Fex(th, supl))); cnt += 1
    # 3. exhaustive beam = brute force minimum over k (small i, j)
    r, comp = ub3.beam2(pr, Wcol, 11, 99.0, 1 << 20, 3)
    bf = min(Fex(Fraction(k, 1 << 11), supl) for k in range(1, 1 << 10, 2))
    r3, comp3 = ub3.beam3(pr, Wrow, 6, 99.0, 1 << 20, 3)
    bf3 = min(Fex(Fraction(k, 3 ** 6), supl) for k in range(1, 3 ** 6 // 2 + 1) if k % 3)
    print(f"K={K}: rows err {e1:.1e}, fbatch err {e2:.1e}, beam2 err {e3:.1e}, beam3 err {e4:.1e} ({cnt} pts); "
          f"exhaustive min 2^11: {r[0][0]:.12f} vs brute {bf:.12f}; 3^6: {r3[0][0]:.12f} vs brute {bf3:.12f}", flush=True)
    assert max(e1, e2, e3, e4) < 1e-12 and abs(r[0][0] - bf) < 1e-12 and abs(r3[0][0] - bf3) < 1e-12 and comp and comp3
print("all tests passed")
