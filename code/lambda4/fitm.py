"""a + b/K least-squares fits to the certified upper bounds, before and after this folder's cuts.
usage: python fitm.py [K=U ...]     (overrides for the new values, e.g. 96=0.713597 112=0.703186)"""
import sys, numpy as np
old = {40: 0.824186, 44: 0.804899, 48: 0.793194, 56: 0.773921, 64: 0.752555, 80: 0.730444, 96: 0.713904, 112: 0.703700, 128: 0.695816, 160: 0.686647}
new = dict(old); new.update({56: 0.773884, 64: 0.752505, 80: 0.730416, 96: 0.713868})
for a in sys.argv[1:]:
    k, u = a.split('=')
    new[int(k)] = float(u)
def fit(d, kmin):
    K = np.array([k for k in sorted(d) if k >= kmin], float); U = np.array([d[int(k)] for k in K])
    A = np.vstack([np.ones_like(K), 1 / K]).T
    (a, b), *_ = np.linalg.lstsq(A, U, rcond=None)
    r = U - A @ np.array([a, b])
    return a, b, float(np.sqrt((r ** 2).mean())), float(np.abs(r).max())
for name, d in (('old U (exp1146i)', old), ('new U (this folder; K=40, 44, 48, 160 unchanged)', new)):
    for kmin in (40, 64):
        a, b, rms, mx = fit(d, kmin)
        print(f"{name}: K >= {kmin}: U = {a:.4f} + {b:.4f}/K   rms {rms:.5f}  max |res| {mx:.5f}")
print("K, old U, new U, difference, K(U_new - 0.64)")
for k in sorted(old):
    print(f"{k:4d} {old[k]:.6f} {new[k]:.6f} {new[k]-old[k]:+.6f} {k*(new[k]-0.64):.3f}")
