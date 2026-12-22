"""Certified lower (and upper) bounds for lambda(2^K, 1) with the fast kernel core2.py.

usage:  python lam2.py K D CLIST PASSNODES [TL1] [TLTOT] [BEAM] [WARM.json ...]
   D        "full" (no truncation) or an integer: for theta in the octave O_j = [2^-(j+1), 2^-j] only the terms
            with h <= 2^(j+1+D) are counted (a valid lower bound for F_mu; see lp_window.py)
            or "pD:Q" (profile LP): plain cuts and plain branch and bound, but the LP also contains rows of
            truncated sums at random points (make_profile), which makes the tree of the LP measure small
   CLIST    increasing factors c, e.g. 0.9,0.95,0.97,0.98
   PASSNODES  node budget of one certification pass
   TL1      time limit (s) of the heuristic phase 1 (negative: arithmetic oracle only, no beam search);
   TLTOT    total time limit (s)

Phase 1  cutting planes; oracle = beam search (heuristic).
Phase 2  for each c: the complete branch and bound (core2.certify_octave, octave by octave, small theta first)
         is run with the target L = c * t, t = min over the cuts of the (truncated) F_mu.  Points with value < L
         become cuts and the LP is solved again; when a pass ends with every octave certified, (mu, L) is a
         CERTIFIED lower bound:  lambda(2^K, 1) >= L.   The certificate is written at once
         (certs/c2_K{K}_D{D}.json), so that an interrupted run keeps its best result.
For D = full the dual LP solution nu is stored with the certificate; it gives the upper bound
U = max_h int f_h dnu (recomputed in exact/interval arithmetic by verify2.py).
"""
import sys, os, json, time, math
from fractions import Fraction
import numpy as np
from lam import initial_thetas, solve_lp
from core import Problem, f_rows
import core2
import arith
from lp_window import octave_of

HERE = os.path.dirname(os.path.abspath(__file__))
IMAX = int(os.environ.get('LAM_IMAX', 24)); JMAX = int(os.environ.get('LAM_JMAX', 15)); PBEAM = int(os.environ.get('LAM_PBEAM', 1 << 16))       # range of the arithmetic oracle: k/2^i (i <= IMAX), k/3^j (j <= JMAX)


class State:
    def __init__(self, K, D):
        self.K = K; self.D = D
        self.P = Problem(K, 0)
        hs = self.P.hs
        self.lg = np.array([h.bit_length() - 1 + (0 if h & (h - 1) == 0 else 1e-9) for h in hs])
        self.cuts = []; self.known = set(); self.A = np.zeros((0, len(hs)))
        self.extra = None          # fixed rows of truncated sums (profile LP), see make_profile

    def full(self):
        return self.A if self.extra is None else np.vstack([self.A, self.extra])

    def tmin(self, mu):
        return float(np.min(self.full() @ mu))

    def e(self, j):
        return self.K if self.D is None else min(j + 1 + self.D, self.K)

    def rows(self, cl):
        A = f_rows(self.P.hs, [(t.numerator, t.denominator) for t, j in cl])
        if self.D is not None:
            for i, (t, j) in enumerate(cl):
                A[i, self.lg > self.e(j)] = 0.0
        return A

    def add(self, cl, mu=None, t=None, cap=7000):
        new = []
        for c in cl:
            if self.D is None:
                c = (c[0], 0)
            if c not in self.known:
                self.known.add(c); new.append(c)
        if not new:
            return 0
        if self.A.shape[0] + len(new) > cap and mu is not None:
            slack = self.A @ mu - t
            keep = sorted(np.argsort(slack)[:int(0.6 * cap)].tolist())
            ks = set(keep)
            for i in range(len(self.cuts)):
                if i not in ks:
                    self.known.discard(self.cuts[i])
            self.A = self.A[keep]; self.cuts = [self.cuts[i] for i in keep]
        self.A = np.vstack([self.A, self.rows(new)]); self.cuts += new
        return len(new)


def centres(Qmax):
    """0 and the fractions p/q in (0, 1/2] with q = 2^i 3^j <= Qmax"""
    Q = {Fraction(0)}
    q = 1
    qs = sorted({(1 << i) * 3 ** j for i in range(12) for j in range(8) if (1 << i) * 3 ** j <= Qmax})
    for q in qs:
        for p in range(1, q // 2 + 1):
            Q.add(Fraction(p, q))
    return sorted(Q)


def cap_exp(th, K, D, Q):
    """e(theta) = min(K, D + 1 + s),  s = max over the centres c of floor(-log2 |theta - c|)"""
    best = 0
    for c in Q:
        dl = abs(th - c)
        if dl == 0:
            return K
        sc = dl.denominator.bit_length() - dl.numerator.bit_length()     # 2^(sc-1) < 1/dl < 2^(sc+1)
        if dl * (1 << sc) > 1:
            sc -= 1                                                      # now 2^-(sc+1) < dl <= 2^-sc
        best = max(best, sc)
    return min(K, D + 1 + best)


def make_profile(S, D, Qmax, m=3, seed=1, log=print):
    """Rows of TRUNCATED sums  sum_{h <= 2^e(theta)} mu(h) f_h(theta)  at random points theta = c +- 2^-s u
    (c a centre, s = 1 .. K-1, u uniform in [1, 2)).  The LP asks them to be >= t as well.  This does not change
    what is certified (F_mu >= L, by the plain branch and bound); it only steers the LP towards measures whose
    tree is small: where the truncated sum is >= t the tree stops at depth about e(theta) + 3."""
    import random
    K = S.K; rng = random.Random(seed)
    Q = centres(Qmax)
    lo = Fraction(1, 1 << K); half = Fraction(1, 2)
    pts = []
    for c in Q:
        for sc in range(1, K):
            for sg in (1, -1):
                for _ in range(m):
                    u = Fraction(rng.randrange(1 << 20, 2 << 20), 1 << 20)
                    th = c + sg * u / (1 << sc)
                    if lo <= th <= half:
                        pts.append(th)
    A = f_rows(S.P.hs, [(t.numerator, t.denominator) for t in pts])
    es = []
    for i, th in enumerate(pts):
        e = cap_exp(th, K, D, Q)
        es.append(e)
        A[i, S.lg > e] = 0.0
    S.extra = A
    log(f"  profile LP: D={D}, {len(Q)} centres (denominators <= {Qmax}), {len(pts)} truncated rows, caps {min(es)}..{max(es)}")
    return Q


def profile_check(S, mu, t, D, Q, n=1500, seed=77):
    """fraction of fresh random points whose truncated sum is < 0.97 t, < 0.9 t (information only)"""
    import random
    K = S.K; rng = random.Random(seed); tot = math.fsum(mu)
    lo = Fraction(1, 1 << K); half = Fraction(1, 2); pts = []
    while len(pts) < n:
        c = rng.choice(Q); sc = rng.randrange(1, K)
        th = c + rng.choice((1, -1)) * Fraction(rng.randrange(1 << 20, 2 << 20), 1 << 20) / (1 << sc)
        if lo <= th <= half:
            pts.append(th)
    A = f_rows(S.P.hs, [(x.numerator, x.denominator) for x in pts])
    for i, th in enumerate(pts):
        A[i, S.lg > cap_exp(th, K, D, Q)] = 0.0
    v = A @ mu / tot
    return float((v < 0.97 * t).mean()), float((v < 0.9 * t).mean())


def beam_oracle(S, mu, thr, B, Boct):
    """heuristic: points (theta, j) with (truncated) F_mu < thr"""
    P = S.P; K = S.K
    tot = math.fsum(mu)
    out = []; minf = 1e9
    if S.D is None:
        pts = P.beam_all(mu, B=B, Boct=Boct, thr=thr, keep=400)
        minf = pts[0][0]
        out = [(f, Fraction(n, 1 << d), 0) for f, n, d in pts if f < thr]
    else:
        groups = {}
        for j in range(1, K):
            groups.setdefault(S.e(j), []).append(j)
        for e, js in sorted(groups.items()):
            mj = np.where(S.lg <= e, mu, 0.0)
            if mj.sum() <= 0:
                return [], 0.0
            for j in js:
                pts = P.beam(mj, B=Boct, thr=thr, keep=60, octave=j, total=tot)
                if pts:
                    minf = min(minf, pts[0][0])
                out += [(f, Fraction(n, 1 << d), j) for f, n, d in pts if f < thr]
    out.sort(key=lambda x: x[0])
    return out, minf


def polish(S, mu, th, j):
    """local descent of the (truncated) F_mu from the point th inside the octave j (heuristic; the result is
    only used as a cut).  returns (value, theta)"""
    K = S.K; e = S.e(j)
    idx = [i for i in np.nonzero(mu > 0)[0] if S.lg[i] <= e]
    w = mu[idx] / math.fsum(mu); hl = [S.P.hs[i] for i in idx]
    Dd = K + 18; M = 1 << Dd
    n = (th.numerator << Dd) // th.denominator
    lo = 1 << (Dd - j - 1); hi = 1 << (Dd - j)
    def F(n):
        x = np.array([((h * n) % M) / M for h in hl])
        return float(w @ (4.0 * np.sin(math.pi * x) ** 2))
    n = min(max(n, lo), hi); best = F(n)
    step = 1 << max(Dd - e - 1, 0)
    while step >= 1:
        moved = 0
        while moved < 6:
            c = [(F(m), m) for m in (n - step, n + step) if lo <= m <= hi]
            if not c or min(c)[0] >= best:
                break
            best, n = min(c); moved += 1
        step >>= 1
    return best, Fraction(n, M)


def cert_pass(S, mu, L, pass_nodes, log, max_viol=300, s=11, seed=0, eps0=core2.EPS0, cmid=core2.CMID):
    """one complete pass of the branch and bound.  returns (certified, violators [(f, theta, j)], nodes, per-octave)"""
    K = S.K; viol = []; nodes = 0; per = []; ok = True
    for j in range(K - 1, 0, -1):
        r = core2.certify_octave(S.P, mu, j, L, D=S.D, s=s, chunk=256, seed=seed, eps0=eps0, cmid=cmid,
                                 max_nodes=max(pass_nodes - nodes, 1), budget=int(max(pass_nodes / 4, 10 ** 6)),
                                 collect=True)
        nodes += r['nodes']; per.append([j, r['nodes']])
        if r['violators']:
            viol += [(f, Fraction(n, 1 << d), j) for f, n, d in r['violators']]
        if not r['certified']:
            ok = False
            if not r['violators']:
                return False, viol, nodes, per, f"octave {j}: budget/unresolved (unres={r['unresolved']}, bad={r['bad']}, roots {r['roots_done']}/{r['roots']})"
        if len(viol) >= max_viol:
            break
    return ok and not viol, viol, nodes, per, ''


def run(K, D, clist, pass_nodes, tl1=600, tltot=3600, B=4096, Boct=1024, gap=0.002, warm=(), log=print, tag='',
        prof=None):
    """prof = (D', Qmax): profile LP (plain cuts and plain branch and bound, plus truncated rows in the LP)"""
    t0 = time.time()
    S = State(K, D); P = S.P
    Dn = 'full' if D is None else str(D)
    Q = None
    if prof:
        assert D is None
        Dn = f'p{prof[0]}q{prof[1]}' + (f'm{prof[2]}' if len(prof) > 2 else '')
        Q = make_profile(S, prof[0], prof[1], m=(prof[2] if len(prof) > 2 else 3), log=log)
    cl = [(th, min(octave_of(th), K - 1)) for th in sorted(initial_thetas(K, K))]
    lo = Fraction(1, 1 << K)
    cl += [(th, min(octave_of(th), K - 1) if j is None else j) for th, j in warm if lo <= th <= Fraction(1, 2)]
    S.add(cl)
    hist = []
    def lp():
        t, mu, nu = solve_lp(S.full())
        hist.append(mu)
        if prof:
            a, b = profile_check(S, mu, t, prof[0], Q)
            log(f"      profile LP={t:.6f}; fresh truncated samples below 0.97t: {a:.3f}, below 0.9t: {b:.3f}; min over the plain cuts {float(np.min(S.A @ mu)):.6f}")
        return t, mu, nu
    # ---------------- phase 1
    def heur(mu, t, use_beam=True):
        """heuristic oracles: beam search, and the fractions k/2^i, k/3^j (arith.py); returns cuts and min F"""
        pts = []; minf = 1e9; na = (0, 0)
        if use_beam:
            pts, minf = beam_oracle(S, mu, (1 - gap) * t, B, Boct)
        na = 0
        if S.D is None:
            ar = arith.arith_oracle(P, mu, (1 - gap) * t, IMAX, JMAX)
            na = len(ar)
            na0 = na
            if ar:
                minf = min(minf, ar[0][0])
                pol = [polish(S, mu, th, min(octave_of(th), K - 1)) for f, th in ar[:120]]
                minf = min(minf, min(p[0] for p in pol))
                pts = pts + [(f, th, 0) for f, th in ar] + [(f, th, 0) for f, th in pol]
            pa = arith.padic_oracle(P, mu, (1 - gap) * t, B=PBEAM)
            pa = sorted(set(pa), key=lambda x: x[0])
            na = (na0, len(pa))
            if pa:
                pol = [polish(S, mu, th, min(octave_of(th), K - 1)) for f, th in pa[:150]]
                minf = min(minf, pa[0][0], min(p[0] for p in pol))
                pts = pts + [(f, th, 0) for f, th in pa] + [(f, th, 0) for f, th in pol]
        pts.sort(key=lambda x: x[0])
        return pts, minf, na
    it = 0
    while True:
        it += 1
        t, mu, nu = lp()
        pts, minf, na = heur(mu, t, use_beam=(tl1 > 0 and time.time() - t0 < tl1))
        log(f"  K={K} D={Dn} heur it={it} rows={S.A.shape[0]} LP={t:.6f} supp={int((mu>0).sum())} viol={len(pts)} (arith, p-adic {na}) minF={minf:.5f} = {minf/t:.4f} LP [{time.time()-t0:.0f}s]")
        if not pts or time.time() - t0 > 2.5 * abs(tl1):
            break
        if S.add([(th, j) for f, th, j in pts[:1000]], mu, t) == 0:
            break
    # ---------------- phase 2
    best = None
    fn = os.path.join(HERE, 'certs', f'c2_K{K}_D{Dn}{tag}.json')
    os.makedirs(os.path.join(HERE, 'certs'), exist_ok=True)
    def save(final_nu=None, final_t=None):
        out = dict(K=K, D=D, lw=0, kernel='core2', eps0=core2.EPS0, cmid=core2.CMID, time=time.time() - t0)
        if best:
            out.update(best)
        if D is None and final_nu is not None and not prof:
            nz = np.nonzero(final_nu > 0)[0]
            out['nu'] = [[str(S.cuts[i][0].numerator), str(S.cuts[i][0].denominator), float(final_nu[i])] for i in nz]
            out['U_float'] = float(np.max(final_nu @ S.A)) + 1e-9
            out['LP_final'] = final_t
        # cuts with small slack, for warm starts
        out['profile'] = list(prof) if prof else None
        sl = S.A @ mu - float(np.min(S.A @ mu))
        out['cuts'] = [[str(S.cuts[i][0].numerator), str(S.cuts[i][0].denominator), S.cuts[i][1]] for i in np.argsort(sl)[:2500]]
        out['mu_lp'] = [[P.T[i][1], P.T[i][2], float(mu[i])] for i in np.nonzero(mu > 0)[0]]
        json.dump(out, open(fn, 'w'))
    rnd = 0; note = ''
    for c in clist:
        tries = 0
        while True:
            if time.time() - t0 > tltot:
                note = 'total time limit'; break
            # stabilisation: average of the last r LP solutions if it loses < 0.1% on the cuts
            muc = mu; tmin = S.tmin(mu); r_ = 2; ravg = 1
            while r_ <= min(len(hist), 16):
                m_ = np.mean(hist[-r_:], axis=0); tm_ = S.tmin(m_)
                if tm_ >= (1 - 0.001) * tmin:
                    muc = m_; tminc = tm_; ravg = r_
                r_ *= 2
            tminc = S.tmin(muc)
            L = c * tminc
            rnd += 1
            ok, viol, nodes, per, msg = cert_pass(S, muc, L, pass_nodes, log, seed=rnd)
            log(f"  K={K} D={Dn} bnb c={c} avg={ravg} L={L:.6f} LP={t:.6f} nodes={nodes:.3e} viol={len(viol)} "
                f"minF={min([v[0] for v in viol], default=float('nan')):.5f} certified={ok} {msg} [{time.time()-t0:.0f}s]")
            if ok:
                best = dict(L=L, c=c, LP=tminc, cert_nodes=nodes, per_octave=per,
                            mu_cert=[[P.T[i][1], P.T[i][2], float(muc[i])] for i in np.nonzero(muc > 0)[0]])
                save(nu, t)
                break
            if not viol:
                note = f'c={c}: {msg}'; break
            tries += 1
            if tries > 40:
                note = f'c={c}: too many rounds'; break
            pol = [polish(S, muc, th, j) + (j,) for f, th, j in viol[:60]]
            log(f"      violators in octaves {sorted(set(j for _, _, j in viol))}; polished min {min(p[0] for p in pol):.5f} = {min(p[0] for p in pol)/tminc:.4f} t")
            # rescue: a complete pass certifies L on every octave without violator; the octaves with violators are
            # re-run at a lower threshold Lr <= L just below the polished minima.  Then F >= Lr everywhere.
            if len(per) == K - 1 and len(viol) < 300 and not msg:
                Lr = min(L, 0.997 * min(p[0] for p in pol))
                if best is None or Lr > best['L']:
                    okr = True; nr = 0; per2 = dict((a, b) for a, b in per)
                    for j in sorted(set(j for _, _, j in viol)):
                        r = core2.certify_octave(S.P, muc, j, Lr, D=S.D, s=11, chunk=256, seed=rnd + 500, collect=True,
                                                 max_nodes=int(pass_nodes), budget=int(max(pass_nodes / 4, 10 ** 6)))
                        okr &= r['certified']; nr += r['nodes']; per2[j] = r['nodes']
                        if not okr:
                            break
                    log(f"      rescue at Lr={Lr:.6f} = {Lr/tminc:.4f} t on the violator octaves: certified={okr} ({nr:.3e} nodes)")
                    if okr:
                        best = dict(L=Lr, c=Lr / tminc, LP=tminc, cert_nodes=nodes + nr, per_octave=sorted(per2.items(), reverse=True),
                                    rescue=dict(L_pass=L, octaves=sorted(set(j for _, _, j in viol))),
                                    mu_cert=[[P.T[i][1], P.T[i][2], float(muc[i])] for i in np.nonzero(muc > 0)[0]])
                        save(nu, t)
            if S.add([(th, j) for f, th, j in viol] + [(th, j) for f, th, j in pol], mu, t) == 0:
                note = f'c={c}: violators but no new cut'; break
            t, mu, nu = lp()
            for _ in range(2):               # cheap arithmetic oracle before the next expensive pass
                pts, minf, na = heur(mu, t, use_beam=False)
                if not pts or S.add([(th, j) for f, th, j in pts[:1000]], mu, t) == 0:
                    break
                t, mu, nu = lp()
                log(f"      arith oracle: {na} points, minF={minf:.5f}; LP={t:.6f}")
        if note:
            break
    # final LP solution (upper bound for D = full)
    save(nu, t)
    Ls = 'None' if not best else f"{best['L']:.6f} (c={best['c']}, {best['cert_nodes']:.3e} nodes)"
    log(f"RESULT K={K} D={Dn}: L={Ls} LP={t:.6f} rows={S.A.shape[0]} time={time.time()-t0:.0f}s {note}")
    return best


def load_warm(files):
    w = []
    for f in files:
        c = json.load(open(f))
        if 'cuts' in c:
            w += [(Fraction(int(p), int(q)), None) for p, q, j in c['cuts']]
        if 'nu' in c:
            w += [(Fraction(int(p), int(q)), None) for p, q, _ in c['nu']]
    return w


if __name__ == '__main__':
    K = int(sys.argv[1]); prof = None
    if sys.argv[2].startswith('p'):          # pD:Qmax  = profile LP
        prof = tuple(int(x) for x in sys.argv[2][1:].split(':')); D = None
    else:
        D = None if sys.argv[2] == 'full' else int(sys.argv[2])
    clist = [float(x) for x in sys.argv[3].split(',')] if sys.argv[3] != 'none' else []
    pass_nodes = float(sys.argv[4])
    tl1 = float(sys.argv[5]) if len(sys.argv) > 5 else 600
    tltot = float(sys.argv[6]) if len(sys.argv) > 6 else 3600
    B = int(sys.argv[7]) if len(sys.argv) > 7 else 4096
    warm = load_warm(sys.argv[8:])
    def log(s):
        print(s, flush=True)
    run(K, D, clist, pass_nodes, tl1, tltot, B=B, warm=warm, log=log, prof=prof)
