r"""End-to-end run of the construction of Theorem 3 (REPORT.md, Section 3) for G = powers of 2,
where it is known to succeed asymptotically ({2^k} is not an essential component).

Steps: Gaussian field with dyadic frequencies 2^-k (k <= K1)  ->  level set A = {g > t} on [1,N]
       ->  start point u = last argmin of A(n) - gamma0*n  ->  shifted set A_J on [1,N'] with the
       prefix condition A_J(m) >= gamma0*m  ->  exact |A_J u (A_J + G)| on [1,N'].
Prints the resulting value  |S_J|/N' - gamma0  (an upper bound for Phi_{gamma0}(N') for G).
The value is NOT small at this size (eps ~ 6.8/K1); the run checks the mechanics, not the limit.
Usage: python pipeline_p2.py K1 KN   (frequencies 2^-k, k <= K1; N = 2^KN).  Small omega = 2^(KN-K1)
shows the failure of window uniformity (u/N not small), large omega its success.
"""
import sys, math
import numpy as np
from statistics import NormalDist

K1 = int(sys.argv[1]) if len(sys.argv) > 1 else 20
KN = int(sys.argv[2]) if len(sys.argv) > 2 else 2 * K1
N = 1 << KN   # omega = N * 2^-K1: the lowest frequency is omega/N
gamma0, kappa = 0.5, 0.02
alpha1 = gamma0 / (1 - 2 * kappa)
t = NormalDist().inv_cdf(1 - alpha1)
rng = np.random.default_rng(5)
n = np.arange(1, N + 1, dtype=np.float64)
g = np.zeros(N)
for k in range(1, K1 + 1):
    x, y = rng.standard_normal(2)
    ph = 2 * np.pi * ((np.arange(1, N + 1) & ((1 << k) - 1)) / (1 << k))
    g += x * np.cos(ph) + y * np.sin(ph)
g /= math.sqrt(K1)
A = g > t
cum = np.concatenate(([0], np.cumsum(A)))
W = cum - gamma0 * np.arange(N + 1)
u = int(np.max(np.nonzero(W == W.min())[0]))
AJ = A[u:]                      # AJ[m-1] = 1_A(u+m)
Np = N - u
cj = np.cumsum(AJ)
assert np.all(cj >= gamma0 * np.arange(1, Np + 1) - 1e-9), "prefix condition fails"
S = AJ.copy()
a = 0
while (1 << a) <= Np:
    h = 1 << a
    S[h:] |= AJ[:-h] if h < Np else False
    S[h - 1] = True              # 0 is adjoined to A: h itself is in the sumset
    a += 1
print(f"omega = {N >> K1}"); print(f"K1={K1} N={N} density of A on [1,N] = {A.mean():.4f} (target alpha'={alpha1:.4f})")
print(f"start u={u} (u/N={u / N:.5f}), N'={Np}, prefix-{gamma0} condition verified for all m <= N'")
print(f"|A_J|/N' = {AJ.mean():.4f}   |S_J|/N' = {S.mean():.4f}   |S_J|/N' - gamma0 = {S.mean() - gamma0:.4f}")
