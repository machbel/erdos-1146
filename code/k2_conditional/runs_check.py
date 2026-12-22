"""Exact checks of Lemma Q1 (runs), Lemma Q2 (baseline count) and Proposition Q3
(sparse expansion) for K2 (p=3,q=2) and K3 (p=2,q=3).  Pure Python integers.
usage: python runs_check.py"""
import sys
from fractions import Fraction as F

def seq(p, q, j, k, T):
    Q = q**j
    out = []
    x = k % Q
    for _ in range(T):
        e = x if 2*x < Q else x - Q
        out.append(e)
        x = (x*p) % Q
    return out

def check(p, q, tau, jmax, C=6):
    nfail = 0; ncase = 0; maxratio = 0.0
    import random
    rnd = random.Random(1)
    for j in range(2, jmax+1):
        Q = q**j
        ks = [k for k in range(1, Q) if k % q] if Q <= 4096 else \
             [k for k in (rnd.randrange(1, Q) for _ in range(3000)) if k % q]
        T = C*j + 7
        # r_max: 3^{r-1} < tau Q  (unit e has |e|>=1)
        rmax = 0
        while F(p)**rmax < tau*Q: rmax += 1      # rmax = least r with p^r >= tau Q
        for k in ks:
            e = seq(p, q, j, k, T)
            good = [abs(F(x, Q)) < tau for x in e]
            ncase += 1
            # (1) exact multiplication inside runs
            for t in range(T-1):
                if good[t] and good[t+1] and e[t+1] != p*e[t]: nfail += 1
            # (2) run lengths <= rmax, baseline count
            runs = []; t = 0
            while t < T:
                if good[t]:
                    s = t
                    while t < T and good[t]: t += 1
                    runs.append((s, t-s))
                else: t += 1
            if runs and max(r for _, r in runs) > max(rmax, 0): nfail += 1
            bad = T - sum(good)
            base = T // (rmax+1)
            if bad < base: nfail += 1
            # (3) distinct runs: m != 0
            for a in range(len(runs)-1):
                s1, r1 = runs[a]; s2, r2 = runs[a+1]
                d = s2 - s1
                m, rem = divmod(e[s1]*p**d - e[s2], Q)
                if rem != 0 or m == 0: nfail += 1
            # (4) sparse expansion (only p=3): digits of x=k/Q mod 1 in base 3
            if p == 3 and tau <= F(1, 9):
                x = k % Q
                dig = []
                for _ in range(T+1):
                    x *= 3; dig.append(x // Q); x %= Q
                ch = sum(1 for t in range(T) if dig[t] != dig[t+1] or dig[t] == 1)
                if ch > bad: nfail += 1
                maxratio = max(maxratio, ch/max(bad, 1))
    return ncase, nfail, maxratio

if __name__ == "__main__":
    for (p, q, tau, jmax) in [(3, 2, F(1, 8), 16), (3, 2, F(1, 9), 14), (3, 2, F(1, 27), 14),
                              (2, 3, F(1, 9), 9), (2, 3, F(1, 27), 9)]:
        n, f, mr = check(p, q, tau, jmax)
        print(f"p={p} q={q} tau={tau} j<= {jmax}: cases={n} failures={f} max(changes/bad)={mr:.3f}")
