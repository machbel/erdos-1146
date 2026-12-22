import json, sys, time, numpy as np
import ub3, ipm
c = json.load(open(sys.argv[1])); K = c['K']; pr = ub3.Prob(K)
Ns = sorted({int(x[0], 16) for x in c['cuts']} | {int(x[0], 16) for x in c['nu']})
A = pr.rows(Ns)
print(A.shape)
t0 = time.time(); t, mu, nu, gap = ipm.solve_game(A); t1 = time.time() - t0
print(f"ipm: t={t:.9f} gap={gap:.1e} min(A mu)={float((A@mu).min()):.9f} max(nu A)={float((nu@A).max()):.9f} supp {int((mu>0).sum())} {int((nu>0).sum())} [{t1:.1f}s]")
t0 = time.time(); t2, mu2, nu2 = ub3.solve_lp(A); print(f"highs: {t2:.9f} supp {int((mu2>0).sum())} {int((nu2>0).sum())} [{time.time()-t0:.1f}s]   cert LP {c['LP']:.9f}")
