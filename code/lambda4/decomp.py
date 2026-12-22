"""describe a point theta = N/2^P of a certificate: greedy decomposition into S-unit fractions and distance in 1/M"""
import sys, json
from fractions import Fraction
import adv
cx = adv.Ctx(sys.argv[1]); pr = cx.pr; K = cx.K; P = pr.P
for hx in sys.argv[2:]:
    N = int(hx, 16); F0 = cx.F([N])[0]
    print(f"theta=0x{hx}: F/LP={F0/cx.LP:.5f} octave {cx.octave(N)}")
    rem = N; terms = []
    for _ in range(6):
        best = None
        for (i, j), u in zip(cx.units, cx.uvals):
            for sg in (1, -1):
                r = abs(rem - sg * u)
                if best is None or r < best[0]:
                    best = (r, sg, i, j, u)
        r, sg, i, j, u = best
        rem = rem - sg * u; terms.append(f"{'+' if sg>0 else '-'}1/(2^{i}3^{j})")
        fr = cx.F([pr.reflect(N - rem)])[0] if pr.lo <= pr.reflect(N - rem) <= pr.hi else float('nan')
        print(f"   {' '.join(terms)}: remainder {rem / (1 << (P - K)):+.4g}/M, F at the sum = {fr/cx.LP:.4f} LP")
        if abs(rem) < (1 << (P - K - 6)):
            break
