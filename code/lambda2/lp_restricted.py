"""(d) exploratory, NOT certified: approximate LP value of the restricted problem
   lambda_restr(K) = max over mu supported on {2^a 3^b <= 2^K : filt(a,b)} of min F_mu on [2^-K, 1/2],
by cutting planes with the heuristic beam oracle of core.py.
usage: python lp_restricted.py K mode:param[,mode:param...]   mode = B (b <= param) | A (a <= param) | full"""
import sys, time, json, os
from fractions import Fraction
import numpy as np
import lam
from lam import initial_thetas, solve_lp
from core import Problem, f_rows

def lp_run(K, filt, gap=0.003, maxit=40, B=2048, Boct=512, tl=600, warm=(), log=print):
    t0 = time.time()
    P = Problem(K, 0, filt)
    lo = Fraction(1, 1 << K)
    thetas = sorted(initial_thetas(K, K) | set(warm))
    A = f_rows(P.hs, [(t.numerator, t.denominator) for t in thetas])
    known = set(thetas)
    for it in range(maxit):
        t, mu, nu = solve_lp(A)
        pts = P.beam_all(mu, B=B, Boct=Boct, thr=(1 - gap) * t, octaves=True)
        viol = [v for v in pts if v[0] < (1 - gap) * t][:600]
        log(f"   it={it} rows={A.shape[0]} LP={t:.5f} supp={int((mu>0).sum())} viol={len(viol)} minF={pts[0][0]:.5f} [{time.time()-t0:.0f}s]", flush=True)
        new = []
        for f, n, d in viol:
            th = Fraction(n, 1 << d)
            if th not in known:
                known.add(th); new.append(th)
        if not new or time.time() - t0 > tl:
            break
        A = np.vstack([A, f_rows(P.hs, [(x.numerator, x.denominator) for x in new])]); thetas += new
    return t, pts[0][0], P, mu, nu, thetas

if __name__ == '__main__':
    K = int(sys.argv[1])
    for spec in sys.argv[2].split(','):
        if spec == 'full':
            filt = None
        else:
            # spec: tokens joined by '+', union of conditions:  Bn (b<=n), An (a<=n), Hn (h<=2^n)
            toks = spec.split('+')
            def filt(a, b, toks=toks):
                for tk in toks:
                    m, p = tk[0], int(tk[1:])
                    if (m == 'B' and b <= p) or (m == 'A' and a <= p) or (m == 'H' and (3 ** b) << a <= (1 << p)):
                        return True
                return False
        t, mf, P, mu, nu, th = lp_run(K, filt, log=lambda *a, **k: None)
        print(f"K={K} {spec}: nT={P.nT} LP~{t:.5f} beam-min={mf:.5f}", flush=True)
