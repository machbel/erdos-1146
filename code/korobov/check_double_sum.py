"""Checks for Section 2 of REPORT.md (Lemma B and Lemma D).

(B)  For xi = b/q in lowest terms, integers N >= 1:
       Sigma(xi, N) := sum_{|mu| < N/2 ... } is tested in the form used in the proof:
       sum_{|mu| <= M} min(N, 1/(2||xi mu||)) <= (N/q + 1) (N + q log(3q)),   N = 2M + 2  (>= number of mu + 1)
     and  sqrt(...) <= sqrt(log 3q) (N q^-1/2 + q^1/2).
(D)  For S = sum_{x,y<=P} e(sum_l xi_l x^l y^l), every r >= 1:
       |S|^(2 r^2) <= P^(4r^2-2r) J_{r,k}(P) prod_l G_l,
       G_l = ( sum_{|mu| < r P^l} min(2 r P^l, 1/(2||xi_l mu||)) )^(1/2),
     with J_{r,k}(P) counted by brute force.  Also the intermediate facts
       J(lambda) <= J_{r,k}(P) for every lambda,  sum_lambda J(lambda) = P^(2r).
Rational phases are reduced exactly modulo 1 before floats are used.
"""
from fractions import Fraction
from math import gcd, log, sqrt, pi, cos, sin
from collections import Counter
from itertools import product
import random

def dist(fr):            # ||x|| for a Fraction, exact
    f = fr - (fr.numerator // fr.denominator)
    return min(f, 1 - f)

def minsum(xi, M, N):    # sum_{|mu|<=M} min(N, 1/(2||xi mu||)), float (upper-rounded slightly)
    tot = 0.0
    for mu in range(-M, M + 1):
        d = dist(xi * mu)
        tot += N if d == 0 or Fraction(1, 2) / d >= N else float(Fraction(1, 2) / d)
    return tot

def check_B():
    random.seed(7)
    worst = 0.0
    for _ in range(3000):
        q = random.randint(1, 400)
        b = random.choice([x for x in range(1, q + 1) if gcd(x, q) == 1])
        M = random.randint(0, 300)
        N = 2 * M + 2
        lhs = minsum(Fraction(b, q), M, N)
        rhs = (N / q + 1) * (N + q * log(3 * q))
        assert lhs <= rhs * (1 + 1e-12)
        rhs2 = log(3 * q) * (N / sqrt(q) + sqrt(q)) ** 2
        assert rhs <= rhs2 * (1 + 1e-12)
        worst = max(worst, lhs / rhs2)
    print(f"(B) 3000 random (b/q, M): OK; max lhs / [log(3q)(N q^-1/2+q^1/2)^2] = {worst:.3f}")

def power_vectors(P, r, k):
    c = Counter()
    for ys in product(range(1, P + 1), repeat=r):
        c[tuple(sum(y ** l for y in ys) for l in range(1, k + 1))] += 1
    return c

def check_D():
    random.seed(11)
    worst = float('-inf')
    ncase = 0
    for (k, r, P) in ((1, 1, 9), (1, 2, 7), (2, 1, 8), (2, 2, 6), (2, 3, 4), (3, 2, 5), (3, 3, 3), (4, 2, 4)):
        half = power_vectors(P, r, k)
        J = sum(v * v for v in half.values())                 # J_{r,k}(P), exact
        # J(lambda) = #{y in [1,P]^(2r): difference vector = lambda}
        Jl = Counter()
        for u, cu in half.items():
            for v, cv in half.items():
                Jl[tuple(a - b for a, b in zip(u, v))] += cu * cv
        assert sum(Jl.values()) == P ** (2 * r) and max(Jl.values()) == Jl[(0,) * k] == J
        for trial in range(60):
            xis = []
            for l in range(1, k + 1):
                q = random.choice([1, 2, 3, 5, 8, 9, 16, 27, 64, 81, 100, 243, 1024, 5 * 2 ** 7, 7 * 3 ** 5])
                b = random.choice([x for x in range(1, q + 1) if gcd(x, q) == 1])
                xis.append(Fraction(b, q))
            re = im = 0.0
            for x in range(1, P + 1):
                for y in range(1, P + 1):
                    ph = sum(xis[l - 1] * (x * y) ** l for l in range(1, k + 1))
                    ph -= ph.numerator // ph.denominator
                    re += cos(2 * pi * float(ph)); im += sin(2 * pi * float(ph))
            absS = sqrt(re * re + im * im)
            logrhs = (4 * r * r - 2 * r) * log(P) + log(J)
            for l in range(1, k + 1):
                N = 2 * r * P ** l
                Sig = minsum(xis[l - 1], r * P ** l - 1, N)
                q = xis[l - 1].denominator
                assert Sig <= min(N * N, log(3 * q) * (N / sqrt(q) + sqrt(q)) ** 2) * (1 + 1e-12)
                logrhs += 0.5 * log(Sig)
            loglhs = 2 * r * r * log(max(absS, 1e-300))
            assert loglhs <= logrhs + 1e-9, (k, r, P, xis)
            worst = max(worst, loglhs - logrhs)
            ncase += 1
        print(f"    k={k} r={r} P={P}: J_(r,k)(P)={J}, 60 random coefficient vectors OK")
    print(f"(D) {ncase} cases OK; max log(lhs/rhs) = {worst:.4f} (must be <= 0)")

if __name__ == "__main__":
    check_B()
    check_D()
