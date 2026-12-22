"""(d) How sparse are the atoms of the optimal nu?  For each atom theta the smallest r <= 3 such that
|theta - sum_{n<=r} e_n/(2^{i_n} 3^{j_n})| <= tol/M  (e_n = +-1, 2 <= 2^i 3^j <= 4M) is searched (r = 3: greedy on
the largest term only).  usage: python sparse_atoms.py CERT [tol=2]"""
import sys, json, bisect
from fractions import Fraction
fn = sys.argv[1]; tol = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
c = json.load(open(fn)); K = c['K']; P = c['P']; M = 1 << K
SC = 1 << P
units = sorted(((SC // ((1 << i) * 3 ** j)), i, j) for i in range(K + 3) for j in range(K) if 2 <= (1 << i) * 3 ** j <= 4 * M)
vals = [u[0] for u in units]
T = int(tol * (SC >> K))
def near1(x):
    """unit fraction within T of |x| (x integer, scaled by 2^P), or None"""
    x = abs(x)
    q = bisect.bisect_left(vals, x)
    for p in (q - 1, q):
        if 0 <= p < len(vals) and abs(vals[p] - x) <= T:
            return units[p]
    return None
def rep(N):
    for x in (N, SC - N):                 # theta or 1 - theta (F is even and 1-periodic)
        if x <= T: return 0, []
        u = near1(x)
        if u: return 1, [u]
    for x in (N, SC - N):
        for v, i, j in units:
            for sg in (1, -1):
                u = near1(x - sg * v)
                if u: return 2, [(v, i, j), u]
    for x in (N, SC - N):
        q = bisect.bisect_left(vals, x)
        for p in range(max(q - 3, 0), min(q + 3, len(vals))):
            for v, i, j in units:
                for sg in (1, -1):
                    u = near1(x - vals[p] - sg * v)
                    if u: return 3, [units[p], (v, i, j), u]
    return 9, []
mass = {}; tot = sum(w for _, w in c['nu']); ex = {}
for hx, w in sorted(c['nu'], key=lambda t: -t[1]):
    N = int(hx, 16)
    r, us = rep(N)
    mass[r] = mass.get(r, 0) + w / tot
    ex.setdefault(r, []).append((w / tot, N, us))
print(f"{fn}: K={K}, {len(c['nu'])} atoms, tolerance {tol}/M; nu-mass by number of S-unit terms: " + ", ".join(f"{r if r < 9 else '>3 or none'}: {m:.3f}" for r, m in sorted(mass.items())))
for r in sorted(ex):
    print(f"  r={r}: {len(ex[r])} atoms; largest: " + "; ".join(f"{w:.4f}@" + ("+".join(f"1/2^{i}3^{j}" for _, i, j in us) if us else f"{N/SC*M:.4g}/M") for w, N, us in ex[r][:6]))
