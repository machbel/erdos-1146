r"""Gaussian rounding of the dyadic spectral measure (Sections 3-4 of REPORT.md).

nu = uniform on theta_k = 2^-k, 1 <= k <= K1 = K//2, scale M = 2^K.
g(n) = K1^{-1/2} sum_k (X_k cos(2 pi n/2^k) + Y_k sin(2 pi n/2^k)),  A = {g > t}.
For a generating set G (powers of 2, or 3-smooth numbers, up to 2^K) we compute
  eps(G) = max_{h in G} int |e(h theta) - 1|^2 d nu          (exact, up to float rounding)
  p(G)   = P( g(0) <= t  and  g(-h) > t for some h in G )     (Monte Carlo)  = density of (A+G) \ A,
and the proved bound  min_delta [ delta/sqrt(2 pi) + |G| exp(-delta^2/(2 eps)) ].
Everything is evaluated at n = 0 (stationarity), so huge K costs nothing.
Usage: python gauss_rounding.py [samples] K1 K2 ...
"""
import sys, math
import numpy as np

def shifts(kind, K):
    M = 1 << K
    if kind == "p2":
        return [1 << a for a in range(K + 1)]
    out = []; p = 1
    while p <= M:
        q = p
        while q <= M:
            out.append(q); q *= 3
        p *= 2
    return out

def phase_table(G, K1):
    """frac(h / 2^k) for h in G, k = 1..K1, as float64 (exact residues first)."""
    P = np.empty((len(G), K1))
    for i, h in enumerate(G):
        for k in range(1, K1 + 1):
            P[i, k - 1] = (h & ((1 << k) - 1)) / float(1 << k)
    return P

def run(kind, K, samples, t, rng):
    K1 = K // 2
    G = shifts(kind, K)
    P = phase_table(G, K1)
    C = np.cos(2 * np.pi * P); Sn = np.sin(2 * np.pi * P)
    eps = float(np.max(np.mean(2 - 2 * C, axis=1)))
    X = rng.standard_normal((samples, K1)); Y = rng.standard_normal((samples, K1))
    g0 = X.sum(axis=1) / math.sqrt(K1)
    # g(-h) = K1^{-1/2} sum_k X_k cos(2 pi h/2^k) - Y_k sin(2 pi h/2^k)
    gm = (X @ C.T - Y @ Sn.T) / math.sqrt(K1)
    bd = (g0 <= t) & (gm.max(axis=1) > t)
    p = bd.mean()
    alpha = (g0 > t).mean()
    # proved bound, optimised over delta
    best = min(d / math.sqrt(2 * math.pi) + len(G) * math.exp(-d * d / (2 * eps))
               for d in np.linspace(0.01, 6, 600))
    return len(G), eps, alpha, p, min(best, 1.0)

if __name__ == "__main__":
    args = sys.argv[1:]
    samples = int(args[0]); Ks = list(map(int, args[1:]))
    rng = np.random.default_rng(1146)
    print("kind    K   |G|     eps      alpha   p=dens((A+G)\\A)   p/alpha   proved bound")
    for kind in ("p2", "s3"):
        for K in Ks:
            nG, eps, alpha, p, b = run(kind, K, samples, 0.0, rng)
            print(f"{kind:4s} {K:5d} {nG:6d}  {eps:7.4f}  {alpha:6.3f}   {p:8.4f}        {p / alpha:6.3f}    {b:6.3f}", flush=True)
