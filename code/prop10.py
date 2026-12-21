"""Numerical check (d) for Proposition 10 (log log M / log M detection).

For rational theta = p/q (exact integer arithmetic) and M = 2^m, computes
  D  = #{h in T_M : ||h theta|| >= rho}        (uniform part)
  D2 = #{a : 2^a <= M, ||2^a theta|| >= rho}   (axis 2)
  D3 = #{b : 3^b <= M, ||3^b theta|| >= rho}   (axis 3)
  DB = #{h in (M/2, M] : ...}                  (top band)
and the mu* detected proportion  1/4 (D2/|P2| + D3/|P3| + DB/|B| + D/|T|).
Proposition 10 claims  mu*-proportion >= c log log M / log M  for ||theta|| >= 1/M.
We report  min over test frequencies of  prop * log M / log log M.
"""
import math, random, sys
from fractions import Fraction

RHO = Fraction(1, 12)

def det(h, p, q):
    r = (h * p) % q
    return Fraction(min(r, q - r), q) >= RHO

def stats(p, q, M):
    T = []; a = 0
    while 2 ** a <= M:
        x = 2 ** a
        while x <= M:
            T.append(x); x *= 3
        a += 1
    D = sum(det(h, p, q) for h in T)
    P2 = [2 ** a for a in range(M.bit_length()) if 2 ** a <= M]
    P3 = []; x = 1
    while x <= M: P3.append(x); x *= 3
    B = [h for h in T if 2 * h > M]
    D2 = sum(det(h, p, q) for h in P2); D3 = sum(det(h, p, q) for h in P3); DB = sum(det(h, p, q) for h in B)
    prop = (D2 / len(P2) + D3 / len(P3) + DB / len(B) + D / len(T)) / 4
    return D, D2, D3, DB, len(T), prop

def candidates(m, rnd):
    M = 2 ** m
    out = []
    for k in range(1, m):                       # dyadic and triadic
        out.append((1, 2 ** k))
    j = 1
    while 3 ** j <= M:
        out.append((1, 3 ** j)); j += 1
    for _ in range(40):                         # k / (2^a 3^b), small denominators and big ones
        a = rnd.randint(0, m // 2); b = rnd.randint(0, int(m / 1.585 / 2))
        g = 2 ** a * 3 ** b
        k = rnd.randrange(1, g) if g > 1 else 1
        out.append((k, g))
    for c in [1, 2, 5, 17, 100, 10 ** 3, 10 ** 5]:   # theta = c / M and nearby
        out.append((c, M)); out.append((c * 3 + 1, 3 * M))
    for _ in range(30):                         # few-digit numbers in base 2 and 3 (two-base "sparse")
        bits = sum(2 ** rnd.randrange(m) for _ in range(rnd.randint(1, 3)))
        out.append((bits, 2 ** m))
        tr = sum(3 ** rnd.randrange(int(m / 1.585)) for _ in range(rnd.randint(1, 3)))
        out.append((tr, 3 ** int(m / 1.585)))
    for _ in range(30):                         # generic
        q = rnd.randrange(2 ** (m + 5), 2 ** (m + 6)) | 1
        out.append((rnd.randrange(1, q), q))
    return out

if __name__ == '__main__':
    rnd = random.Random(1)
    for m in [int(x) for x in sys.argv[1:]] or [40, 80, 160, 320]:
        M = 2 ** m; L = math.log(M)
        worst = None
        for p, q in candidates(m, rnd):
            th = Fraction(p, q) % 1
            if min(th, 1 - th) < Fraction(1, M):
                continue
            D, D2, D3, DB, nT, prop = stats(p, q, M)
            score = prop * L / math.log(L)
            if worst is None or score < worst[0]:
                worst = (score, p, q, D, D2, D3, DB, nT, prop)
        s, p, q, D, D2, D3, DB, nT, prop = worst
        print(f"M=2^{m}: min prop*logM/loglogM = {s:.3f}  (prop {prop:.4f}; theta={p}/{q if q < 10**12 else '~2^%d' % q.bit_length()};"
              f" D={D}/{nT}, D/(L logL)={D/(L*math.log(L)):.3f}, D2={D2}, D3={D3}, DB={DB})", flush=True)
