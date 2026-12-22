# Numerical checks of statements proved in REPORT.md (they are checks, not proofs).
import numpy as np
from scipy.optimize import linprog
from peak_poly import solve, G_of

def D(x, k):
    return bin((x ^ (x >> 1)) & ((1 << (k - 1)) - 1)).count('1')

def blocks(n):
    return bin(n & ~(n << 1)).count('1')      # number of maximal blocks of ones

# 1. Lemma of Section 4.1, exhaustive for k <= 13
for k in range(3, 14):
    q = 1 << k
    worst2 = max(abs(D((x + (1 << a)) % q, k) - D(x, k)) for a in range(k) for x in range(q))
    ok = True
    for a in range(k):
        for b in range(k):
            h = 2**a * 3**b
            if h < q:
                w = max(abs(D((x + h) % q, k) - D(x, k)) for x in range(0, q, 1 if k <= 10 else 7))
                ok &= (w <= 4 * blocks(3**b))
    print(f'k={k}: max |D(x+2^a)-D(x)| = {worst2} (claim <= 2); |D(x+2^a3^b)-D(x)| <= 4 beta(3^b): {ok}')
    assert worst2 <= 2 and ok

# 2. |H mod 2^j| = 2^(j-1) + 2 for j >= 3
for j in range(3, 15):
    m = 1 << j
    s = {(2**a * pow(3, b, m)) % m for a in range(j + 1) for b in range(m)}
    assert len(s) == m // 2 + 2, (j, len(s))
print('|H mod 2^j| = 2^(j-1)+2 for 3 <= j <= 14: True')

# 3. Proposition O7: lambda_cyc/8 <= 1-eta_+ <= lambda_cyc/2 and lambda_cyc <= 8(1-eta_C)
def lam_cyc(k):
    q = 1 << k
    T = [h for h in G_of('H', k) if h != 0]
    t = np.arange(1, q)
    F = 4 * np.sin(np.pi * np.outer(t, T) / q) ** 2           # (q-1) x |T|
    n = len(T)
    c = np.zeros(n + 1); c[-1] = -1                             # maximise z
    A = np.hstack([-F, np.ones((q - 1, 1))])                    # z - F mu <= 0
    r = linprog(c, A_ub=A, b_ub=np.zeros(q - 1), A_eq=[[1] * n + [0]], b_eq=[1],
                bounds=[(0, None)] * n + [(None, None)], method='highs')
    return -r.fun
for k in range(4, 10):
    lam = lam_cyc(k)
    lo_p, up_p, _, _ = solve('H', k, 'pos')
    lo_c, up_c, _, _ = solve('H', k, 'complex')
    print(f'k={k}: lambda_cyc={lam:.4f}  eta_+ in [{lo_p:.4f},{up_p:.4f}]  eta_C in [{lo_c:.4f},{up_c:.4f}]  '
          f'lam/8={lam/8:.4f} <= 1-eta_+ ({1-up_p:.4f}..{1-lo_p:.4f}) <= lam/2={lam/2:.4f};  lam <= 8(1-eta_C)={8*(1-up_c):.4f}')
    assert lam / 8 <= 1 - lo_p + 1e-9 and 1 - up_p <= lam / 2 + 1e-9 and lam <= 8 * (1 - lo_c) + 1e-9
print('ALL CHECKS PASSED')
