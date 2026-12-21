"""Checks for Lemma C (reverse hypercontractivity with carries) of REPORT.md.  (d)

1. Two-point inequality (Cor. 3.3 of Mossel-O'Donnell-Regev-Steif-Sudakov, n=1):
   E f(x)g(y) >= ||f||_p ||g||_q,  (1-p)(1-q) = rho^2,  0<p,q<1.
2. The same inequality on Z/2^K for y = x + h (integer addition mod 2^K, WITH carries),
   h having independent Bernoulli(beta) bits, rho = 1-2*beta.  Exact expectation over h.
"""
import numpy as np
rng = np.random.default_rng(1)

def norm(f, p):
    return (np.mean(f ** p)) ** (1.0 / p)

def two_point(trials=200000):
    worst = np.inf
    for _ in range(trials):
        rho = rng.uniform(0, 0.999)
        p = rng.uniform(1e-4, 1 - rho ** 2) * 0.999 + 1e-5
        p = min(p, 1 - 1e-9)
        q = 1 - rho ** 2 / (1 - p)
        if not (0 < q < 1):
            continue
        f = rng.exponential(size=2) * rng.integers(0, 2, size=2)
        g = rng.exponential(size=2) * rng.integers(0, 2, size=2)
        beta = (1 - rho) / 2
        lhs = 0.5 * ((1 - beta) * (f[0] * g[0] + f[1] * g[1]) + beta * (f[0] * g[1] + f[1] * g[0]))
        rhs = norm(f, p) * norm(g, q)
        worst = min(worst, lhs - rhs)
    return worst

def carry_law(K, beta):
    Q = 1 << K
    pi = np.ones(Q)
    for h in range(Q):
        w = bin(h).count("1")
        pi[h] = beta ** w * (1 - beta) ** (K - w)
    return pi

def carry_check(K, trials=3000):
    Q = 1 << K
    worst = np.inf; worst_ratio = np.inf
    idx = (np.arange(Q)[:, None] + np.arange(Q)[None, :]) % Q      # idx[x,h] = x+h
    for t in range(trials):
        beta = rng.uniform(0.01, 0.5)
        rho = 1 - 2 * beta
        mode = t % 3
        if mode == 0:                         # symmetric exponents p=q=1-rho
            p = q = 1 - rho
        else:
            p = rng.uniform(1e-4, 1 - rho ** 2) * 0.999 + 1e-5; q = 1 - rho ** 2 / (1 - p)
        if not (0 < p < 1 and 0 < q < 1):
            continue
        kind = rng.integers(0, 3)
        if kind == 0:
            f = (rng.random(Q) < rng.uniform(0.05, 0.95)).astype(float)
            g = (rng.random(Q) < rng.uniform(0.05, 0.95)).astype(float)
        elif kind == 1:
            f = rng.exponential(size=Q); g = rng.exponential(size=Q)
        else:                                  # structured: intervals / residue classes
            a = rng.integers(1, Q); f = (np.arange(Q) < a).astype(float)
            m = 1 << rng.integers(0, K + 1); r = rng.integers(0, m)
            g = ((np.arange(Q) % m) == r).astype(float)
        if f.sum() == 0 or g.sum() == 0:
            continue
        pi = carry_law(K, beta)
        lhs = np.mean(f * (g[idx] @ pi))
        rhs = norm(f, p) * norm(g, q)
        worst = min(worst, lhs - rhs)
        if rhs > 0:
            worst_ratio = min(worst_ratio, lhs / rhs)
    return worst, worst_ratio

if __name__ == "__main__":
    print("two-point: min(lhs-rhs) over random tests =", two_point())
    for K in range(1, 8):
        w, r = carry_check(K)
        print(f"Z/2^{K} with carries: min(lhs-rhs) = {w:.3e}, min lhs/rhs = {r:.4f}")
