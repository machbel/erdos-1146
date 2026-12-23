r"""Kazhdan LP on Z/Q:  min_nu max_{h in F mod Q} int f_h dnu,  nu a probability on Z/Q \ {0}.

f_h(x) = 2 - 2 cos(2 pi h x / Q) depends only on h mod Q, and {2^a 3^b mod Q} is finite,
so this is a finite LP.  Its value is an upper bound for Kaz(F)^2 (Lemma 1.1): any optimal
nu is an explicit rational spectral measure.  Symmetric nu (x <-> -x) WLOG.

usage: python kaz_lp.py i j Np      (Q = 2^i 3^j Np, gcd(Np,6)=1)
"""
import sys
import numpy as np
from scipy.optimize import linprog


def hset(Q):
    seen = set()
    hs = []
    a_pow = 1
    seen_a = set()
    while a_pow not in seen_a:
        seen_a.add(a_pow)
        b_pow = a_pow
        seen_b = set()
        while b_pow not in seen_b:
            seen_b.add(b_pow)
            if b_pow not in seen:
                seen.add(b_pow)
                hs.append(b_pow)
            b_pow = (b_pow * 3) % Q
        a_pow = (a_pow * 2) % Q
    return hs


def solve(Q, verbose=True):
    hs = np.array(hset(Q), dtype=np.int64)
    xs = np.arange(1, Q // 2 + 1, dtype=np.int64)  # representatives of x ~ -x
    # constraint rows: for each h: sum_x nu_x f_h(x) - t <= 0
    A = 2 - 2 * np.cos(2 * np.pi * ((hs[:, None] * xs[None, :]) % Q) / Q)
    m, n = A.shape
    c = np.zeros(n + 1); c[-1] = 1
    A_ub = np.hstack([A, -np.ones((m, 1))])
    b_ub = np.zeros(m)
    A_eq = np.zeros((1, n + 1)); A_eq[0, :n] = 1
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1], bounds=[(0, None)] * (n + 1), method="highs")
    nu = res.x[:n]
    val = (A @ nu).max()
    if verbose:
        print(f"Q={Q} |H|={m} vars={n} value={val:.6f}")
        sup = np.argsort(-nu)[:12]
        print("  top atoms:", [(int(xs[k]), round(float(nu[k]), 4)) for k in sup if nu[k] > 1e-6])
    return val, xs, nu, hs


if __name__ == "__main__":
    i, j, Np = map(int, sys.argv[1:4])
    solve(2**i * 3**j * Np)
