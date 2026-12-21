"""min over theta in [1/M, 1/2] of F_{mu*}(theta) for the explicit measure mu*_M of beyond_loglog.md
(1/4 uniform on powers of 2, 1/4 on powers of 3, 1/4 on T_M, 1/4 on the top band), certified by the same
branch and bound.  This is a certified lower bound for lambda(M, 1) coming from an explicit measure.
usage: python mustar.py K [K ...]"""
import sys, time
import numpy as np
from core import Problem

def mustar(P):
    K = P.K; M = 1 << K
    T = P.T
    n2 = sum(1 for h, a, b in T if b == 0); n3 = sum(1 for h, a, b in T if a == 0)
    nB = sum(1 for h, a, b in T if 2 * h > M)
    mu = np.array([0.25 * (b == 0) / n2 + 0.25 * (a == 0) / n3 + 0.25 / len(T) + 0.25 * (2 * h > M) / nB
                   for h, a, b in T])
    return mu

if __name__ == '__main__':
    for K in [int(x) for x in sys.argv[1:]]:
        for lw in (0,):
            P = Problem(K, lw); mu = mustar(P); t0 = time.time()
            pts = P.beam_all(mu, B=8192, Boct=1024)
            m = pts[0][0]; th = pts[0][1] / 2 ** pts[0][2]
            L = None
            for c in (0.999, 0.995, 0.99):
                r = P.bnb(mu, c * m)
                if r['certified']:
                    L = c * m; break
                if r['violators']:
                    m2 = min(r['violators'])
                    m = m2[0]; th = m2[1] / 2 ** m2[2]
                    r = P.bnb(mu, c * m)
                    if r['certified']:
                        L = c * m; break
            print(f"K={K} omega=2^{lw}: min F_mu* in [{L}, {m:.6f}]  (argmin near theta={th:.10g}, M*theta={th*2**K:.4g}) "
                  f"nodes={r['nodes']} [{time.time()-t0:.0f}s]", flush=True)
