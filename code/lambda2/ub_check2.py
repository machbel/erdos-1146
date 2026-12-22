"""Separate re-computation of the upper bounds (shares no code with lam2.py / verify.py):
U = max_{h in T_M} sum_j nu_j 4 sin^2(pi ((h p_j) mod q_j)/q_j) / sum_j nu_j, exact residues, double precision sum
(math.fsum).  Every atom must lie in [1/M, 1/2].   usage: python ub_check2.py FILE [FILE ...]"""
import json, sys, math, os
from fractions import Fraction
for f in sys.argv[1:]:
    c = json.load(open(f)); K = c['K']; M = 1 << K
    if not c.get('nu'):
        continue
    T = sorted(2 ** a * 3 ** b for a in range(K + 1) for b in range(K + 1) if 2 ** a * 3 ** b <= M)
    pts = []
    for p, q, w in c['nu']:
        p = int(p); q = int(q)
        assert Fraction(1, M) <= Fraction(p, q) <= Fraction(1, 2) and w > 0, f
        pts.append((p, q, float(w)))
    tot = math.fsum(w for _, _, w in pts)
    U = max(math.fsum(w * 4 * math.sin(math.pi * ((h * p) % q) / q) ** 2 for p, q, w in pts) for h in T) / tot
    print(f"{os.path.basename(f)}: K={K} atoms={len(pts)} |T|={len(T)} U={U:.9f} (stored float U {c.get('U_float', float('nan')):.9f})", flush=True)
