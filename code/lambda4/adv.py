"""Adversarial searches for theta with small F_mu(theta), mu = the measure stored in an upper-bound certificate
(format of ub3.py).  Heuristic: nothing here is a proof; every point found is re-evaluated by mpk (exact residues,
double sine) and can be used as a cut (output format: 'violators' = [F, str(N), P, octave], theta = N/2^P, read by
ub3.load_warm).

usage: python adv.py CERT MODE [key=value ...]  ->  certs/adv_K{K}_{MODE}{tag}.json, log on stdout
MODE
  sumbeam   beam search over sums of S-unit fractions  theta = base + sum_t eps_t / g_t  (g_t = 2^i 3^j <= 4M):
            level 0 = {0} (+ the atoms of nu and the best cuts if seeds=1); at each level every point of the beam is
            moved by every +-1/g; kept: the BJ best distinct points per octave of theta (distinct at resolution
            1/(16M)).  Levels 1..3 from base 0 with BJ large enumerate all pairs and the best triples.
            keys: levels=5 BJ=200 seeds=1 thr=1.03
  mixed     alternating 2-adic / 3-adic beams: theta = u/2^i + v/3^j with BOTH parts deep: the best v/3^j of the
            3-adic beam (NV per j) are used as phases of 2-adic beams over all i, and conversely.
            keys: NV=3 B=4096 jmin=3 imin=3
  anneal    Metropolis walk with S-unit moves +-1/g (and polishing) from random sparse sums.  keys: n=400 steps=60 T=0.02
  lattice   LLL on the lattice {(w x, h_1 x mod Q, ..., h_n x mod Q)} for random subsets of the support and
            Q = 2^i 3^j; candidates theta = x/Q.  keys: n=18 trials=200
common keys: tag=  seed=0
"""
import sys, os, json, time, math
import numpy as np
import mpk
import ub3

HERE = os.path.dirname(os.path.abspath(__file__))


def load(fn):
    c = json.load(open(fn)); K = c['K']
    pr = ub3.Prob(K)
    mu = np.zeros(len(pr.cols))
    for a, b, w in c['mu']:
        mu[pr.index[(b, a)]] = w
    return c, pr, mu


class Ctx:
    def __init__(self, fn):
        self.c, self.pr, self.mu = load(fn)
        pr = self.pr
        self.K = pr.K; self.P = pr.P; self.LP = self.c['LP']
        self.sup = pr.support(self.mu)
        sb, sa, sw = self.sup
        o = np.argsort(-sw)
        self.tb = sb[o].astype(np.int64); self.ta = sa[o].astype(np.int64); self.tw = sw[o].copy(); self.bm = int(sb.max())
        K = self.K
        self.units = [(i, j) for i in range(0, K + 3) for j in range(0, pr.bmax + 3)
                      if 2 <= (1 << i) * 3 ** j <= (1 << (K + 2))]
        self.uvals = [(1 << pr.P) // ((1 << i) * 3 ** j) for i, j in self.units]
        self.UV = mpk.limbs_matrix_fast(self.uvals, pr.nl)
        self.mod = 1 << pr.P

    def F(self, Ns):
        return self.pr.F(Ns, self.sup)

    def octave(self, N):
        return self.P - N.bit_length()            # theta in [2^-(j+1), 2^-j)

    def moves(self, bases, thr, chunk=1500):
        """all points base +- unit; returns [(F, N)] with F < thr (N reflected into [lo, hi])"""
        pr = self.pr; n = len(self.uvals); out = []
        for s0 in range(0, len(bases), chunk):
            cur = bases[s0:s0 + chunk]; nb = len(cur)
            V = np.vstack([self.UV, mpk.limbs_matrix_fast(cur, pr.nl)])
            I1 = np.repeat(np.arange(n, n + nb, dtype=np.int64), 2 * n)
            I2 = np.tile(np.concatenate([np.arange(n, dtype=np.int64), np.arange(n, dtype=np.int64)]), nb)
            S2 = np.tile(np.concatenate([np.ones(n, dtype=np.int64), -np.ones(n, dtype=np.int64)]), nb)
            I3 = np.full(len(I1), -1, dtype=np.int64)
            Fv = mpk.combo_F(V, I1, I2, I3, S2, S2, pr.P, self.K, self.tb, self.ta, self.tw, self.bm, thr)
            for q in np.nonzero(Fv < thr)[0]:
                b = cur[int(I1[q]) - n]; u = self.uvals[int(I2[q])]
                N = pr.reflect(b + int(S2[q]) * u)
                if pr.lo <= N <= pr.hi:
                    out.append((float(Fv[q]), N))
        return out

    def finish(self, pool, mode, tag, t0, extra=None, log=print):
        """prescreen + polish the pool, write the result"""
        pr = self.pr
        seen = set(); Ns = []
        for f, N in sorted(pool):
            if N not in seen:
                seen.add(N); Ns.append(N)
        log(f"  pool: {len(Ns)} distinct points with raw F < thr; raw min {pool and min(pool)[0] / self.LP:.5f} LP")
        res = []
        if Ns:
            if len(Ns) > 3000:
                Ns = ub3.prescreen(pr, Ns[:60000], self.sup)
                Fp, Np = ub3.polish(pr, Ns, self.sup, scan=0)
            else:
                Fp, Np = ub3.polish(pr, Ns, self.sup)
            best = {}
            q = pr.P - self.K - 10
            for f, N in zip(Fp, Np):
                key = N >> q
                if key not in best or f < best[key][0]:
                    best[key] = (float(f), N)
            res = sorted(best.values())
        LP = self.LP
        mn = res[0][0] / LP if res else float('nan')
        cnt = {c: sum(1 for f, N in res if f < c * LP) for c in (0.98, 0.99, 0.995, 0.999, 1.0)}
        log(f"RESULT {mode} K={self.K}: polished min F/LP = {mn:.5f}; points below c*LP: {cnt}; time {time.time()-t0:.0f}s")
        for f, N in res[:8]:
            log(f"    F/LP={f/LP:.5f}  theta=0x{N:x}/2^{pr.P}  octave {self.octave(N)}  theta*M={N / (1 << (pr.P - self.K)):.6g}")
        out = dict(K=self.K, P=pr.P, LP=LP, source=os.path.basename(sys.argv[1]), mode=mode, minF=res[0][0] if res else None,
                   ratio=mn, counts={str(k): v for k, v in cnt.items()}, time=time.time() - t0,
                   violators=[[f, str(N), pr.P, self.octave(N)] for f, N in res if f < 1.0005 * LP][:4000])
        if extra:
            out.update(extra)
        fn = os.path.join(HERE, 'certs', f'adv_K{self.K}_{mode}{tag}.json')
        json.dump(out, open(fn, 'w'))
        return out


def sumbeam(cx, levels=5, BJ=200, seeds=1, thr=1.03, log=print):
    pr = cx.pr; K = cx.K; LP = cx.LP
    T = thr * LP
    beam = [0]
    if seeds:
        c = cx.c
        s = [int(h, 16) for h, w in c['nu']] + [int(h[0], 16) for h in c.get('cuts', [])[:1500]]
        beam += sorted(set(s))
    pool = []; known = set()
    q = pr.P - K - 4
    for lev in range(1, levels + 1):
        t1 = time.time()
        got = cx.moves(beam, T)
        buckets = {}
        for f, N in got:
            key = N >> q
            if key in known:
                continue
            known.add(key)
            buckets.setdefault(cx.octave(N), []).append((f, N))
        pool += got
        beam = []
        for j, lst in buckets.items():
            lst.sort()
            beam += [N for f, N in lst[:BJ]]
        mn = min((f for f, N in got), default=float('nan'))
        log(f"  sumbeam level {lev}: {len(got)} points below {thr} LP (raw min {mn/LP:.5f} LP), new beam {len(beam)} in {len(buckets)} octaves [{time.time()-t1:.0f}s]")
        if not beam:
            break
    return pool


def wcol_wrow(cx):
    pr = cx.pr; K = cx.K
    sb, sa, sw = cx.sup
    Wcol = []; Wrow = []
    for a in range(K + 1):
        m = sa == a; o = np.argsort(sb[m])
        Wcol.append((sb[m][o].astype(np.int64), sw[m][o].copy()))
    for b in range(pr.bmax + 1):
        m = sb == b; o = np.argsort(sa[m])
        Wrow.append((sa[m][o].astype(np.int64), sw[m][o].copy()))
    return Wcol, Wrow


def mixed(cx, NV=3, B=4096, jmin=3, imin=3, thr=1.03, tl=3600, log=print):
    pr = cx.pr; K = cx.K; LP = cx.LP; T = thr * LP; P = pr.P
    Wcol, Wrow = wcol_wrow(cx)
    jmax = int((K + 2) / ub3.LOG2_3)
    pool = []; t0 = time.time()
    # phases v/3^j from the 3-adic beam, 2-adic beams on top
    ph3 = []
    for j in range(jmin, jmax + 1):
        r, comp = ub3.beam3(pr, Wrow, j, 1.6 * LP, 1 << 14, NV)
        for f, N in r[:NV]:
            v = round(N * 3 ** j / (1 << P))
            if v % 3:
                ph3.append((j, v))
    ph2 = []
    for i in range(imin, K + 1):
        r, comp = ub3.beam2(pr, Wcol, i, 1.6 * LP, 1 << 14, NV)
        for f, N in r[:NV]:
            u = N >> (P - i)
            if u & 1:
                ph2.append((i, u))
    log(f"  mixed: {len(ph3)} phases v/3^j, {len(ph2)} phases u/2^i")
    rng = np.random.default_rng(0)
    order = [('3', x) for x in ph3] + [('2', x) for x in ph2]
    rng.shuffle(order)
    nrun = 0; mn = 9.9
    for kind, (e, c) in order:
        if time.time() - t0 > tl:
            break
        nrun += 1
        if kind == '3':
            for i in range(3, K + 1):
                r, comp = ub3.beam2(pr, Wcol, i, T, B, 6, c=int(c), j=int(e))
                pool += r
        else:
            for j in range(2, jmax + 1):
                r, comp = ub3.beam3(pr, Wrow, j, T, B, 6, c=int(c), i=int(e))
                pool += r
        if pool:
            m2 = min(pool)[0]
            if m2 < mn:
                mn = m2
        if nrun % 20 == 0:
            log(f"    {nrun}/{len(order)} phases, pool {len(pool)}, raw min {mn/LP:.5f} LP [{time.time()-t0:.0f}s]")
    log(f"  mixed: {nrun}/{len(order)} phases done")
    return pool, dict(phases_done=nrun, phases=len(order))


def anneal(cx, n=400, steps=60, T=0.02, seed=0, thr=1.03, log=print):
    """n independent walkers; a step = the best of all +-1/g moves (steepest descent); when no move improves, a
    Metropolis kick by a random unit move.  All visited points with F < thr LP are pooled."""
    pr = cx.pr; K = cx.K; LP = cx.LP; rng = np.random.default_rng(seed)
    nu_ = len(cx.uvals)
    cur = []
    for t in range(n):
        k = int(rng.integers(1, 4))
        N = 0
        for _ in range(k):
            N += int(rng.choice((-1, 1))) * cx.uvals[int(rng.integers(0, nu_))]
        N = pr.reflect(N)
        cur.append(min(max(N, pr.lo), pr.hi))
    Fc = cx.F(cur)
    pool = []
    V0 = cx.UV; n_u = nu_
    for st in range(steps):
        V = np.vstack([V0, mpk.limbs_matrix_fast(cur, pr.nl)])
        I1 = np.repeat(np.arange(n_u, n_u + n, dtype=np.int64), 2 * n_u)
        I2 = np.tile(np.concatenate([np.arange(n_u, dtype=np.int64)] * 2), n)
        S2 = np.tile(np.concatenate([np.ones(n_u, dtype=np.int64), -np.ones(n_u, dtype=np.int64)]), n)
        I3 = np.full(len(I1), -1, dtype=np.int64)
        Fv = mpk.combo_F(V, I1, I2, I3, S2, S2, pr.P, K, cx.tb, cx.ta, cx.tw, cx.bm, 9.5).reshape(n, 2 * n_u)
        moved = 0
        for t in range(n):
            row = Fv[t]
            q = int(np.argmin(row))
            if row[q] < Fc[t] - 1e-12:
                moved += 1
            else:                                 # kick: Metropolis among random moves
                q = int(rng.integers(0, 2 * n_u))
                if not (row[q] < 9.0 and rng.random() < math.exp(-(row[q] - Fc[t]) / T)):
                    continue
            if row[q] >= 9.0:
                continue
            N = pr.reflect(cur[t] + (1 if q < n_u else -1) * cx.uvals[q % n_u])
            if pr.lo <= N <= pr.hi:
                cur[t] = N; Fc[t] = row[q]
                if row[q] < thr * LP:
                    pool.append((float(row[q]), N))
        if st % 10 == 0 or st == steps - 1:
            log(f"    anneal step {st}: moved {moved}/{n}, min F/LP {Fc.min()/LP:.5f}, median {np.median(Fc)/LP:.3f}, pool {len(pool)}")
    return pool


def lll(B, delta=0.75):
    """exact integer LLL (Gram-Schmidt in Fractions); B = list of integer row vectors; returns the reduced basis"""
    from fractions import Fraction
    B = [list(map(int, r)) for r in B]; n = len(B)
    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))
    Bs = [None] * n; mu = [[Fraction(0)] * n for _ in range(n)]; nb = [Fraction(0)] * n
    def gs(upto):
        for i in range(upto + 1):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = dot(B[i], Bs[j]) / nb[j] if nb[j] else Fraction(0)
                v = [a - mu[i][j] * b for a, b in zip(v, Bs[j])]
            Bs[i] = v; nb[i] = dot(v, v)
    gs(n - 1)
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            r = round(mu[k][j])
            if r:
                B[k] = [a - r * b for a, b in zip(B[k], B[j])]
                gs(k)
        if nb[k] >= (delta - mu[k][k - 1] ** 2) * nb[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            gs(k)
            k = max(k - 1, 1)
    return B


def lattice(cx, n=18, trials=200, seed=0, thr=1.6, log=print):
    """Q = 2^i 3^j in [M, 4M]; S = n random elements of supp(mu) (weighted by mu) not dividing-related to Q trivially;
    lattice generated by (w, h_1, ..., h_n) and Q e_t; w = Q / 2^K-ish keeps x of size up to Q.  Candidates: the
    reduced basis vectors and their pairwise sums/differences -> x = first coordinate / w -> theta = x / Q."""
    pr = cx.pr; K = cx.K; LP = cx.LP; rng = np.random.default_rng(seed)
    sb, sa, sw = cx.sup
    p = sw / sw.sum()
    pool = []; allF = []
    for tr in range(trials):
        while True:
            i = int(rng.integers(0, K + 3)); j = int(rng.integers(0, pr.bmax + 3))
            Q = (1 << i) * 3 ** j
            if (1 << (K - 8)) <= Q <= (1 << (K + 2)):
                break
        idx = rng.choice(len(sw), size=n, replace=False, p=p)
        hs = [(1 << int(sa[q])) * 3 ** int(sb[q]) for q in idx]
        w = 1                                     # x is free in [0, Q): no penalty on x itself beyond w = 1
        rows = [[w] + [h % Q for h in hs]] + [[0] + [Q if t == s else 0 for s in range(n)] for t in range(n)]
        R = lll(rows)
        xs = set()
        for a in range(len(R)):
            xs.add(R[a][0] % Q)
            for b in range(a):
                xs.add((R[a][0] + R[b][0]) % Q); xs.add((R[a][0] - R[b][0]) % Q)
        Ns = []
        for x in xs:
            if x:
                N = pr.reflect((x << pr.P) // Q)
                if pr.lo <= N <= pr.hi:
                    Ns.append(N)
        if not Ns:
            continue
        Fv = cx.F(Ns)
        allF.append(float(Fv.min()))
        pool += [(float(f), N) for f, N in zip(Fv, Ns) if f < thr * LP]
        if tr % 25 == 0:
            log(f"    lattice trial {tr}: Q=2^{i}3^{j}, {len(Ns)} candidates, min F/LP {Fv.min()/LP:.4f}; best so far {min(allF)/LP:.4f}, median of trial minima {np.median(allF)/LP:.4f}")
    return pool, dict(trial_min_median=float(np.median(allF)) / LP if allF else None, trial_min_best=min(allF) / LP if allF else None)


if __name__ == '__main__':
    fn = sys.argv[1]; mode = sys.argv[2]
    kw = dict(a.split('=', 1) for a in sys.argv[3:])
    tag = kw.pop('tag', '')
    def log(s):
        print(s, flush=True)
    t0 = time.time()
    cx = Ctx(fn)
    log(f"K={cx.K} P={cx.P} LP={cx.LP:.9f} supp(mu)={len(cx.tw)} units={len(cx.uvals)} mode={mode} {kw}")
    extra = None
    if mode == 'sumbeam':
        pool = sumbeam(cx, levels=int(kw.get('levels', 5)), BJ=int(kw.get('BJ', 200)), seeds=int(kw.get('seeds', 1)),
                       thr=float(kw.get('thr', 1.03)), log=log)
        if 'dumpR' in kw:          # dyadic windows of width 2^R/M containing the pool points (input of winbb.py)
            R = int(kw['dumpR']); d0 = cx.K - R; jm = int(kw.get('jmaxdump', cx.K))
            roots = sorted({N >> (cx.P - d0) for f, N in pool if cx.octave(N) < jm})
            json.dump(dict(K=cx.K, R=R, d0=d0, thr=float(kw.get('thr', 1.03)), source=os.path.basename(fn), roots=[str(n) for n in roots]),
                      open(os.path.join(HERE, 'certs', f'pool_K{cx.K}_R{R}{tag}.json'), 'w'))
            log(f"  dumped {len(roots)} windows of width 2^{R}/M (theta >= 2^-{jm}) around {len(pool)} pool points")
    elif mode == 'mixed':
        pool, extra = mixed(cx, NV=int(kw.get('NV', 3)), B=int(kw.get('B', 4096)), tl=float(kw.get('tl', 3600)), thr=float(kw.get('thr', 1.03)), log=log)
    elif mode == 'anneal':
        pool = anneal(cx, n=int(kw.get('n', 400)), steps=int(kw.get('steps', 60)), T=float(kw.get('T', 0.02)),
                      seed=int(kw.get('seed', 0)), thr=float(kw.get('thr', 1.03)), log=log)
    elif mode == 'lattice':
        pool, extra = lattice(cx, n=int(kw.get('n', 18)), trials=int(kw.get('trials', 200)), seed=int(kw.get('seed', 0)), log=log)
    cx.finish(pool, mode, tag, t0, extra, log)
