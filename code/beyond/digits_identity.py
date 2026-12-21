"""Theorem B (exact identity at theta = 2^-k) and its numerical size (d).

For M = 2^K, theta = 2^-k (1 <= k <= K), rho = 1/12, chi(n, j) = 1 if ||n / 2^j|| >= rho else 0, A_b = floor(K - b log2 3):
  D2 = min(3, k)
  D3 = sum_b chi(3^b, k)
  D  = sum_b sum_{j = max(1, k - A_b)}^{k} chi(3^b, j)
  DB = sum_b [A_b < k] chi(3^b, k - A_b)
(b runs over 0 <= b <= log_3 M).  The script (1) verifies the identity against the direct count, exactly,
(2) prints the four terms for k = K/2, and what the PROVEN tools control:
    low  = positions j <= log2(b)+2 of 3^b (2-adic periodicity),  top = the top ~log2(b) positions.
"""
import math, sys
from fractions import Fraction as F
RHO = F(1, 12)
def chi(n, j):
    r = n % (1 << j); return 12 * min(r, (1 << j) - r) >= (1 << j)
def direct(K, k):
    M = 1 << K; den = 1 << k
    det = lambda h: 12 * min(h % den, den - h % den) >= den
    T = [(a, b) for b in range(K) if 3**b <= M for a in range(K + 1) if 2**a * 3**b <= M]
    D2 = sum(det(2**a) for a in range(K + 1)); D3 = sum(det(3**b) for b in range(K) if 3**b <= M)
    D = sum(det(2**a * 3**b) for a, b in T); DB = sum(det(2**a * 3**b) for a, b in T if 2**(a + 1) * 3**b > M)
    return D2, D3, D, DB, len(T)
def formula(K, k):
    M = 1 << K; D3 = D = DB = 0; b = 0
    while 3**b <= M:
        A = (M // 3**b).bit_length() - 1
        D3 += chi(3**b, k)
        D += sum(chi(3**b, j) for j in range(max(1, k - A), k + 1))
        if A < k: DB += chi(3**b, k - A)
        b += 1
    return min(3, k), D3, D, DB
for K in (24, 40, 64):
    for k in range(1, K + 1):
        d = direct(K, k); f = formula(K, k)
        assert d[:4] == f, (K, k, d, f)
print("identity verified for K = 24, 40, 64 and all 1 <= k <= K")
print("   K     k    D2  D3/n      D/|T|    DB/n     mu*      [D, n, |T|]   D/(n log2 n)")
for K in (64, 128, 256, 512, 1024, 2048):
    k = K // 2; M = 1 << K
    D2, D3, D, DB = formula(K, k)
    n = int(K / math.log2(3)) + 1; nT = sum(((M // 3**b).bit_length()) for b in range(n))
    mu = (D2 / (K + 1) + D3 / n + D / nT + DB / n) / 4
    print(f"{K:5d} {k:5d}   {D2}  {D3/n:.3f}    {D/nT:.3f}    {DB/n:.3f}   {mu:.4f}   [{D}, {n}, {nT}]   {D/(n*math.log2(n)):.1f}")
