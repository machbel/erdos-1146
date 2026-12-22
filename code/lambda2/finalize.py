"""Collects the new certified bounds, prints the table and the fits.   usage: python finalize.py

Lower bounds: certificates certs/*.json with a field L, taken into account only if verify_log.jsonl contains a
successful second run (`rerun_core2` or `old_kernel` true) for the same file and the same L.
Upper bounds: every certificate with a measure nu; U is recomputed here in interval arithmetic (verify.upper_iv).
Old values (pub1146/notes/lambda_numerics.md, omega = 1) are in OLD.
"""
import json, glob, os, math, sys
import numpy as np
from verify import upper_iv
from analyze import fit_set

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = {6: (1.5321, 1.5368), 8: (1.3552, 1.3594), 10: (1.2275, 1.2313), 12: (1.1493, 1.1528), 14: (1.0949, 1.0983),
       16: (1.0478, 1.0511), 18: (1.0064, 1.0095), 20: (0.9638, 0.9668), 22: (0.9376, 0.9405), 24: (0.9233, 0.9262),
       26: (0.9036, 0.9064), 28: (0.8826, 0.8854), 30: (0.8676, 0.8703), 32: (0.8585, 0.8611), 34: (None, 0.8480),
       36: (0.8288, 0.8373), 40: (0.6650, 0.8313), 44: (None, 0.8135), 48: (0.5603, 0.8005), 56: (None, 0.7847),
       64: (0.3819, 0.7647), 80: (0.1516, 0.7583), 96: (0.0745, 0.7457)}

ver = {}
fnv = os.path.join(HERE, 'verify_log.jsonl')
if os.path.exists(fnv):
    for line in open(fnv):
        r = json.loads(line)
        if r.get('L') is not None and (r.get('rerun_core2') or (r.get('old_kernel') and r.get('old_kernel_jmin') == 1)):
            ver[(r['file'], round(r['L'], 12))] = r
ucache_fn = os.path.join(HERE, 'U_iv_cache.json')
ucache = json.load(open(ucache_fn)) if os.path.exists(ucache_fn) else {}
bestL = {}; bestU = {}; unver = {}
for fn in sorted(glob.glob(os.path.join(HERE, 'certs', '*.json'))):
    c = json.load(open(fn)); K = c['K']; b = os.path.basename(fn)
    if K < 16:
        continue
    if c.get('L') is not None:
        key = (b, round(c['L'], 12))
        if key in ver:
            if K not in bestL or c['L'] > bestL[K][0]:
                bestL[K] = (c['L'], b, c.get('c'), c.get('cert_nodes'), c.get('profile'), ver[key])
        else:
            if K not in unver or c['L'] > unver[K][0]:
                unver[K] = (c['L'], b)
    if c.get('nu') and not c.get('profile') and c.get('D') is None:
        ck = b + ':' + str(len(c['nu'])) + ':' + repr(c.get('U_float'))
        if ck not in ucache:
            ucache[ck] = upper_iv(c)[0]
            json.dump(ucache, open(ucache_fn, 'w'))
        U = ucache[ck]
        if K not in bestU or U < bestU[K][0]:
            bestU[K] = (U, b)

def dn(x): return math.floor(x * 1e4) / 1e4
def up(x): return math.ceil(x * 1e4) / 1e4
print("| K | old [L, U] | new L (certified, re-verified) | new U (interval arithmetic) | best [L, U] | L/U | nodes of the certificate | measure |")
print("|---|---|---|---|---|---|---|---|")
best = {}
for K in sorted(set(OLD) | set(bestL) | set(bestU)):
    Lo, Uo = OLD.get(K, (None, None))
    Ln = bestL.get(K); Un = bestU.get(K)
    L = max([x for x in (Lo, Ln[0] if Ln else None) if x is not None], default=None)
    U = min([x for x in (Uo, Un[0] if Un else None) if x is not None])
    best[K] = (L, U)
    kind = ''
    if Ln:
        kind = 'LP optimum' if not Ln[4] else f"profile LP D={Ln[4][0]}, {Ln[4][1]}"
        kind += f", c={Ln[2]}"
    print(f"| {K} | [{'-' if Lo is None else format(Lo, '.4f')}, {Uo:.4f}] | {'' if not Ln else format(dn(Ln[0]), '.4f')} | "
          f"{'' if not Un else format(up(Un[0]), '.4f')} | [{'-' if L is None else format(dn(L), '.4f')}, {up(U):.4f}] | "
          f"{'' if L is None else format(L / U, '.3f')} | {'' if not Ln or not Ln[3] else format(Ln[3], '.2e')} | {kind} |")
if unver:
    print("\nnot yet re-verified (NOT used):", {K: v for K, v in unver.items() if K not in bestL or v[0] > bestL[K][0]})

print("\nK, U, L, U*ln K, K*(U-0.68), K*(U-0.60), U*K^0.25, U*K^0.2")
for K, (L, U) in sorted(best.items()):
    print(f"  {K:3d}  {U:.4f}  {'  -   ' if L is None else format(L, '.4f')}  {U*math.log(K):.3f}  {K*(U-0.68):.2f}  {K*(U-0.60):.2f}  {U*K**0.25:.3f}  {U*K**0.2:.3f}")

Ks = np.array([K for K in sorted(best) if K >= 20], dtype=float)
Us = np.array([best[int(K)][1] for K in Ks])
fit_set(Ks, Us, "best certified upper bounds U, K >= 20", xpred=(128, 256, 1024))
m = Ks <= 64
fit_set(Ks[m], Us[m], "best certified upper bounds U, 20 <= K <= 64", xpred=(80, 96))
tight = [(K, 0.5 * (L + U)) for K, (L, U) in sorted(best.items()) if K >= 20 and L is not None and U - L < 0.025 * U]
if len(tight) > 4:
    x = np.array([t[0] for t in tight], dtype=float); y = np.array([t[1] for t in tight])
    out = fit_set(x, y, "midpoints of the intervals with U - L < 2.5% U, K >= 20", xpred=())
    print("  extrapolation of these fits against the certified intervals at larger K:")
    for K, (L, U) in sorted(best.items()):
        if K > x[-1]:
            print(f"    K={K}: [L, U] = [{'-' if L is None else format(L, '.4f')}, {U:.4f}]  " +
                  "  ".join(f"{n}: {float(g(np.array([float(K)]))[0]):.4f}" for n, g in out.items()))
