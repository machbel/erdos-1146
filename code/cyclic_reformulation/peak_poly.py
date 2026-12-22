# Peak-polynomial quantity (Ruzsa's expansion lemma with complex weights).
#   eta_C(m)  = min { max_{t != 0 mod m} |p(t/m)| : p(x) = sum_{h in G} a_h e(hx), a_h complex, p(0) = 1 }
#   eta_+(m)  = the same with a_h >= 0
# G = {0} u {2^a 3^b < m}   (kind H)   or   {0} u {2^a < m}   (kind P2),   m = 2^k.
# Cutting-plane LP: |z| <= eta is replaced by Re(e^{-i phi_j} z) <= eta for J directions, so the LP value
# eta_LP satisfies  eta_LP <= eta <= eta_LP / cos(pi/J); the final p is re-evaluated exactly (FFT) and its true
# sup over t != 0 is printed (a rigorous upper bound for eta, up to floating point), together with the LP value
# (a lower bound up to the LP tolerance).  Label (d).
# usage: python peak_poly.py KIND kmin kmax
import sys, numpy as np
from scipy.optimize import linprog

def G_of(kind, k):
    m = 1 << k
    if kind == 'H':
        g = sorted({2**a * 3**b for a in range(k + 1) for b in range(k + 1) if 2**a * 3**b < m})
    else:
        g = [1 << a for a in range(k)]
    return np.array([0] + g, dtype=np.int64)

def evalp(a, G, m):
    v = np.zeros(m, complex); v[G] = a
    return np.fft.fft(v).conj() if False else np.fft.ifft(v) * m   # p(t) = sum a_h e(+ht/m)

def solve(kind, k, mode, J=32, verbose=False):
    m = 1 << k; G = G_of(kind, k); n = G.size
    phis = 2 * np.pi * np.arange(J) / J
    ts = set(range(1, min(m, 65)))            # initial cuts
    a = np.zeros(n, complex); a[:] = 1.0 / n
    for it in range(200):
        tl = np.array(sorted(ts)); ang = 2 * np.pi * np.outer(tl, G) / m          # |ts| x n
        rows = []
        for phi in phis:
            if mode == 'complex':
                rows.append(np.hstack([np.cos(ang - phi), -np.sin(ang - phi), -np.ones((tl.size, 1))]))
            else:
                rows.append(np.hstack([np.cos(ang - phi), -np.ones((tl.size, 1))]))
        A = np.vstack(rows); b = np.zeros(A.shape[0])
        if mode == 'complex':
            c = np.zeros(2 * n + 1); c[-1] = 1
            Aeq = np.zeros((2, 2 * n + 1)); Aeq[0, :n] = 1; Aeq[1, n:2 * n] = 1; beq = [1, 0]
            bounds = [(None, None)] * (2 * n) + [(0, None)]
        else:
            c = np.zeros(n + 1); c[-1] = 1
            Aeq = np.zeros((1, n + 1)); Aeq[0, :n] = 1; beq = [1]
            bounds = [(0, None) if mode == 'pos' else (None, None)] * n + [(0, None)]
        for meth in ('highs', 'highs-ipm', 'highs-ds'):
            r = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=bounds, method=meth)
            if r.status == 0:
                break
        assert r.status == 0, r.message
        x = r.x
        a = x[:n] + 1j * x[n:2 * n] if mode == 'complex' else x[:n].astype(complex)
        p = evalp(a, G, m); ab = np.abs(p); ab[0] = 0
        sup = ab.max()
        viol = np.argsort(-ab)[:400]
        new = [int(t) for t in viol if ab[t] > r.fun / np.cos(np.pi / J) * (1 + 1e-9) + 1e-9 and int(t) not in ts]
        if verbose: print(it, len(ts), r.fun, sup, len(new), flush=True)
        if not new:
            break
        ts.update(new)
    return r.fun, sup, a, G

if __name__ == '__main__':
    kind = sys.argv[1]; kmin, kmax = int(sys.argv[2]), int(sys.argv[3])
    for k in range(kmin, kmax + 1):
        out = [f'{kind} k={k}']
        for mode in ('pos', 'real', 'complex'):
            lo, sup, a, G = solve(kind, k, mode)
            out.append(f'{mode}: eta in [{lo:.4f},{sup:.4f}] l1={np.abs(a).sum():.2f} l2={np.sqrt((np.abs(a)**2).sum()):.3f}')
        print(' | '.join(out) + f' | |G|={G.size}', flush=True)
