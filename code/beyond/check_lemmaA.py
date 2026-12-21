"""Exact check (d) of Lemma A (band runs).

Band B_M = H cap (M/2, M] = {h_b = 2^{a_b} 3^b : 0 <= b <= log_3 M}.  rho = 1/12.
Claim: for theta in [1/M, 1/2], every run of consecutive b with ||h_b theta|| < rho has at most
  r0 = ceil(log_3(2 M theta + 1/6))  elements.
Also checks the mechanism: inside a run, m_{b+1} = 3 m_b / 2^e exactly (m_b = nearest integer to h_b theta).
Exact rational arithmetic throughout.
"""
import random, sys
from fractions import Fraction as F

RHO = F(1, 12)

def band(M):
    out = []; b = 0
    while 3**b <= M:
        h = 3**b
        while 2 * h <= M: h *= 2
        out.append(h); b += 1
    return out

def nearest(x):
    m = (2 * x.numerator + x.denominator) // (2 * x.denominator)
    return m, x - m

def ceil_log3(x):          # least r >= 0 with 3^r >= x  (x rational > 0)
    r = 0
    while 3**r < x: r += 1
    return r

def check(theta, M):
    B = band(M)
    r0 = ceil_log3(2 * M * theta + F(1, 6))
    run = 0; worst = 0; prev = None
    for h in B:
        m, d = nearest(h * theta)
        if abs(d) < RHO:
            if prev is not None:
                hp, mp = prev
                assert m * hp == mp * h, "exact propagation m' = 3m/2^e fails"
            run += 1; prev = (h, m); worst = max(worst, run)
        else:
            run = 0; prev = None
    assert worst <= r0, (theta, M, worst, r0)
    return worst, r0, sum(1 for h in B if abs(nearest(h * theta)[1]) >= RHO), len(B)

if __name__ == '__main__':
    rnd = random.Random(7); n = 0; tight = 0; minratio = None
    for trial in range(4000):
        K = rnd.choice([20, 40, 80, 160, 320]); M = rnd.randrange(2**(K - 1), 2**K)
        kind = rnd.randrange(6)
        if kind == 0:   theta = F(rnd.randrange(1, 10**6), 1) / M * F(rnd.randrange(1, 100), rnd.randrange(1, 100))
        elif kind == 1: theta = F(1, 2**rnd.randrange(1, K))
        elif kind == 2: theta = F(rnd.randrange(1, 3**5), 3**rnd.randrange(1, int(K / 1.6)))
        elif kind == 3:                                         # designed long runs: theta = 2^E * m' / h_b
            B = band(M); i = rnd.randrange(len(B)); E = rnd.randrange(1, K // 2)
            theta = F(2**E * rnd.randrange(1, 50), B[i])
        elif kind == 4: theta = F(rnd.randrange(1, 2**(K + 8)), 2**(K + 9))
        else:           theta = F(rnd.randrange(1, 2**(K // 2)), 2**rnd.randrange(K // 2, K) * 3**rnd.randrange(0, 8))
        theta = theta % 1
        if theta > F(1, 2): theta = 1 - theta
        if theta < F(1, M): continue
        w, r0, det, nb = check(theta, M); n += 1
        if w == r0: tight += 1
        # Lemma A consequence: det >= floor(nb/(r0+1))
        assert det >= nb // (r0 + 1)
        ratio = det * (r0 + 1) / nb
        minratio = ratio if minratio is None else min(minratio, ratio)
    print(f"Lemma A: {n} cases checked, no violation; run bound attained in {tight} cases; min det*(r0+1)/|B| = {minratio:.3f}")
