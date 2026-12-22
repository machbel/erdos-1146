"""ub3x.py = ub3.py with one change: after `maxit` oracle passes the new cuts are added and the LP is solved once more
(no oracle pass after that last LP; the stored ratio is then nan).  Extra argument maxit=N (default 1).

Upper bounds for lambda(2^K, 1) for any K (multi-limb arithmetic): cutting planes on theta, column generation on h.

usage: python ub3.py K [key=value ...]
   tl=SECONDS   time limit (default 1800)       B=BEAM (default 32768)      gap=0.001  (cut threshold, relative)
   stop=0.003   stop when the oracles find nothing below (1-stop)*LP twice in a row
   warm=FILE[,FILE]  certificates (this folder's format or exp1146g's) whose atoms/cuts are used as initial cuts
   mixed=1      also run the beams on k/2^i + c/3^j (j <= 2) and k/3^j + c/2^i (i <= 2)
   tag=NAME     output certs/ub_K{K}{tag}.json

The LP value is max_mu min_{cuts} F_mu.  Its dual solution nu (a probability measure on the cuts) gives the
upper bound U = max_{h in T_M} int f_h dnu, which is rigorous whatever the oracles did (it is recomputed by
verify_ub.py and ub_check3.py).  The oracles (heuristic) look for theta with F_mu(theta) < LP:
  (1) 2-adic tree: F(k/2^i) = sum_l C_l(k mod 2^l); branch-and-prune on partial sums, beam B (exhaustive for
      small i); all i <= K+2;   (2) the same on k/3^j, all j with 3^j <= 4*2^K;
  (3) dense scan of [1/M, 4096/M];  (4) all k/(2^i 3^j) with i, j >= 1 and denominator <= 2^17;
  (5) local descent from every candidate.
"""
import sys, os, json, time, math
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
import mpk
import ipm

HERE = os.path.dirname(os.path.abspath(__file__))
LOG2_3 = math.log2(3)


class Prob:
    def __init__(self, K):
        self.K = K
        self.nl = (K + 64 + 31) // 32
        self.P = 32 * self.nl
        M = 1 << K
        cols = []
        b = 0
        while 3 ** b <= M:
            a = 0
            while (3 ** b) << a <= M:
                cols.append((b, a)); a += 1
            b += 1
        self.bmax = b - 1
        self.cols = cols                              # sorted by b, then a
        self.colb = np.array([c[0] for c in cols], dtype=np.int64)
        self.cola = np.array([c[1] for c in cols], dtype=np.int64)
        st = np.zeros(self.bmax + 2, dtype=np.int64)
        for b_, a_ in cols:
            st[b_ + 1] += 1
        self.colb_start = np.cumsum(st)
        self.P3 = mpk.limbs_matrix([pow(3, b_, 1 << self.P) for b_ in range(self.bmax + 1)], self.nl)
        self.lo = 1 << (self.P - K)                   # theta = 1/M
        self.hi = 1 << (self.P - 1)                   # theta = 1/2
        self.index = {c: i for i, c in enumerate(cols)}

    def N_of(self, fr):
        return (fr.numerator << self.P) // fr.denominator

    def rows(self, Ns):
        return mpk.rows(mpk.limbs_matrix_fast(Ns, self.nl), self.P, self.colb_start, self.cola, self.bmax)

    def support(self, mu):
        idx = np.nonzero(mu > 0)[0]
        return self.colb[idx].copy(), self.cola[idx].copy(), mu[idx].copy()

    def F(self, Ns, sup):
        if len(Ns) == 0:
            return np.zeros(0)
        sb, sa, sw = sup
        return mpk.fbatch(mpk.limbs_matrix_fast(Ns, self.nl), self.P, sb, sa, sw, int(sb.max()))

    def reflect(self, N):
        N %= (1 << self.P)
        return min(N, (1 << self.P) - N)


def initial_Ns(pr):
    K = pr.K; S = set()
    def add(fr):
        fr = fr - math.floor(fr)
        if fr > Fraction(1, 2):
            fr = 1 - fr
        N = pr.N_of(fr)
        if pr.lo <= N <= pr.hi:
            S.add(N)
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
        add(Fraction(c, 16 << K))
    return S


def solve_lp_highs(A):
    m, n = A.shape
    c = np.zeros(n + 1); c[-1] = -1.0
    A_ub = np.hstack([-A, np.ones((m, 1))])
    A_eq = np.ones((1, n + 1)); A_eq[0, -1] = 0.0
    res = None
    for method in ('highs-ipm', 'highs'):
        res = linprog(c, A_ub=A_ub, b_ub=np.zeros(m), A_eq=A_eq, b_eq=[1.0],
                      bounds=[(0, None)] * n + [(None, None)], method=method)
        if res.status == 0:
            break
    if res.status != 0:
        raise RuntimeError(res.message)
    mu = np.maximum(res.x[:n], 0.0); mu[mu < 1e-13] = 0.0; mu /= mu.sum()
    nu = np.maximum(-res.ineqlin.marginals, 0.0); nu[nu < 1e-13] = 0.0; nu /= nu.sum()
    return -res.fun, mu, nu


def solve_lp(A):
    """matrix game max_mu min_i (A mu)_i: dense interior point (ipm.py); HiGHS if the result is not accurate"""
    if os.environ.get('UB_LP', 'ipm') == 'ipm' and min(A.shape) >= 50:
        try:
            t, mu, nu, gap = ipm.solve_game(A)
            lo = float((A @ mu).min()); hi = float((nu @ A).max())
            if np.isfinite(lo) and np.isfinite(hi) and hi - lo < 3e-7:
                return 0.5 * (lo + hi), mu, nu
            if os.environ.get('UB_LP_DEBUG'):
                print(f"      [ipm not accurate: shape {A.shape} gap {gap:.2e} lo {lo:.9f} hi {hi:.9f}]", flush=True)
        except Exception as e:
            if os.environ.get('UB_LP_DEBUG'):
                print(f"      [ipm exception {e!r}]", flush=True)
    return solve_lp_highs(A)


# ------------------------------------------------------------------------------------------------ oracles
def frac_float(num, den):
    """(num mod den)/den as a float"""
    num %= den
    return float(Fraction(num, den))


def beam2(pr, Wcol, i, thr, B, keep, c=0, j=0):
    """theta = k/2^i + c/3^j, k odd.  Wcol[a] = (b array, weight array).  Returns ([(F, N)], complete)"""
    K = pr.K; P = pr.P
    const = 0.0
    if j:
        for a in range(i, K + 1):
            wb, wv = Wcol[a]
            for b, w in zip(wb.tolist(), wv.tolist()):
                if b < j:
                    const += w * 4 * math.sin(math.pi * frac_float((1 << a) * c, 3 ** (j - b))) ** 2
    nlim = (i + 31) // 32
    R = np.zeros((1, nlim), dtype=np.uint64); part = np.array([const])
    complete = True
    for l in range(1, i + 1):
        a = i - l
        if a <= K:
            wb, wv = Wcol[a]
        else:
            wb = np.zeros(0, dtype=np.int64); wv = np.zeros(0)
        ph = np.zeros(len(wb))
        if j:
            for q, b in enumerate(wb.tolist()):
                if b < j:
                    ph[q] = frac_float((1 << a) * c, 3 ** (j - b))
        if l == 1:
            R[0, 0] = 1
            cst = 0.0
            for q in range(len(wb)):
                cst += wv[q] * 4 * math.sin(math.pi * (0.5 + ph[q])) ** 2     # 3^b/2 = 1/2 mod 1
            part = part + cst
            continue
        R, part = mpk.level2(R, part, l, wb, wv, ph, pr.P3)
        m = part < thr
        if not m.all():
            R = R[m]; part = part[m]
        if len(part) > B:
            sel = np.argpartition(part, B)[:B]
            R = R[sel]; part = part[sel]; complete = False
        if len(part) == 0:
            return [], complete
    sel = np.argsort(part)[:keep + 8]
    out = []
    off = (c << P) // (3 ** j) if j else 0
    for t in sel:
        N = pr.reflect((mpk.from_limbs(R[t]) << (P - i)) + off)
        if pr.lo <= N <= pr.hi:
            out.append((float(part[t]), N))
    return out[:keep], complete


def beam3(pr, Wrow, j, thr, B, keep, c=0, i=0):
    """theta = k/3^j + c/2^i, 3 does not divide k.  Wrow[b] = (a array, weight array)"""
    K = pr.K; P = pr.P
    const = 0.0
    if i:
        for b in range(j, pr.bmax + 1):
            wa, wv = Wrow[b]
            for a, w in zip(wa.tolist(), wv.tolist()):
                if a < i:
                    const += w * 4 * math.sin(math.pi * frac_float(3 ** b * c, 1 << (i - a))) ** 2
    X = np.zeros((1, pr.nl), dtype=np.uint64); part = np.array([const])
    complete = True
    for l in range(1, j + 1):
        b = j - l
        if b <= pr.bmax:
            wa, wv = Wrow[b]
        else:
            wa = np.zeros(0, dtype=np.int64); wv = np.zeros(0)
        ph = np.zeros(len(wa))
        if i:
            for q, a in enumerate(wa.tolist()):
                if a < i:
                    ph[q] = frac_float(3 ** b * c, 1 << (i - a))
        X, part = mpk.level3(X, part, P, wa, wv, ph, l == 1)
        m = part < thr
        if not m.all():
            X = X[m]; part = part[m]
        if len(part) > B:
            sel = np.argpartition(part, B)[:B]
            X = X[sel]; part = part[sel]; complete = False
        if len(part) == 0:
            return [], complete
    sel = np.argsort(part)[:keep + 8]
    off = (c << P) >> i if i else 0
    out = [(float(part[t]), pr.reflect(mpk.from_limbs(X[t]) + off)) for t in sel]
    return [(f, N) for f, N in out if pr.lo <= N <= pr.hi][:keep], complete


CAP = 15000          # candidates kept per arithmetic oracle (raw value below 1.03 LP)


def prescreen(pr, Ns, sup, scan=64, keep=3000, chunk=1500):
    """offset scan s/(8M), |s| <= scan, around each N; returns the `keep` points with the lowest scanned value.
    (The minimum next to a structured point can be 2-3 % below the value AT the point: selecting the candidates
    by their raw value loses such minima.)"""
    st = 1 << (pr.P - pr.K - 3)
    offs = list(range(-scan, scan + 1)); no = len(offs)
    best = []
    for q in range(0, len(Ns), chunk):
        cur = Ns[q:q + chunk]
        allN = [min(max(x + o * st, pr.lo), pr.hi) for x in cur for o in offs]
        Fv = pr.F(allN, sup).reshape(len(cur), no)
        j = np.argmin(Fv, axis=1)
        best += [(float(Fv[t, j[t]]), allN[t * no + int(j[t])]) for t in range(len(cur))]
    best.sort()
    seen = set(); out = []
    for f, N in best:
        if N not in seen:
            seen.add(N); out.append(N)
            if len(out) >= keep:
                break
    return out


def polish(pr, Ns, sup, moves=8, depth=26, scan=64):
    """local descent (pattern search) of F from each N, inside [1/M, 1/2]; before it, F is scanned at the offsets
    s/(8M), |s| <= scan (F oscillates at the scale 1/M: several local minima sit next to a structured point)"""
    cur = [min(max(n, pr.lo), pr.hi) for n in Ns]
    n = len(cur)
    if n == 0:
        return np.zeros(0), []
    if scan:
        st = 1 << (pr.P - pr.K - 3)
        offs = list(range(-scan, scan + 1))
        allN = [min(max(x + o * st, pr.lo), pr.hi) for x in cur for o in offs]
        Fv = pr.F(allN, sup).reshape(n, len(offs))
        j = np.argmin(Fv, axis=1)
        cur = [allN[t * len(offs) + int(j[t])] for t in range(n)]
    Fc = pr.F(cur, sup)
    step = 1 << (pr.P - pr.K - 4)
    for _ in range(depth):
        for rep in range(moves):
            cand = [min(max(x - step, pr.lo), pr.hi) for x in cur] + [min(max(x + step, pr.lo), pr.hi) for x in cur]
            Fv = pr.F(cand, sup)
            moved = False
            for t in range(n):
                fm, fp = Fv[t], Fv[n + t]
                if fm < Fc[t] and fm <= fp:
                    Fc[t] = fm; cur[t] = cand[t]; moved = True
                elif fp < Fc[t]:
                    Fc[t] = fp; cur[t] = cand[n + t]; moved = True
            if not moved:
                break
        step >>= 1
    return Fc, cur


_ST = {}
def struct_oracle(pr, sup, thr):
    """the structured family S*(K) of ubstruct.py (staircase atoms, small numerators); raw values below thr"""
    K = pr.K
    if K not in _ST:
        import ubstruct
        fam = ubstruct.family(pr, (0, 2, 4, 6))
        _ST[K] = (fam, mpk.limbs_matrix_fast(fam, pr.nl))
    fam, V = _ST[K]
    n = len(fam)
    sb, sa, sw = sup
    o = np.argsort(-sw)
    I1 = np.arange(n, dtype=np.int64); I2 = np.full(n, -1, dtype=np.int64); S1 = np.ones(n, dtype=np.int64)
    Fv = mpk.combo_F(V, I1, I2, I2, S1, S1, pr.P, K, sb[o].astype(np.int64), sa[o].astype(np.int64), sw[o].copy(), int(sb.max()), thr)
    q = np.nonzero(Fv < thr)[0]
    q = q[np.argsort(Fv[q])[:CAP]]
    return [(float(Fv[i]), fam[i]) for i in q]


_SN = {}
def smallnum_oracle(pr, sup, thr):
    """theta = k/h with a small numerator:  k/3^j (k < 3^11),  k/2^i (k < 2^17),  k/(2^i 3^j) (i, j >= 1, k < 1024);
    h <= 4M.  returns [(F, N)] with raw F < thr (at most 1500)"""
    K = pr.K
    if K not in _SN:
        units = [(i, j) for i in range(0, K + 3) for j in range(0, pr.bmax + 3) if 2 <= (1 << i) * 3 ** j <= (1 << (K + 2))]
        vals = [(1 << pr.P) // ((1 << i) * 3 ** j) for i, j in units]
        I = []; Km = []
        k3 = np.array([k for k in range(1, 3 ** 11) if k % 3], dtype=np.int64)
        k2 = np.arange(1, 1 << 17, 2, dtype=np.int64)
        k6 = np.array([k for k in range(1, 1024) if k % 2 and k % 3], dtype=np.int64)
        for q, (i, j) in enumerate(units):
            ks = k3 if i == 0 else (k2 if j == 0 else k6)
            ks = ks[ks * 2 < (1 << i) * 3 ** j] if (1 << i) * 3 ** j < (1 << 40) else ks
            I.append(np.full(len(ks), q, dtype=np.int64)); Km.append(ks)
        _SN[K] = (vals, mpk.limbs_matrix_fast(vals, pr.nl), np.concatenate(I), np.concatenate(Km))
    vals, V, I, Km = _SN[K]
    sb, sa, sw = sup
    o = np.argsort(-sw)
    tb = sb[o].astype(np.int64); ta = sa[o].astype(np.int64); tw = sw[o].copy(); bm = int(sb.max())
    out = []
    for s0 in range(0, len(I), 4000000):
        Fv = mpk.smallnum_F(V, I[s0:s0 + 4000000], Km[s0:s0 + 4000000], pr.P, K, tb, ta, tw, bm, thr)
        for q in np.nonzero(Fv < thr)[0]:
            N = pr.reflect(int(Km[s0 + q]) * vals[I[s0 + q]])
            if pr.lo <= N <= pr.hi:
                out.append((float(Fv[q]), N))
    out.sort()
    return out[:CAP]


_SU = {}
def sunit_oracle(pr, sup, thr, maxpairs=4e7, ntriple=2000000, seed=0):
    """sparse sums of S-unit fractions:  r/(2^i 3^j) (r <= 25),  1/h1 +- 1/h2,  random 1/h1 +- 1/h2 +- 1/h3,
    with 2 <= h = 2^i 3^j <= 4M.  returns [(F, N)] (raw values below thr; at most 1500)"""
    K = pr.K
    if K not in _SU:
        units = [(i, j) for i in range(0, K + 3) for j in range(0, pr.bmax + 3) if 2 <= (1 << i) * 3 ** j <= (1 << (K + 2))]
        vals = [(1 << pr.P) // ((1 << i) * 3 ** j) for i, j in units]
        _SU[K] = (units, vals, mpk.limbs_matrix_fast(vals, pr.nl))
    units, vals, V = _SU[K]
    n = len(vals)
    sb, sa, sw = sup
    o = np.argsort(-sw)
    tb = sb[o].astype(np.int64); ta = sa[o].astype(np.int64); tw = sw[o].copy(); bm = int(sb.max())
    out = []
    # one term
    Ns = [pr.reflect((r << pr.P) // ((1 << i) * 3 ** j)) for i, j in units for r in range(1, 26) if r % 2 and r % 3 or r == 1]
    Ns = sorted({N for N in Ns if pr.lo <= N <= pr.hi})
    Fv = pr.F(Ns, sup)
    out += [(float(Fv[q]), Ns[q]) for q in np.nonzero(Fv < thr)[0]]
    rng = np.random.default_rng(seed)
    def run(I1, I2, I3, S2, S3):
        Fv = mpk.combo_F(V, I1, I2, I3, S2, S3, pr.P, K, tb, ta, tw, bm, thr)
        res = []
        for q in np.nonzero(Fv < thr)[0]:
            N = vals[I1[q]] + int(S2[q]) * vals[I2[q]] + (int(S3[q]) * vals[I3[q]] if I3[q] >= 0 else 0)
            N = pr.reflect(N)
            if pr.lo <= N <= pr.hi:
                res.append((float(Fv[q]), N))
        return res
    npairs = n * (n - 1)          # both signs
    if npairs <= maxpairs:
        blk = max(1, int(4e6 // n))
        for s0 in range(0, n, blk):
            I1 = np.concatenate([np.full(n - 1 - q, q, dtype=np.int64) for q in range(s0, min(s0 + blk, n))])
            I2 = np.concatenate([np.arange(q + 1, n, dtype=np.int64) for q in range(s0, min(s0 + blk, n))])
            if len(I1) == 0:
                continue
            I3 = np.full(len(I1), -1, dtype=np.int64)
            for sg in (1, -1):
                S = np.full(len(I1), sg, dtype=np.int64)
                out += run(I1, I2, I3, S, S)
    else:
        m = int(maxpairs)
        for s0 in range(0, m, 4000000):
            mm = min(4000000, m - s0)
            I1 = rng.integers(0, n, mm); I2 = rng.integers(0, n, mm)
            I3 = np.full(mm, -1, dtype=np.int64); S = rng.choice(np.array([1, -1]), mm)
            out += run(I1, I2, I3, S, S)
    for s0 in range(0, ntriple, 2000000):
        mm = min(2000000, ntriple - s0)
        I1 = rng.integers(0, n, mm); I2 = rng.integers(0, n, mm); I3 = rng.integers(0, n, mm)
        out += run(I1, I2, I3, rng.choice(np.array([1, -1]), mm), rng.choice(np.array([1, -1]), mm))
    out.sort()
    return out[:CAP]


_MIX = {}
_LOW = {}
def mixed_small(pr, qmax=1 << 17):
    if pr.K not in _MIX:
        Ns = []
        for i in range(1, 18):
            for j in range(1, 11):
                q = (1 << i) * 3 ** j
                if q > qmax:
                    continue
                for k in range(1, q // 2 + 1):
                    if k % 2 and k % 3:
                        N = (k << pr.P) // q
                        if N >= pr.lo:
                            Ns.append(N)
        _MIX[pr.K] = (Ns, mpk.limbs_matrix(Ns, pr.nl))
    return _MIX[pr.K]


def oracles(pr, mu, t, B=1 << 15, Bex=1 << 21, keep=12, loose=1.03, mixed=False, log=None, irange=None, jrange=None, seed=0, extra=()):
    """returns (candidates [(F, N)] polished, sorted; info dict)"""
    K = pr.K
    sup = pr.support(mu)
    sb, sa, sw = sup
    Wcol = []; Wrow = []
    for a in range(K + 1):
        m = sa == a
        o = np.argsort(sb[m])
        Wcol.append((sb[m][o].astype(np.int64), sw[m][o].copy()))
    for b in range(pr.bmax + 1):
        m = sb == b
        o = np.argsort(sa[m])
        Wrow.append((sa[m][o].astype(np.int64), sw[m][o].copy()))
    thr = loose * t
    cand = []; info = {}
    t0 = time.time(); ninc = 0; raw_min = 9.9
    for i in (irange or range(2, K + 1)):
        r, comp = beam2(pr, Wcol, i, thr, Bex if i <= 22 else B, keep)
        ninc += (not comp)
        cand += r
        if r:
            raw_min = min(raw_min, r[0][0])
    info['t2'] = time.time() - t0; info['inc2'] = ninc
    t0 = time.time(); ninc = 0
    jmax = int((K + 2) / LOG2_3)
    for j in (jrange or range(1, jmax + 1)):
        r, comp = beam3(pr, Wrow, j, thr, Bex if j <= 13 else B, keep)
        ninc += (not comp)
        cand += r
        if r:
            raw_min = min(raw_min, r[0][0])
    info['t3'] = time.time() - t0; info['inc3'] = ninc; info['raw_min'] = raw_min
    if mixed:
        t0 = time.time()
        for (c, j) in ((1, 1), (1, 2), (2, 2), (4, 2)):
            for i in range(2, K + 1):
                r, comp = beam2(pr, Wcol, i, thr, B // 4, keep // 2, c=c, j=j)
                cand += r
        for (c, i) in ((1, 1), (1, 2)):
            for j in range(1, jmax + 1):
                r, comp = beam3(pr, Wrow, j, thr, B // 4, keep // 2, c=c, i=i)
                cand += r
        info['tmix'] = time.time() - t0
    # low region: theta = s/(16 M), 16 <= s <= 16*65536
    t0 = time.time()
    if K not in _LOW:
        sh = pr.P - K - 4
        Nl = [s << sh for s in range(16, 16 * 65536 + 1)]
        _LOW[K] = (Nl, mpk.limbs_matrix_fast(Nl, pr.nl))
    Ns, NLl = _LOW[K]
    Fv = mpk.fbatch(NLl, pr.P, sb, sa, sw, int(sb.max()))
    loc = np.nonzero((Fv[1:-1] <= Fv[:-2]) & (Fv[1:-1] <= Fv[2:]) & (Fv[1:-1] < thr))[0] + 1
    loc = loc[np.argsort(Fv[loc])[:400]]
    cand += [(float(Fv[q]), Ns[q]) for q in loc] + [(float(Fv[0]), Ns[0])]
    # small mixed denominators
    Nm, NLm = mixed_small(pr)
    Fv = mpk.fbatch(NLm, pr.P, sb, sa, sw, int(sb.max()))
    loc = np.argsort(Fv)[:300]
    cand += [(float(Fv[q]), Nm[q]) for q in loc if Fv[q] < thr]
    info['tlow'] = time.time() - t0
    t0 = time.time()
    su = sunit_oracle(pr, sup, 1.03 * t, seed=seed)
    sn = smallnum_oracle(pr, sup, 1.03 * t)
    stc = struct_oracle(pr, sup, 1.03 * t)
    info['tsu'] = time.time() - t0; info['su_min'] = min(su[0][0] if su else 9.9, sn[0][0] if sn else 9.9, stc[0][0] if stc else 9.9)
    cand += su + sn + stc
    # the nearly active rows of the LP: F has narrow valleys next to them (re-polished at every iteration)
    cand += [(float(t), int(N)) for N in extra]
    # polish
    t0 = time.time()
    seen = set(); Ns = []
    for f, N in sorted(cand):
        if N not in seen and pr.lo <= N <= pr.hi:
            seen.add(N); Ns.append(N)
    info['ncand'] = len(Ns)
    if len(Ns) > 3000:
        Ns = prescreen(pr, Ns[:45000], sup)
        Fp, Np = polish(pr, Ns, sup, scan=0)
    else:
        Fp, Np = polish(pr, Ns, sup)
    out = {}
    q = pr.P - K - 14
    for f, N in zip(Fp, Np):
        key = N >> q
        if key not in out or f < out[key][0]:
            out[key] = (float(f), N)
    info['tpol'] = time.time() - t0; info['ncand'] = len(Ns)
    return sorted(out.values()), info


# ------------------------------------------------------------------------------------------------ driver
def load_warm(pr, files, log, ncuts=12000):
    """returns (all points, points that carried nu-mass, column indices suggested by the stored mu)"""
    Ns = set(); Nnu = set(); cols = set()
    for fn in files:
        c = json.load(open(fn)); K0 = c['K']
        items = []
        for key in ('nu', 'cuts'):
            for it in c.get(key, [])[:(10 ** 9 if key == 'nu' else ncuts)]:
                th = Fraction(int(it[0], 16), 1 << c['P']) if 'P' in c else Fraction(int(it[0]), int(it[1]))
                items.append((th, key == 'nu'))
        for f_, n_, d_, j_ in c.get('violators', []):          # points found by the branch and bound (lb_run.py)
            items.append((Fraction(int(n_), 1 << d_), True))
        n0 = len(Ns)
        for th, isnu in items:
            for sc in ((1, 1 << (pr.K - K0)) if pr.K > K0 else (1,)):
                N = pr.N_of(th / sc)
                if pr.lo <= N <= pr.hi:
                    Ns.add(N)
                    if isnu:
                        Nnu.add(N)
        dK = pr.K - K0
        for a, b, w in c.get('mu', c.get('mu_lp', c.get('mu_cert', []))):
            db = int(round(dK / LOG2_3))
            for a2, b2 in ((a, b), (a + dK, b), (a, b + db), (a, b + db + 1), (a, b + db - 1), (a + dK // 2, b + db // 2)):
                if (b2, a2) in pr.index:
                    cols.add(pr.index[(b2, a2)])
        log(f"  warm start from {os.path.basename(fn)} (K={K0}): {len(Ns) - n0} points, {len(cols)} columns")
    return Ns, Nnu, cols


def run(K, tl=1800.0, B=1 << 15, gap=0.001, stop=0.003, warm=(), mixed=False, tag='', rowcap=14000, maxadd=1500,
        log=print, maxit=10 ** 9):
    t0 = time.time()
    pr = Prob(K)
    nc = len(pr.cols)
    log(f"K={K} P={pr.P} |T|={nc} bmax={pr.bmax} B={B} mixed={mixed}")
    init = initial_Ns(pr)
    wall, wnu, wcols = load_warm(pr, warm, log)
    init = init | wnu
    cuts = sorted(init | wall)
    known = set(cuts)
    A = pr.rows(cuts)
    rng = np.random.default_rng(1)
    cact = np.zeros(nc, dtype=bool)                   # columns in the LP
    if nc <= 1500:
        cact[:] = True
    else:
        if wcols:
            cact[sorted(wcols)] = True
        else:
            cact[rng.choice(nc, size=1500, replace=False)] = True
        cact[[pr.index[(0, a)] for a in range(K + 1)]] = True
        cact[[pr.index[(b, 0)] for b in range(pr.bmax + 1)]] = True
    ract = np.zeros(len(cuts), dtype=bool)            # rows in the LP
    if len(cuts) <= 3500:
        ract[:] = True
    else:
        ract[rng.choice(len(cuts), size=500, replace=False)] = True
        for i, N in enumerate(cuts):
            if N in init:
                ract[i] = True
    hist = []
    fn = os.path.join(HERE, 'certs', f'ub_K{K}{tag}.json')
    good = 0; it = 0
    while True:
        it += 1
        tl0 = time.time()
        rounds = 0
        while True:                                   # LP on (ract, cact); rows and columns are priced in
            rounds += 1
            ri = np.nonzero(ract)[0]; ci = np.nonzero(cact)[0]
            t, mua, nua = solve_lp(A[np.ix_(ri, ci)])
            mu = np.zeros(nc); mu[ci] = mua
            nu = np.zeros(len(cuts)); nu[ri] = nua
            s = nu @ A
            slack = A @ mu - t
            U = float(s.max())
            badc = np.nonzero((s > t + 1e-7) & ~cact)[0]
            badr = np.nonzero((slack < -1e-7) & ~ract)[0]
            log(f'      lp round {rounds}: rows {len(ri)} cols {len(ci)} t={t:.6f} U={U:.6f} badc={len(badc)} badr={len(badr)} [{time.time()-t0:.0f}s]')
            if (len(badc) == 0 and len(badr) == 0) or rounds > 40:
                break
            cact[badc[np.argsort(-s[badc])[:800]]] = True
            ract[badr[np.argsort(slack[badr])[:1500]]] = True
        lp_exact = (len(badc) == 0 and len(badr) == 0)
        cact = (mu > 0) | (s > t - 0.02)
        ract = (nu > 0) | (slack < 0.02)
        tlp = time.time() - tl0
        near = [cuts[q] for q in np.argsort(slack)[:2500] if slack[q] < 0.02]
        if it > maxit:                                # final LP only: no oracle pass after the last cuts
            cand, info = [], dict(raw_min=float('nan'), su_min=float('nan'), inc2=0, inc3=0, t2=0, t3=0, tlow=0, tsu=0, tpol=0)
        else:
            cand, info = oracles(pr, mu, t, B=B, mixed=mixed, seed=it, extra=near)
        minF = cand[0][0] if cand else float('nan')
        ratio = minF / t
        viol = [(f, N) for f, N in cand if f < (1 - gap) * t and N not in known]
        log(f"  it={it} rows={len(cuts)}/{int(ract.sum())} cols={int(cact.sum())} LP={t:.6f} U={U:.6f} supp(mu)={int((mu>0).sum())} supp(nu)={int((nu>0).sum())} "
            f"minF={minF:.5f} ratio={ratio:.4f} viol={len(viol)} beams/LP={info['raw_min']/t:.4f} sunit/LP={info['su_min']/t:.4f} inc2={info['inc2']} inc3={info['inc3']} "
            f"[lp {tlp:.0f}s({rounds}) 2adic {info['t2']:.0f}s 3adic {info['t3']:.0f}s mix {info.get('tmix', 0):.0f}s low {info['tlow']:.0f}s su {info['tsu']:.0f}s pol {info['tpol']:.0f}s; total {time.time()-t0:.0f}s]")
        hist.append(dict(it=it, LP=t, U=U, minF=minF, ratio=ratio, viol=len(viol), time=time.time() - t0))
        nz = np.nonzero(nu > 0)[0]
        order = np.argsort(slack)[:5000]
        out = dict(K=K, P=pr.P, LP=t, U_float=U + 1e-9, ratio=ratio, minF=minF, B=B, mixed=mixed, time=time.time() - t0,
                   lp_exact=bool(lp_exact),
                   nu=[[format(cuts[i], 'x'), float(nu[i])] for i in nz],
                   mu=[[int(pr.cola[i]), int(pr.colb[i]), float(mu[i])] for i in np.nonzero(mu > 0)[0]],
                   cuts=[[format(cuts[i], 'x')] for i in order], hist=hist)
        json.dump(out, open(fn + '.tmp', 'w'))
        os.replace(fn + '.tmp', fn)
        good = good + 1 if ratio >= 1 - stop else 0
        if good >= 2 or not viol:
            log("  converged (oracles find nothing below (1-stop)*LP twice in a row, or no violator)")
            break
        if time.time() - t0 > tl and it > maxit:
            log("  time limit")
            break
        new = viol[:maxadd]
        if len(cuts) + len(new) > rowcap:
            keepr = np.sort(np.argsort(slack)[:int(0.6 * rowcap)])
            for i in set(range(len(cuts))) - set(keepr.tolist()):
                known.discard(cuts[i])
            A = A[keepr]; cuts = [cuts[i] for i in keepr]; ract = ract[keepr]
        newN = [N for f, N in new]
        A = np.vstack([A, pr.rows(newN)]); cuts += newN; known.update(newN)
        ract = np.concatenate([ract, np.ones(len(newN), dtype=bool)])
    log(f"RESULT K={K}: LP={t:.6f} U_float={U:.6f} ratio={ratio:.4f} rows={len(cuts)} time={time.time()-t0:.0f}s -> {os.path.basename(fn)}")
    return out


if __name__ == '__main__':
    K = int(sys.argv[1])
    kw = dict(a.split('=', 1) for a in sys.argv[2:])
    def log(s):
        print(s, flush=True)
    run(K, tl=float(kw.get('tl', 1800)), B=int(kw.get('B', 1 << 15)), gap=float(kw.get('gap', 0.001)), maxit=int(kw.get('maxit', 1)),
        stop=float(kw.get('stop', 0.003)), warm=[f for f in kw.get('warm', '').split(',') if f],
        mixed=bool(int(kw.get('mixed', 0))), tag=kw.get('tag', ''), rowcap=int(kw.get('rowcap', 14000)),
        maxadd=int(kw.get('maxadd', 1500)), log=log)
