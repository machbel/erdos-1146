"""Tests of core2.py:
 (1) cs2pi against mpmath (200 bits) on random points and on the table points;
 (2) the node bound of dfs2 (`path_lb`, i.e. with the inherited quadratic minorant) against a dense sampling of the
     interval with exact rational arithmetic: the bound must never exceed the sampled minimum (+1e-9);
 (3) point_value against exact evaluation."""
import random, math, sys
import numpy as np
import mpmath as mp
from numba import njit
from core import Problem, split128
import core2
from core2 import cs2pi, path_lb, point_value, CT, ST, EPS0, CMID, weights

@njit
def cs_arr(x, CT, ST):
    c = np.zeros(len(x)); s = np.zeros(len(x))
    for i in range(len(x)):
        c[i], s[i] = cs2pi(x[i], CT, ST)
    return c, s

random.seed(7); mp.mp.prec = 200
xs = np.array([random.random() * 1.25 for _ in range(30000)] + [k / 4096 for k in range(4097)] +
              [min(1.0, max(0.0, k / 4096 + random.choice((-1, 1)) * random.random() * 1.3e-4)) for k in range(4097)] +
              [(k + 0.5) / 4096 * (1 + random.choice((-1, 0, 1)) * 1e-16) for k in range(4096)])
c, s = cs_arr(xs, CT, ST)
err = 0.0
for i in range(len(xs)):
    t = 2 * mp.pi * mp.mpf(float(xs[i]))
    err = max(err, abs(float(mp.cos(t) - mp.mpf(float(c[i])))), abs(float(mp.sin(t) - mp.mpf(float(s[i])))))
print(f"(1) cs2pi: max abs error on {len(xs)} points = {err:.2e}  (budget 1e-15)")
assert err < 1e-15

fails = 0
for K in (20, 40, 64, 100):
    P = Problem(K, 0)
    mu = np.zeros(P.nT)
    for i in random.sample(range(P.nT), min(60, P.nT)):
        mu[i] = random.random()
    idx, Hhi, Hlo, hf, w = weights(P, mu)
    worst = 0.0; slack_min = 1e9; slack_max = -1e9
    for trial in range(200):
        d = random.randint(3, min(K + 14, 120))
        d0 = random.randint(2, d)
        n = random.randrange(0, 1 << (d - 1))
        N = n << (128 - d)
        lb = path_lb(N, d, d0, Hhi, Hlo, hf, w)
        fp = point_value(*split128(N), Hhi, Hlo, w)
        ex = mp.mpf(0)
        for jj, i in enumerate(idx):
            h = P.hs[i]
            ex += mp.mpf(float(w[jj])) * 4 * mp.sin(mp.pi * mp.mpf((h * n) % (1 << d)) / (1 << d)) ** 2
        worst = max(worst, abs(float(ex) - fp))
        Dd = d + 11
        smin = 1e9
        hl = [P.hs[i] for i in idx]
        for t in range(0, 2049):
            nn = (n << 11) + t
            v = 0.0
            for jj, h in enumerate(hl):
                v += w[jj] * 4 * math.sin(math.pi * (((h * nn) % (1 << Dd)) / (1 << Dd))) ** 2
            smin = min(smin, v)
        slack_min = min(slack_min, smin - lb); slack_max = max(slack_max, smin - lb)
    print(f"(2,3) K={K}: max |point_value - exact| = {worst:.2e};  min(sampled min - LB) = {slack_min:.3e} "
          f"(must be >= -1e-9), max = {slack_max:.3f}")
    if slack_min < -1e-9 or worst > 1e-12:
        fails += 1
print("ALL OK" if not fails else "FAILED")
sys.exit(1 if fails else 0)
