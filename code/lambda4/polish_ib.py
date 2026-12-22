"""Polish the points found by ibeam.py (128-bit grid) with the multi-limb kernel and write them as cuts.
usage: python polish_ib.py CERT IBEAM.json OUT.json     (heuristic; values re-evaluated by mpk for the measure of CERT)"""
import sys, json
import adv, ub3
cx = adv.Ctx(sys.argv[1]); pr = cx.pr; K = cx.K; P = pr.P; LP = cx.LP
o = json.load(open(sys.argv[2]))
Ns = sorted({int(N) << (P - 128) for f, N, d, j in o['violators']})
res = []
if Ns:
    Fp, Np = ub3.polish(pr, Ns, cx.sup)
    best = {}
    for f, N in zip(Fp, Np):
        key = N >> (P - K - 6)
        if key not in best or f < best[key][0]:
            best[key] = (float(f), N)
    res = sorted(best.values())
json.dump(dict(K=K, P=P, LP=LP, source=sys.argv[1], mode='ibeam-polished', ibeam=sys.argv[2],
               violators=[[f, str(N), P, cx.octave(N)] for f, N in res if f < 1.0005 * LP]), open(sys.argv[3], 'w'))
cnt = {c: sum(1 for f, N in res if f < c * LP) for c in (0.97, 0.98, 0.99, 0.995, 0.999)}
print(f"RESULT polish_ib K={K} ({sys.argv[2]}): {len(res)} valleys, min F/LP = {res[0][0]/LP if res else float('nan'):.5f}, below c*LP: {cnt}")
for f, N in res[:6]:
    print(f"    F/LP={f/LP:.5f} octave {cx.octave(N)} theta=0x{N:x}/2^{P}")
