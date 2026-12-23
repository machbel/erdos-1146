r"""Same LP as kaz_lp.py but with h restricted to P23 = {2^a} u {3^b} (mod Q).
usage: python kaz_lp_p23.py i j Np"""
import sys
import numpy as np
from scipy.optimize import linprog


def hset(Q):
    out = set()
    for g in (2, 3):
        x, seen = 1 % Q, set()
        while x not in seen:
            seen.add(x); out.add(x); x = (x * g) % Q
    return sorted(out)


def solve(Q):
    hs = np.array(hset(Q), dtype=np.int64)
    xs = np.arange(1, Q // 2 + 1, dtype=np.int64)
    A = 2 - 2 * np.cos(2 * np.pi * ((hs[:, None] * xs[None, :]) % Q) / Q)
    m, n = A.shape
    c = np.zeros(n + 1); c[-1] = 1
    res = linprog(c, A_ub=np.hstack([A, -np.ones((m, 1))]), b_ub=np.zeros(m),
                  A_eq=np.r_[np.ones(n), 0][None, :], b_eq=[1], bounds=[(0, None)] * (n + 1), method="highs")
    nu = res.x[:n]
    print(f"Q={Q} |H|={m} value={(A @ nu).max():.6f}  top:",
          [(int(xs[k]), round(float(nu[k]), 4)) for k in np.argsort(-nu)[:8] if nu[k] > 1e-6])


if __name__ == "__main__":
    i, j, Np = map(int, sys.argv[1:4]); solve(2**i * 3**j * Np)
