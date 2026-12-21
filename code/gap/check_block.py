"""Checks for Theorem B (the block set H'' = {c*2^{s_k}: 1 <= c < 2^{s_{k+1}-s_k}}, s_k = k^3).  (d)

1. Lemma D: for n >= 1 and 1/(4(n+1)) <= ||y|| <= 1/2,
       E_n(y) = (1/n) sum_{c=1..n} |e(cy)-1|^2  >=  sin^2(pi/16) = 0.03806...
2. lambda lower bound: with mu = average over blocks of the uniform measures, every theta with
   ||theta|| >= 1/M has mu-energy >= sin^2(pi/16)/(K+1).  Exact rational arithmetic for theta.
3. Hypothesis (E) and the sup-increment constant for nu uniform on {+-2^{-s_j}: j in J}:
       max_h  sum_j |e(h 2^{-s_j})-1|^2 <= 18,   max_h sum_j |e(h 2^{-s_j})-1| <= 2+2*pi.
"""
import math, random
from fractions import Fraction
import numpy as np
random.seed(3)
C1 = math.sin(math.pi / 16) ** 2

def E(n, y):
    """average over c=1..n of |e(cy)-1|^2, closed form; y float"""
    # sum_{c=1}^n cos(2 pi c y) = (sin((2n+1) pi y)/sin(pi y) - 1)/2
    s = math.sin(math.pi * y)
    if abs(s) < 1e-300:
        return 0.0
    return 2 - (math.sin((2 * n + 1) * math.pi * y) / s - 1) / n

def lemmaD():
    worst = 1e9
    for n in list(range(1, 400)) + [1000, 4097, 65535]:
        lo = 1 / (4 * (n + 1))
        ys = np.concatenate([np.linspace(lo, 0.5, 20001), lo * np.linspace(1, 40, 20001)])
        ys = ys[ys <= 0.5]
        s = np.sin(np.pi * ys)
        val = 2 - (np.sin((2 * n + 1) * np.pi * ys) / s - 1) / n
        worst = min(worst, val.min())
    return worst

def frac_signed(x):
    """signed fractional part in (-1/2,1/2] of a Fraction"""
    r = x - math.floor(x)
    return r - 1 if r > Fraction(1, 2) else r

def mu_energy(theta, M, s):
    """mu-energy of theta (a Fraction) for T_M of H''; returns (energy, K)"""
    K = max(k for k in range(len(s)) if 2 ** s[k] <= M)
    tot = 0.0
    for k in range(K + 1):
        n = (2 ** (s[k + 1] - s[k]) - 1) if k < K else M // 2 ** s[K]
        y = float(frac_signed(theta * 2 ** s[k]))
        tot += E(n, y)
    return tot / (K + 1), K

def lam_lower(trials=20000):
    s = [k ** 3 for k in range(12)]
    worst = 1e9
    for _ in range(trials):
        L = random.randint(2, 900)
        M = random.randint(2 ** (L - 1), 2 ** L)
        kind = random.random()
        if kind < 0.3:      # near the cut-off
            theta = Fraction(random.randint(10 ** 6, 4 * 10 ** 6), 10 ** 6) / M
        elif kind < 0.6:    # dyadic rational close to a block frequency
            j = random.randint(1, L)
            theta = Fraction(random.randint(1, 2 ** min(j, 8)), 2 ** j) + Fraction(random.randint(-3, 3), 4 * M)
        else:
            D = 2 ** (L + 40); theta = Fraction(random.randint(1, D // 2), D)
        t = abs(frac_signed(theta))
        if t < Fraction(1, M):
            continue
        en, K = mu_energy(theta, M, s)
        worst = min(worst, en * (K + 1) / C1)
    return worst

def hypE():
    s = [k ** 3 for k in range(9)]            # s_8 = 512
    J = range(4, 8)
    w2 = 0.0; w1 = 0.0
    for k in range(0, 8):
        q = 2 ** (s[k + 1] - s[k])
        cs = set([1, q - 1, q // 2, q // 2 + 1] + [random.randint(1, q - 1) for _ in range(3000)])
        for c in cs:
            if c < 1: continue
            a2 = a1 = 0.0
            for j in J:
                if j <= k: continue
                fr = float(Fraction(c * 2 ** s[k], 2 ** s[j]) % 1)
                v = 2 * abs(math.sin(math.pi * fr))
                a1 += v; a2 += v * v
            w1 = max(w1, a1); w2 = max(w2, a2)
    return w2, w1

if __name__ == "__main__":
    print("Lemma D: min E_n(y) =", lemmaD(), " bound sin^2(pi/16) =", C1)
    print("lambda lower bound: min over tests of mu-energy*(K+1)/sin^2(pi/16) =", lam_lower(), "(must be >= 1)")
    w2, w1 = hypE()
    print("max_h sum_j |e(h theta_j)-1|^2 =", w2, "(bound 18);  max_h sum_j |e(h theta_j)-1| =", w1, "(bound 2+2pi = 8.283)")
    for m in [10, 100, 1000, 10 ** 4, 10 ** 6]:
        delta = math.sqrt(576 * math.log(m) / m)
        p = delta / math.sqrt(2 * math.pi) + 2 / m
        print(f"|J|={m}: boundary bound p = {p:.4f}")
