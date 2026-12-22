"""Exact checks (rational arithmetic).
(1) Proposition Q10: moduli Q | 3^P-1 with bounded runs: every signed residue is >= Q*3^-(R+2)
    in modulus, and the proportion of terms with ||k 3^t/Q|| >= 3^-s is <= s(T/R+2)/T.
(2) Lemma Q8 / Q9 preliminaries for the band: linking at distance <= D_tau, clusters do not
    interleave, cluster span <= log_3(Y+tau), and the count bad >= D(n-sigma-1)/(sigma+1+D).
usage: python barrier_check.py"""
import math, random
from fractions import Fraction as F
from math import gcd

def part1():
    rnd = random.Random(7); nf = 0; nc = 0
    for R in (3, 4, 6):
        for u in (3, 5, 9):
            blocks = [R]*(2*u); blocks[rnd.randrange(2*u)] = R+1     # one longer block: minimal period P
            dig = []
            for i, L in enumerate(blocks): dig += [0 if i % 2 == 0 else 2]*L
            P = len(dig)
            N = 0
            for d in dig: N = 3*N + d
            den = 3**P - 1
            g = gcd(N, den); k, Q = N//g, den//g
            # orbit
            e = []; x = k % Q
            for t in range(4*P+8):
                e.append(x if 2*x < Q else x-Q); x = 3*x % Q
            nc += 1
            if min(abs(v) for v in e)*3**(R+2) < Q: nf += 1
            # multiplicative order of 3 mod Q equals P
            if pow(3, P, Q) != 1 or any(pow(3, P//p, Q) == 1 for p in range(2, P+1) if P % p == 0): nf += 1
            for s in (2, 3):
                for T in (2*R+2, P, 2*P+5):
                    for t0 in range(0, P, 3):
                        bad = sum(1 for t in range(t0, t0+T) if abs(F(e[t], Q)) >= F(1, 3**s))
                        if bad > s*(T/R+2): nf += 1
            print(f"  R={R} P={P} log3(Q)={math.log(Q,3):.1f} min|e|/Q*3^(R+2)={min(abs(v) for v in e)*3**(R+2)/Q:.2f}")
    print(f"part 1: cases={nc} failures={nf}")

def band(M):
    out = []; b = 0
    while 3**b <= M:
        a = (M // 3**b).bit_length() - 1
        out.append((a, b, 2**a*3**b)); b += 1
    return out

def part2():
    rnd = random.Random(11); nf = 0; nc = 0; nlinks = 0; ncl2 = 0
    for trial in range(4000):
        K = rnd.choice((40, 64, 90))
        M = 2**K + rnd.randrange(2**(K-1))
        bd = band(M); n = len(bd)
        tau = rnd.choice((F(1, 9), F(1, 27), F(1, 81)))
        D = 0
        while F(3)**(D+2)*tau <= 1: D += 1      # D = max d with 3^(d+1) tau <= 1
        # designed theta: sum of one or two fractions w/g, g a band-near element, plus perturbation
        a, b, h = rnd.choice(bd)
        sh = rnd.randrange(0, K//3)
        g = h // (2**min(a, rnd.randrange(sh+1)) * 3**min(b, rnd.randrange(sh//2+1)))
        w = rnd.choice((1, 5, 7, 11, 13, 35))
        theta = F(w, g) + F(rnd.randrange(-3, 4), rnd.randrange(8, 40)*M)
        if rnd.random() < 0.5:
            theta = F(rnd.randrange(1, 2**(K//3)), M) + F(rnd.randrange(1000), 1000*M)
        if theta*M < 1 or theta > F(1, 2): continue
        Y = theta*M
        nc += 1
        info = []
        for (a, b, h) in bd:
            y = h*theta; m = round(y); dl = y - m
            info.append((abs(dl) < tau, m, a, b, h))
        good = [i for i, t in enumerate(info) if t[0]]
        bad = n - len(good)
        # linking
        for x in range(len(good)):
            for z in range(x+1, len(good)):
                i, i2 = good[x], good[z]
                d = i2 - i
                if d > D: break
                E = info[i][2] - info[i2][2]
                nlinks += 1
                if 2**E*info[i2][1] != 3**d*info[i][1]: nf += 1
        # clusters by xi = m/h
        xi = [F(info[i][1], info[i][4]) for i in good]
        seen = []; 
        for v in xi:
            if not seen or seen[-1] != v:
                if v in seen: nf += 1          # interleaving
                seen.append(v)
        if len(seen) >= 2: ncl2 += 1
        sigma = math.log(float(Y)+float(tau), 3)
        for v in seen:
            idx = [good[i] for i in range(len(good)) if xi[i] == v]
            if idx[-1]-idx[0] > sigma + 1e-9: nf += 1
        if D >= 1 and bad < D*(n-sigma-1)/(sigma+1+D) - 1e-9: nf += 1
    print(f"part 2: cases={nc} links tested={nlinks} cases with >=2 clusters={ncl2} failures={nf}")

if __name__ == "__main__":
    part1(); part2()
