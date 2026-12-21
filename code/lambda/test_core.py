"""Sanity tests of the kernel: exactness of the 128-bit products, validity of the interval lower bound
(against dense sampling), and agreement of Fpt with exact rational evaluation in mpmath."""
import random, math
import numpy as np
import mpmath as mp
from core import *

random.seed(1)
mp.mp.prec = 200
for K in (20, 60, 100):
    P = Problem(K, 0)
    mu = np.zeros(P.nT)
    for i in random.sample(range(P.nT), 40):
        mu[i] = random.random()
    idx, Hhi, Hlo, hf, w = P.kernel_arrays(mu)
    worst = 0.0; slack_min = 1e9
    for trial in range(300):
        d = random.randint(2, K + 14)
        n = random.randrange(0, 1 << (d - 1))
        N = n << (128 - d)
        lb, fp = node_eval(*split128(N), d, Hhi, Hlo, hf, w)
        # exact value at theta0
        ex = mp.mpf(0)
        for j, i in enumerate(idx):
            h = P.hs[i]
            ex += mp.mpf(float(w[j])) * 4 * mp.sin(mp.pi * mp.mpf((h * n) % (1 << d)) / (1 << d)) ** 2
        worst = max(worst, abs(float(ex) - fp))
        # sampled minimum on the interval
        D = d + 12
        smin = 1e9
        for t in range(0, 4097, 1):
            nn = (n << 12) + t
            v = 0.0
            for j, i in enumerate(idx):
                h = P.hs[i]
                v += w[j] * 4 * math.sin(math.pi * (((h * nn) % (1 << D)) / (1 << D))) ** 2
            smin = min(smin, v)
        slack_min = min(slack_min, smin - lb)
    print(f"K={K}: max |Fpt - exact| = {worst:.2e};  min(sampled min - LB) = {slack_min:.3e} (must be >= -1e-9)")
