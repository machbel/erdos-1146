"""(d) structure of the new dual measures nu (certificates with the strong oracles).  usage: structure2.py FILE ..."""
import sys, json, math, os
from fractions import Fraction
from analyze import classify, CLASSES
print("| K | file | U | |supp nu| | tiny | low | k/2^i | k/3^j | k/2^i3^j | other | mass with denominator > 2^(K/2) | mu{2^a} | U/3 | mu{3^b} | U/4 |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for fn in sys.argv[1:]:
    c = json.load(open(fn)); K = c['K']; M = 1 << K
    if not c.get('nu'):
        continue
    tot = sum(w for _, _, w in c['nu']); mass = {}; big = 0.0
    for p, q, w in c['nu']:
        th = Fraction(int(p), int(q))
        cl, fr = classify(th, K, 0)
        mass[cl] = mass.get(cl, 0) + w / tot
        if fr is not None and fr.denominator > (1 << (K // 2)):
            big += w / tot
    mu = c['mu_lp']; s = sum(w for a, b, w in mu)
    P2 = sum(w for a, b, w in mu if b == 0) / s; P3 = sum(w for a, b, w in mu if a == 0) / s
    U = c.get('U_float') or float('nan')
    print(f"| {K} | {os.path.basename(fn)} | {U:.4f} | {len(c['nu'])} | " + " | ".join(f"{mass.get(k, 0):.3f}" for k in CLASSES)
          + f" | {big:.3f} | {P2:.3f} | {U/3:.3f} | {P3:.3f} | {U/4:.3f} |")
