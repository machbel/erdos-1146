"""(d) exploratory: where are the binding truncated rows of the profile LP?  usage: prof_dual.py K WARM D Qmax [mtot]"""
import sys, json, math
from fractions import Fraction
import numpy as np, random
import lam2
from lam2 import State, load_warm, centres, cap_exp
from lam import initial_thetas, solve_lp
from core import f_rows
K = int(sys.argv[1]); warm = load_warm([sys.argv[2]]); D = int(sys.argv[3]); Qm = int(sys.argv[4])
mtot = int(sys.argv[5]) if len(sys.argv) > 5 else 4000
S = State(K, None)
S.add([(th, 0) for th in sorted(initial_thetas(K, K))] + [(th, 0) for th, j in warm if Fraction(1, 1 << K) <= th <= Fraction(1, 2)])
Q = centres(Qm); rng = random.Random(1)
m = max(2, mtot // (len(Q) * K * 2))
pts = []
for c in Q:
    for sc in range(1, K):
        for sg in (1, -1):
            for _ in range(m):
                th = c + sg * Fraction(rng.randrange(1 << 20, 2 << 20), 1 << 20) / (1 << sc)
                if Fraction(1, 1 << K) <= th <= Fraction(1, 2):
                    pts.append((th, c, sc))
A = f_rows(S.P.hs, [(t.numerator, t.denominator) for t, c, sc in pts])
es = [cap_exp(t, K, D, Q) for t, c, sc in pts]
for i, e in enumerate(es):
    A[i, S.lg > e] = 0.0
S.extra = A
t, mu, nu = solve_lp(S.full())
n0 = S.A.shape[0]
print(f"LP={t:.5f}; dual mass on plain cuts {nu[:n0].sum():.3f}, on truncated rows {nu[n0:].sum():.3f}")
bc = {}; bs = {}
for i, (th, c, sc) in enumerate(pts):
    w = nu[n0 + i]
    bc[c] = bc.get(c, 0) + w; bs[sc] = bs.get(sc, 0) + w
print("by centre:", {str(c): round(v, 3) for c, v in bc.items()})
print("by scale s:", {s: round(v, 3) for s, v in sorted(bs.items()) if v > 0.002})
top = np.argsort(-nu[n0:])[:25]
for i in top:
    th, c, sc = pts[i]
    near = min(((abs(th - Fraction(p, q)) * q * q, Fraction(p, q)) for q in range(1, 200) for p in range(0, q // 2 + 1)), key=lambda x: x[0])
    print(f"  w={nu[n0+i]:.4f} theta={float(th):.9f} centre {c} s={sc} cap={es[i]}  best p/q (q<200): {near[1]} (|th-p/q| q^2 = {float(near[0]):.3f})")
