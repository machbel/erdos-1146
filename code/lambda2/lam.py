"""Column generation for lambda(2^K, omega), omega = 2^lw, with certified two-sided bounds.

usage:  python lam.py FACTORS MAXNODES K1,K2,... [lw1,lw2,...] [BEAM] [BOCT] [GAP] [TLIMIT] [ROWCAP]
Phase 1: cutting planes with a heuristic beam-search oracle.  The LP dual nu gives a CERTIFIED upper bound U.
Phase 2: for each c in FACTORS (increasing), the complete branch and bound of core.py tries to certify
         F_mu >= c * (LP value); the largest success is the CERTIFIED lower bound L.
Results are appended to results.jsonl; certificates (mu, nu) are stored in certs/.
"""
import sys, os, json, time, math
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from core import Problem, f_rows

HERE = os.path.dirname(os.path.abspath(__file__))


def initial_thetas(K, kmin):
    lo = Fraction(1, 1 << kmin); half = Fraction(1, 2)
    S = set()
    def add(fr):
        fr = fr - math.floor(fr)
        if fr > half:
            fr = 1 - fr
        if lo <= fr <= half:
            S.add(fr)
    for j in range(1, K + 3):
        for k in (1, 3, 5, 7, 9, 11, 13, 15):
            add(Fraction(k, 1 << j))
    j = 1
    while 3 ** j <= (1 << (K + 2)):
        for k in (1, 2, 4, 5, 7, 8, 13):
            add(Fraction(k, 3 ** j))
        j += 1
    for i in range(1, 8):
        for j in range(1, 6):
            for k in (1, 5, 7):
                add(Fraction(k, (1 << i) * 3 ** j))
    for c in range(16, 16 * 12):
        add(Fraction(c, 16 << kmin))
    return S


LPMETHOD = 'highs-ipm'


def solve_lp(A):
    m, n = A.shape
    c = np.zeros(n + 1); c[-1] = -1.0
    A_ub = np.hstack([-A, np.ones((m, 1))])
    A_eq = np.ones((1, n + 1)); A_eq[0, -1] = 0.0
    # interior point + crossover is 20 times faster than dual simplex on these dense degenerate LPs
    res = linprog(c, A_ub=A_ub, b_ub=np.zeros(m), A_eq=A_eq, b_eq=[1.0],
                  bounds=[(0, None)] * n + [(None, None)], method=LPMETHOD)
    if res.status != 0:
        res = linprog(c, A_ub=A_ub, b_ub=np.zeros(m), A_eq=A_eq, b_eq=[1.0],
                      bounds=[(0, None)] * n + [(None, None)], method='highs')
    if res.status != 0:
        raise RuntimeError(res.message)
    mu = np.maximum(res.x[:n], 0.0)
    mu[mu < 1e-13] = 0.0
    mu /= mu.sum()
    nu = np.maximum(-res.ineqlin.marginals, 0.0)
    nu[nu < 1e-13] = 0.0
    nu /= nu.sum()
    return -res.fun, mu, nu


def run(K, lw, factors, warm=(), log=print, maxit=300, max_nodes=None, gap=0.001):
    """Column generation with the beam oracle (phase 1), then certification by branch and bound (phase 2).
    factors: increasing list of c; phase 2 tries to certify  F_mu >= c * min_j F_mu(theta_j)  for each c in turn
    and stops at the first c whose tree exceeds max_nodes.  Violating points found by the branch and bound are
    added as cuts and the LP is solved again."""
    t0 = time.time()
    P = Problem(K, lw)
    lo = Fraction(1, 1 << P.kmin)
    S = initial_thetas(K, P.kmin) | {th for th in warm if lo <= th <= Fraction(1, 2)}
    thetas = sorted(S)
    A = f_rows(P.hs, [(th.numerator, th.denominator) for th in thetas])
    known = set(thetas)
    state = dict(A=A, thetas=thetas)

    def add_cuts(viol, mu, tmin):
        new = []
        for f, n, d in viol:
            th = Fraction(n, 1 << d)
            if th not in known:
                known.add(th); new.append(th)
        if not new:
            return 0
        A = state['A']; thetas = state['thetas']
        if A.shape[0] > ROWCAP:
            slack = A @ mu - tmin
            order = np.argsort(slack)
            nk = int(0.55 * ROWCAP)
            keep = order[:nk]
            for i in order[nk:]:
                known.discard(thetas[i])
            A = A[keep]; thetas = [thetas[i] for i in keep]
        state['A'] = np.vstack([A, f_rows(P.hs, [(th.numerator, th.denominator) for th in new])])
        state['thetas'] = thetas + new
        return len(new)

    it = 0; heur = None; hist = []
    best = None; tot_nodes = 0; note = ''
    fi = 0; retries = 0; tries = 0
    factors = list(factors)
    need_beam = True
    while True:
        # ---- phase 1: heuristic oracle (beam search) until it finds no point below (1 - gap) * LP
        while need_beam:
            it += 1
            t, mu, nu = solve_lp(state['A'])
            hist.append(mu)
            tmin = float(np.min(state['A'] @ mu))
            pts = P.beam_all(mu, B=BEAM, Boct=BOCT, thr=(1 - gap) * tmin, octaves=(it > 1))
            heur = pts[0][0]
            viol = [v for v in pts if v[0] < (1 - gap) * tmin]
            viol.sort(); nv = len(viol); viol = viol[:MAXCUTS]
            log(f"  K={K} w=2^{lw} beam it={it} rows={state['A'].shape[0]} LP={t:.6f} supp(mu)={int((mu>0).sum())} "
                f"viol={nv} minF={heur:.5f} [{time.time()-t0:.0f}s]")
            if not viol or it >= maxit:
                break
            if time.time() - t0 > TLIMIT:
                # time limit: stop the cutting planes here.  The current LP dual nu still gives a certified
                # upper bound (a weaker one), and mu is certified below in the usual way.
                note = f'phase 1 stopped by the time limit after {it} iterations; '
                break
            if add_cuts(viol, mu, tmin) == 0:
                break
        need_beam = False
        # ---- phase 2: certification of  F_mu >= c * LP  by the complete branch and bound
        if fi >= len(factors) or it >= maxit:
            break
        c = factors[fi]
        # Stabilisation: instead of the last LP vertex, certify the average of the last r LP solutions
        # (any probability measure is admissible).  r is the largest power of 2 for which the average
        # still has value >= (1 - 0.002) * LP on all the cuts known so far.
        muc = mu; tminc = tmin; ravg = 1
        r_ = 2
        while r_ <= min(len(hist), 64):
            m_ = np.mean(hist[-r_:], axis=0)
            tm_ = float(np.min(state['A'] @ m_))
            if tm_ >= (1 - 0.002) * tmin:
                muc = m_; tminc = tm_; ravg = r_
            r_ *= 2
        L = c * tminc
        r = P.bnb(muc, L, seed=it, max_nodes=max_nodes, max_viol=1)
        tot_nodes += r['nodes']
        viol = r['violators']
        log(f"  K={K} w=2^{lw} bnb c={c} avg={ravg} L={L:.6f} LP={t:.6f} roots {r['roots_done']}/{r['roots']} nodes={r['nodes']} "
            f"viol={len(viol)} minF={min([v[0] for v in viol], default=float('nan')):.5f} unres={r['unresolved']} "
            f"certified={r['certified']} [{time.time()-t0:.0f}s]")
        if r['certified']:
            if best is None or L > best[0]:
                best = (L, c, muc.copy(), r['nodes'], r['d0'], r['dmax'])
            fi += 1; tries = 0
            continue
        if viol:
            tries += 1
            if tries > MAXTRIES:
                note += f'stopped at c={c}: more than {MAXTRIES} rounds of violators'; break
            if add_cuts(viol, mu, tmin) == 0:
                note += 'violators but no new cuts'; break
            need_beam = True
            continue
        if r['roots_done'] == r['roots'] and not r['bad'] and retries < 3:
            # no violating point, but some node at the depth cap has LB < L: the minimum is within the
            # numerical resolution of L.  Lower the target slightly and try again.
            retries += 1
            factors[fi] = c * 0.9995
            continue
        note += f'c={c}: node budget exceeded' if (r['roots_done'] < r['roots'] or r['bad']) else 'unresolved nodes'
        break
    A = state['A']; thetas = state['thetas']
    # final LP solution gives the certified upper bound (any probability measure nu gives one)
    U = float(np.max(nu @ A)) + 1e-9
    el = time.time() - t0
    nzn = np.nonzero(nu > 0)[0]; nz = np.nonzero(mu > 0)[0]
    rec = dict(K=K, lw=lw, LP=t, U=U, L=(best[0] if best else None), c=(best[1] if best else None),
               iters=it, rows=int(A.shape[0]), nodes=tot_nodes, cert_nodes=(best[3] if best else None),
               time=el, heur_min=heur, nT=P.nT, supp_mu=len(nz), supp_nu=len(nzn), note=note)
    cert = dict(rec)
    cert['mu_lp'] = [[P.T[i][1], P.T[i][2], float(mu[i])] for i in nz]
    if best:
        mb = best[2]
        cert['mu_cert'] = [[P.T[i][1], P.T[i][2], float(mb[i])] for i in np.nonzero(mb > 0)[0]]
        cert['d0'] = best[4]; cert['dmax'] = best[5]
    cert['nu'] = [[str(thetas[j].numerator), str(thetas[j].denominator), float(nu[j])] for j in nzn]
    os.makedirs(os.path.join(HERE, 'certs'), exist_ok=True)
    with open(os.path.join(HERE, 'certs', f'cert_K{K}_w{lw}.json'), 'w') as f:
        json.dump(cert, f)
    with open(os.path.join(HERE, 'results.jsonl'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    slack = A @ mu - float(np.min(A @ mu))
    carry = [thetas[i] for i in np.argsort(slack)[:1500]]
    return rec, carry


BEAM = 8192
BOCT = 1024
MAXCUTS = 800
MAXTRIES = 8
TLIMIT = 1e18     # seconds for phase 1
ROWCAP = 4500    # maximal number of cuts kept in the LP
if __name__ == '__main__':
    # usage: python lam.py FACTORS MAXNODES K1,K2,... [lw1,lw2,...] [BEAM]
    #   FACTORS  e.g. 0.997  or  0.5,0.7,0.8,0.9,0.95,0.99 ;  "none" = upper bounds only
    factors = [] if sys.argv[1] == 'none' else [float(x) for x in sys.argv[1].split(',')]
    max_nodes = float(sys.argv[2])
    Ks = [int(x) for x in sys.argv[3].split(',')]
    lws = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0, 2, 4]
    if len(sys.argv) > 5:
        BEAM = int(sys.argv[5])
    if len(sys.argv) > 6:
        BOCT = int(sys.argv[6])
    GAP = float(sys.argv[7]) if len(sys.argv) > 7 else 0.001      # stopping gap of phase 1
    if len(sys.argv) > 8:
        TLIMIT = float(sys.argv[8])
    if len(sys.argv) > 9:
        ROWCAP = int(sys.argv[9])
    warm = {lw: [] for lw in lws}
    for K in Ks:
        for lw in lws:
            if K - lw < 4:
                continue
            if not warm[lw]:
                for K0 in range(K - 1, 3, -1):
                    fn = os.path.join(HERE, 'certs', f'cert_K{K0}_w{lw}.json')
                    if os.path.exists(fn):
                        warm[lw] = [Fraction(int(p), int(q)) for p, q, w in json.load(open(fn))['nu']]
                        break
            rec, carry = run(K, lw, factors, warm=set(warm[lw]), max_nodes=max_nodes, gap=GAP)
            warm[lw] = carry
            Ls = 'None' if rec['L'] is None else f"{rec['L']:.6f}"
            print(f"RESULT K={K} omega=2^{lw}: L={Ls} (c={rec['c']}) U={rec['U']:.6f} LP={rec['LP']:.6f} heur_min={rec['heur_min']:.6f} "
                  f"iters={rec['iters']} nodes={rec['nodes']} supp mu/nu={rec['supp_mu']}/{rec['supp_nu']} "
                  f"time={rec['time']:.0f}s {rec['note']}", flush=True)
