"""Profile-LP measure for a certified lower bound (method of exp1146g, lam2.py; the LP pieces are imported from it).
usage: python prof.py K D c JC ROUNDS [WARM.json ...]
 1. LP with the plain cuts and the truncated rows of lam2.make_profile(D, Qmax=6, m=10); arithmetic oracles of
    arith.py until they find nothing (at most 8 rounds);
 2. ROUNDS times: collect-mode branch and bound (core2m) on the cheap octaves j = K-1 .. JC at L = c * t; the
    violators are polished and added as cuts; LP again;
 3. the measure is written to certs/prof_K{K}_D{D}.json (keys K, LP = min over all LP rows of the stored mu, mu):
    bb.py then runs the complete pass on all octaves, rescue.py finishes.
Nothing here is certified: the certificate is produced by bb.py + rescue.py for the plain statement F_mu >= L."""
import sys, os, json, time, math
from fractions import Fraction
import numpy as np
import lam2
from lam2 import State, make_profile, profile_check, polish
from lam import initial_thetas, solve_lp
from lp_window import octave_of
import arith, core2m

HERE = os.path.dirname(os.path.abspath(__file__))
K = int(sys.argv[1]); D = int(sys.argv[2]); c = float(sys.argv[3]); JC = int(sys.argv[4]); ROUNDS = int(sys.argv[5])
t0 = time.time()
def log(s):
    print(s, flush=True)
S = State(K, None); P = S.P
Q = make_profile(S, D, 6, m=10, log=log)
cl = [(th, 0) for th in sorted(initial_thetas(K, K))]
lo = Fraction(1, 1 << K); half = Fraction(1, 2)
for f in sys.argv[6:]:
    cc = json.load(open(f))
    if 'P' in cc:
        w = [Fraction(int(h[0], 16), 1 << cc['P']) for h in cc.get('nu', [])] + [Fraction(int(h[0], 16), 1 << cc['P']) for h in cc.get('cuts', [])[:1500]]
    else:
        w = [Fraction(int(x[0]), int(x[1])) for x in cc.get('cuts', [])] + [Fraction(int(x[0]), int(x[1])) for x in cc.get('nu', [])]
    cl += [(th, 0) for th in w if lo <= th <= half]
S.add(cl)
def lp():
    t, mu, nu = solve_lp(S.full())
    a, b = profile_check(S, mu, t, D, Q)
    log(f"   profile LP={t:.6f} rows={S.A.shape[0]}+{S.extra.shape[0]} supp={int((mu>0).sum())}; fresh truncated samples below 0.97t: {a:.3f}, below 0.9t: {b:.3f} [{time.time()-t0:.0f}s]")
    return t, mu
def heur(mu, t, gap=0.002):
    pts = []
    ar = arith.arith_oracle(P, mu, (1 - gap) * t, lam2.IMAX, lam2.JMAX)
    if ar:
        pol = [polish(S, mu, th, min(octave_of(th), K - 1)) for f, th in ar[:120]]
        pts += [(f, th) for f, th in ar] + pol
    pa = sorted(set(arith.padic_oracle(P, mu, (1 - gap) * t, B=lam2.PBEAM)), key=lambda x: x[0])
    if pa:
        pol = [polish(S, mu, th, min(octave_of(th), K - 1)) for f, th in pa[:150]]
        pts += [(f, th) for f, th in pa] + pol
    pts.sort(key=lambda x: x[0])
    return pts
t, mu = lp()
for it in range(8):
    pts = heur(mu, t)
    log(f"  heur it={it}: {len(pts)} points, min {pts[0][0]/t if pts else float('nan'):.4f} t")
    if not pts or S.add([(th, 0) for f, th in pts[:1000]], mu, t) == 0:
        break
    t, mu = lp()
def save():
    tm = S.tmin(mu)
    out = dict(K=K, LP=tm, LP_solver=t, profile=[D, 6, 10], mu=[[P.T[i][1], P.T[i][2], float(mu[i])] for i in np.nonzero(mu > 0)[0]],
               cuts=[[str(th.numerator), str(th.denominator), 0] for th, j in S.cuts][-3000:], time=time.time() - t0)
    json.dump(out, open(os.path.join(HERE, 'certs', f'prof_K{K}_D{D}.json'), 'w'))
    return tm
save()
for rnd in range(ROUNDS):
    tm = S.tmin(mu); L = c * tm
    viol = []; nodes = 0
    for j in range(K - 1, JC - 1, -1):
        s, d0, roots = core2m.octave_roots(K, j, 11)
        r = core2m.run_roots(P, mu, j, L, roots, d0, budget=3 * 10 ** 8)
        nodes += r['nodes']
        for n, st, nn, nv, f, N, d in r['flagged']:
            if st == 1:
                viol.append((f, Fraction(int(N), 1 << d), j))
        if len(viol) > 400:
            break
    mn = min([v[0] for v in viol], default=float('nan'))
    log(f"  round {rnd}: octaves {K-1}..{j} at L={L:.6f} = {c} t: nodes={nodes:.3e}, violator roots {len(viol)}, min {mn/tm:.4f} t [{time.time()-t0:.0f}s]")
    if not viol:
        break
    viol.sort()
    pol = [polish(S, mu, th, jj) for f, th, jj in viol[:80]]
    S.add([(th, 0) for f, th, jj in viol] + [(th, 0) for f, th in pol], mu, t)
    t, mu = lp()
    pts = heur(mu, t)
    if pts and S.add([(th, 0) for f, th in pts[:1000]], mu, t):
        t, mu = lp()
    save()
tm = save()
log(f"RESULT prof K={K} D={D}: LP(min over rows)={tm:.6f}; target L={c*tm:.6f}; time {time.time()-t0:.0f}s -> certs/prof_K{K}_D{D}.json")
