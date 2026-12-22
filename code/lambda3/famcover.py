"""which atoms of an optimal nu (ub3 certificate) are in the structured family S*(K) of ubstruct.py (within tol/M)?"""
import sys, json, bisect
from fractions import Fraction
import ub3, ubstruct
fn = sys.argv[1]; tol = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
c = json.load(open(fn)); K = c['K']; pr = ub3.Prob(K)
fam = ubstruct.family(pr, (0, 2, 4, 6))
T = int(tol * (1 << (pr.P - K)))
tot = sum(w for _, w in c['nu']); inm = 0.0; out = []
for hx, w in c['nu']:
    N = int(hx, 16); q = bisect.bisect_left(fam, N)
    d = min(abs(fam[p] - N) for p in (q - 1, q) if 0 <= p < len(fam))
    if d <= T: inm += w / tot
    else: out.append((w / tot, N))
print(f"K={K}: family {len(fam)} atoms; nu-mass within {tol}/M of the family: {inm:.3f}; outside: {len(out)} atoms")
out.sort(reverse=True)
M = 1 << K
for w, N in out[:25]:
    th = Fraction(N, 1 << pr.P)
    # best descriptions: k/(2^i 3^j) with smallest k within 1/M
    best = None
    for i in range(0, K + 3):
        for j in range(0, pr.bmax + 2):
            D = (1 << i) * 3 ** j
            if D > 8 * M: break
            k = round(th * D)
            if k >= 1 and abs(th - Fraction(k, D)) * M <= 1.0:
                if best is None or k < best[0]: best = (k, i, j, float((th - Fraction(k, D)) * M))
    print(f"   w={w:.4f} theta*M={float(th*M):.4g}  best k/(2^i 3^j): " + (f"k={best[0] if best[0] < 10**9 else '~2^%d' % best[0].bit_length()} i={best[1]} j={best[2]} offset {best[3]:+.2f}/M" if best else "none"))
