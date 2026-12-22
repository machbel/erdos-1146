"""Second, separate re-computation of the upper bounds (no code shared with ub3.py, mpk.py or verify_ub.py).
theta_j = N_j / 2^P as exact Fractions; {h theta_j} via Fraction arithmetic, rounded to a double; math.fsum.
Double precision only (error of each term < 1e-14): a cross-check, not the rigorous number.
usage: python ub_check3.py FILE [FILE ...]"""
import json, sys, math, os
from fractions import Fraction
for f in sys.argv[1:]:
    c = json.load(open(f)); K = c['K']; M = 2 ** K
    hs = []
    b = 0
    while 3 ** b <= M:
        h = 3 ** b
        while h <= M:
            hs.append(h); h *= 2
        b += 1
    pts = []
    for hx, w in c['nu']:
        th = Fraction(int(hx, 16), 2 ** c['P'])
        assert Fraction(1, M) <= th <= Fraction(1, 2) and w > 0, f
        pts.append((th.numerator, th.denominator, float(w)))
    tot = math.fsum(w for _, _, w in pts)
    U = 0.0; hbest = None
    for h in hs:
        s = math.fsum(w * 4.0 * math.sin(math.pi * (((h * p) % q) / q)) ** 2 for p, q, w in pts)
        if s > U:
            U = s; hbest = h
    U /= tot
    print(f"{os.path.basename(f)}: K={K} atoms={len(pts)} |T|={len(hs)} U={U:.9f} (stored float U {c['U_float']:.9f})", flush=True)
