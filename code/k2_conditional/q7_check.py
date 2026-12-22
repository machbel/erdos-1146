"""Exact checks for Lemma Q3 and Theorem Q7 (both directions of the counting).
(1) Lemma Q3: from the ternary digits of k/2^j build 2N = sum c_i 3^{a_i}; check identity,
    c_i in {+-1,+-2}, distinct exponents, m <= b+2 (tau = 1/9).  Same in base 2 for k/3^j
    (tau = 1/4, coefficients +-1).
(2) Converse count: for x = (sum c_i p^{a_i} + rho)/p^T with |rho| < 2 (p=3) or < 1 (p=2),
    the number of t < T with ||p^t x|| >= p^{-s} is <= (m+1)(s+1).
usage: python q7_check.py"""
import random
from fractions import Fraction as F

def nint_dist(x):
    f = x - (x.numerator // x.denominator)
    return min(f, 1-f)

def part1(p, q, tau, jmax, cset):
    rnd = random.Random(3); nf = 0; nc = 0; worst = -99
    for j in range(2, jmax+1):
        Q = q**j
        for _ in range(400):
            k = rnd.randrange(1, Q)
            if k % q == 0: continue
            T = rnd.randrange(1, 6*j+3)
            x = F(k, Q)
            b = sum(1 for t in range(T) if nint_dist(p**t*x) >= tau)
            N, r = divmod(k*p**T, Q)
            dig = []; n = N
            for _ in range(T): dig.append(n % p); n //= p     # dig[i] = digit of p^i
            assert n == 0
            # blocks on exponents: build (p-1)*N = sum over blocks c*(p^v - p^u)
            coef = {}
            i = 0
            while i < T:
                u = i; c = dig[i]
                while i < T and dig[i] == c: i += 1
                if c:
                    coef[i] = coef.get(i, 0) + c; coef[u] = coef.get(u, 0) - c
            coef = {a: c for a, c in coef.items() if c}
            val = sum(c*p**a for a, c in coef.items())
            m = len(coef); nc += 1
            if val != (p-1)*N: nf += 1
            if any(c not in cset for c in coef.values()): nf += 1
            if m > b+2: nf += 1
            worst = max(worst, m-b)
    print(f"part 1 p={p} q={q} tau={tau}: cases={nc} failures={nf} max(m-b)={worst}")

def part2(p, rho_max):
    rnd = random.Random(5); nf = 0; nc = 0; worst = 0.0
    for _ in range(3000):
        T = rnd.randrange(5, 120); m = rnd.randrange(1, 9)
        exps = sorted(rnd.sample(range(0, T+1), min(m, T+1)), reverse=True)
        cs = [rnd.choice((-2, -1, 1, 2) if p == 3 else (-1, 1)) for _ in exps]
        rho = F(rnd.randrange(-999, 1000), 1000)*rho_max
        x = (sum(c*p**a for c, a in zip(cs, exps)) + rho) / F(p)**T
        for s in (1, 2, 3):
            bad = sum(1 for t in range(T) if nint_dist(p**t*x) >= F(1, p**s))
            nc += 1
            if bad > (len(exps)+1)*(s+1): nf += 1
            worst = max(worst, bad/((len(exps)+1)*(s+1)))
    print(f"part 2 p={p}: cases={nc} failures={nf} max ratio={worst:.3f}")

if __name__ == "__main__":
    part1(3, 2, F(1, 9), 16, (-2, -1, 1, 2))
    part1(2, 3, F(1, 4), 10, (-1, 1))
    part2(3, 2); part2(2, 1)
