"""Numerical companion (d) to Proposition 12 and to the sharpness remarks.  Exact integer arithmetic, rho = 1/12.

(1) For theta = c/M (c >= 1): the three-part measure (P2 + P3 + T_M)/3 detects only O(log c / log M):
    only h > M/(12c) can be detected.  The top band B_M repairs this (Lemma A: >= 1/(log_3(2c+1/6)+2)).
(2) For structured and random theta, the four counts of Proposition 12 and the Lemma A lower bound for the band.
"""
import math, random
from fractions import Fraction as F

def sets(K):
    M = 1 << K
    T = [2**a * 3**b for b in range(K) if 3**b <= M for a in range(K + 1) if 2**a * 3**b <= M]
    P2 = [2**a for a in range(K + 1)]; P3 = [3**b for b in range(K) if 3**b <= M]; B = [h for h in T if 2 * h > M]
    return M, T, P2, P3, B

def counts(num, den, S):
    M, T, P2, P3, B = S
    det = lambda h: 12 * min((h * num) % den, den - (h * num) % den) >= den
    return sum(map(det, P2)), sum(map(det, P3)), sum(map(det, T)), sum(map(det, B))

def lemmaA_bound(num, den, M, nB):
    x = F(2 * M * num, den) + F(1, 6); r0 = 0
    while 3**r0 < x: r0 += 1
    return nB // (r0 + 1)

print("(1) theta = c/M: proportions detected by P2, P3, T, B and by the three-part measure nu = (P2+P3+T)/3")
for K in (100, 400, 1600):
    S = sets(K); M, T, P2, P3, B = S; L = K * math.log(2)
    for c in (1, 7, 10**3, 10**6, 10**12):
        d2, d3, dT, dB = counts(c, M, S)
        nu = (d2 / len(P2) + d3 / len(P3) + dT / len(T)) / 3
        mu = (d2 / len(P2) + d3 / len(P3) + dT / len(T) + dB / len(B)) / 4
        print(f"   K={K:5d} c={c:>14d}: P2 {d2:3d}/{len(P2)}  P3 {d3:3d}/{len(P3)}  T {dT:6d}/{len(T)}  B {dB:4d}/{len(B)} (LemmaA >= {lemmaA_bound(c, M, M, len(B))})"
              f"   nu*L/log(12c) = {nu*L/math.log(12*c):.2f}   mu* = {mu:.3f}")

print("(2) structured / random theta: band count vs Lemma A bound; minimum of mu*")
rnd = random.Random(5)
for K in (80, 160, 320):
    S = sets(K); M, T, P2, P3, B = S; worst = None; viol = 0
    cands = [(1, 2**k) for k in range(1, K)] + [(1, 3**j) for j in range(1, int(K / 1.585))]
    for _ in range(150):
        a = rnd.randrange(0, K); b = rnd.randrange(0, int(K / 1.585)); g = 2**a * 3**b
        cands.append((rnd.randrange(1, g + 1), g))
        cands.append((rnd.randrange(1, 2**rnd.randrange(1, K)), M))
        cands.append((sum(2**rnd.randrange(K) for _ in range(rnd.randrange(1, 4))), 2**K))
    for num, den in cands:
        th = F(num, den) % 1
        if th > F(1, 2): th = 1 - th
        if th < F(1, M): continue
        num, den = th.numerator, th.denominator
        d2, d3, dT, dB = counts(num, den, S)
        if dB < lemmaA_bound(num, den, M, len(B)): viol += 1
        mu = (d2 / len(P2) + d3 / len(P3) + dT / len(T) + dB / len(B)) / 4
        if worst is None or mu < worst[0]: worst = (mu, num, den, d2, d3, dT, dB)
    mu, num, den, d2, d3, dT, dB = worst
    print(f"   K={K}: {len(cands)} frequencies, Lemma A violations {viol}; min mu* = {mu:.4f} at theta ~ {num/den:.6g} (P2 {d2}, P3 {d3}, T {dT}/{len(T)}, B {dB}/{len(B)})")
