# planted-zero / boundary / tightness tests of core2.certify_octave
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import core2
from core import Problem
random.seed(1)
fails = 0
def run_all(P, mu, L, s=9, **kw):
    res = []
    for j in range(1, P.K):
        r = core2.certify_octave(P, mu, j, L, D=None, s=s, seed=5, **kw)
        res.append(r['certified'])
    return res
# 1. planted zeros at theta = 2^-J (octave boundary), 1/2, 2^-K
for K in (12, 20, 40, 64):
    P = Problem(K, 0)
    for J in sorted(set([1, 2, 3, K // 2, K - 1, K])):
        mu = np.zeros(P.nT)
        for i, (h, a, b) in enumerate(P.T):
            if a >= J: mu[i] = random.random()
        # F vanishes exactly at multiples of 2^-J. octaves containing a multiple of 2^-J: j <= J (j=J: right end only; ) 
        for s in (1, 5, 9):
            res = run_all(P, mu, 1e-6, s=s)
            # octave j = [2^-(j+1), 2^-j]: contains multiple of 2^-J iff j <= J  (j=J: the right end 2^-J)
            for j in range(1, K):
                expect_fail = (j <= J)
                if expect_fail and res[j - 1]:
                    fails += 1; print("WRONGLY CERTIFIED", K, J, s, j)
            nf = sum(1 for x in res if not x)
            print(f"K={K} J={J} s={s}: failed octaves {nf} (expected >= {min(J, K-1)}), certified others: {sum(res)}")
print("edge fails", fails)
