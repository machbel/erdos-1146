"""(d) Structure of the optimal measures of the certificates of ub3.py.   usage: python structure3.py CERT [CERT ...]
nu: type of each atom theta (tested in this order; tolerance 1/(2M); denominators D <= M/1024):
    tiny (M theta <= 16), k/2^i, k/3^j, k/(2^i 3^j) (i, j >= 1), low (M theta < 65536), other.
mu: masses of the axes, of the top octaves, and by quarter of the scale log2 h."""
import sys, json, math, os
from fractions import Fraction
B3 = math.log2(3)
def classify(th, K, DS):
    M = 1 << K
    if th * M <= 16:
        return 'tiny', None
    for name, Ds in DS:
        for D in Ds:
            k = round(th * D)
            if k >= 1 and abs(th - Fraction(k, D)) * M * 2 <= 1:
                return name, Fraction(k, D)
    return ('low' if th * M < 65536 else 'other'), None
CL = ['tiny', 'low', 'k/2^i', 'k/3^j', 'k/2^i3^j', 'other']
rows = []; rows2 = []; rows3 = []
for fn in sys.argv[1:]:
    c = json.load(open(fn)); K = c['K']; M = 1 << K; P = c['P']
    p2 = [1 << i for i in range(1, K) if (1 << i) * 1024 <= M]
    p3 = [3 ** j for j in range(1, K) if 3 ** j * 1024 <= M]
    mx = sorted((1 << i) * 3 ** j for i in range(1, K) for j in range(1, K) if (1 << i) * 3 ** j * 1024 <= M)
    DS = (('k/2^i', p2), ('k/3^j', p3), ('k/2^i3^j', mx))
    tot = sum(w for _, w in c['nu'])
    mass = dict.fromkeys(CL, 0.0); big = 0.0; d64 = 0.0; n2 = n3 = 0.0
    depth = {'k/2^i': [0.0] * 4, 'k/3^j': [0.0] * 4}; size = [0.0] * 4
    mdep = 0.0; msz = 0.0
    for hx, w in c['nu']:
        w /= tot
        th = Fraction(int(hx, 16), 1 << P)
        cl, fr = classify(th, K, DS)
        mass[cl] += w
        s = -math.log2(float(th)) / K                   # size of theta on the scale of K
        size[min(3, int(4 * s))] += w; msz += w * s
        if fr is not None:
            dd = math.log2(fr.denominator) / K
            if fr.denominator > 2 ** (K / 2): big += w
            if fr.denominator <= 64: d64 += w
            if cl in depth: depth[cl][min(3, int(4 * dd))] += w
            if fr == Fraction(1, 2): n2 += w
            if fr == Fraction(1, 3): n3 += w
    mu = c['mu']; sm = sum(w for a, b, w in mu)
    P2 = sum(w for a, b, w in mu if b == 0) / sm; P3 = sum(w for a, b, w in mu if a == 0) / sm
    sc = [0.0] * 4; top = [0.0] * 4
    for a, b, w in mu:
        sg = a + b * B3
        sc[min(3, int(4 * sg / K))] += w / sm
        dtop = K - sg
        for q, lim in enumerate((1, 2, 4, 8)):
            if dtop < lim: top[q] += w / sm
    inter = sum(w for a, b, w in mu if a > 0 and b > 0) / sm
    U = c['LP']
    rows.append(f"| {K} | {U:.4f} | {len(c['nu'])} | " + " | ".join(f"{mass[k]:.3f}" for k in CL) + f" | {d64:.3f} | {big:.3f} | {n2:.3f} | {n3:.3f} |")
    rows2.append(f"| {K} | " + " / ".join(f"{x:.3f}" for x in depth['k/2^i']) + " | " + " / ".join(f"{x:.3f}" for x in depth['k/3^j']) + " | " + " / ".join(f"{x:.3f}" for x in size) + f" | {msz:.3f} |")
    rows3.append(f"| {K} | {len(mu)} | {P2:.4f} | {U/3:.4f} | {P3:.4f} | {U/4:.4f} | {inter:.3f} | " + " / ".join(f"{x:.3f}" for x in sc) + " | " + " / ".join(f"{x:.3f}" for x in top) + " |")
print("nu: mass by type of atom\n| K | U | atoms | " + " | ".join(CL) + " | den<=64 | den>2^(K/2) | nu(1/2) | nu(1/3) |\n|" + "---|" * 13)
print("\n".join(rows))
print("\nnu: mass by depth log2(denominator)/K in quarters (atoms of type k/2^i; of type k/3^j), and by size -log2(theta)/K in quarters (all atoms); mean size\n| K | k/2^i: depth quarters | k/3^j: depth quarters | all atoms: size quarters | mean -log2(theta)/K |\n|---|---|---|---|---|")
print("\n".join(rows2))
print("\nmu\n| K | supp | mu{2^a} | U/3 | mu{3^b} | U/4 | interior a,b>0 | mass by quarter of log2(h)/K | mass with h > M/2, M/4, M/16, M/256 |\n|---|---|---|---|---|---|---|---|---|")
print("\n".join(rows3))
