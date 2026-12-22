"""Core routines for lambda(M, omega), M = 2^K (Erdos problem #1146).

    lambda(M, omega) = max_mu min_{omega/M <= theta <= 1/2} F_mu(theta),
    F_mu(theta) = sum_h mu(h) |e(h theta) - 1|^2 = sum_h mu(h) 4 sin^2(pi h theta),   h in T_M = {2^a 3^b <= M}.

Exactness conventions
---------------------
* Every theta that the programs touch is a rational p/q held in Python integers; in the branch and bound it is a
  dyadic rational n/2^d (d <= 120) held as the 128-bit fixed-point fraction N = n * 2^(128-d).
* {h theta} is computed EXACTLY: (h*p) mod q in Python integers, or the low 128 bits of h*N in the numba kernel
  (the product of two 128-bit integers modulo 2^128, built from 32-bit limbs; there is no rounding).
* Only the last step, x -> 4 sin^2(pi x), is floating point.  See REPORT.md, Section 2, for the error budget.

The kernel `node_eval` returns, for the closed interval I = [n/2^d, (n+1)/2^d], a number LB with
    LB - 1e-9  <=  min_{theta in I} F_mu(theta)
and the value Fpt = F_mu(n/2^d) (up to 1e-12).
"""
import math
import numpy as np
from numba import njit, prange

PI = math.pi
TWO64 = 18446744073709551616.0
MASK64 = (1 << 64) - 1
MASK128 = (1 << 128) - 1
CLOW = 0.25


def make_T(K):
    """T_M for M = 2^K as a sorted list of (h, a, b)."""
    M = 1 << K
    out = []
    b = 0
    while 3 ** b <= M:
        a = 0
        while (3 ** b) << a <= M:
            out.append(((3 ** b) << a, a, b))
            a += 1
        b += 1
    out.sort()
    return out


def frac_float(h, p, q):
    """float approximation of {h p / q}; (h*p) mod q is exact, the division is correctly rounded."""
    return ((h * p) % q) / q


def f_rows(hs, thetas):
    """matrix A[j, i] = 4 sin^2(pi h_i theta_j), theta_j = (p, q)."""
    A = np.empty((len(thetas), len(hs)))
    for j, (p, q) in enumerate(thetas):
        A[j, :] = [((h * p) % q) / q for h in hs]
    return 4.0 * np.sin(PI * A) ** 2


def split128(x):
    return np.uint64((x >> 64) & MASK64), np.uint64(x & MASK64)


@njit(inline='always')
def mul64(a, b):
    m = np.uint64(0xFFFFFFFF)
    s = np.uint64(32)
    a0 = a & m; a1 = a >> s; b0 = b & m; b1 = b >> s
    p00 = a0 * b0; p01 = a0 * b1; p10 = a1 * b0; p11 = a1 * b1
    mid = (p00 >> s) + (p01 & m) + (p10 & m)
    lo = (p00 & m) | (mid << s)
    hi = p11 + (p01 >> s) + (p10 >> s) + (mid >> s)
    return hi, lo


@njit(inline='always')
def mullow128(ahi, alo, bhi, blo):
    hi, lo = mul64(alo, blo)
    hi = hi + alo * bhi + ahi * blo
    return hi, lo


@njit(cache=True)
def node_eval(Nhi, Nlo, d, Hhi, Hlo, hf, mu):
    """Interval I = [theta0, theta0 + 2^-d], theta0 = N / 2^128.
    returns (LB, Fpt):  LB - 1e-9 <= min_I F_mu,   |Fpt - F_mu(theta0)| <= 1e-12."""
    Fpt = 0.0
    hi_part = 0.0
    low_end = 0.0
    val = 0.0; der = 0.0; curv = 0.0
    for i in range(mu.shape[0]):
        m = mu[i]
        yh, yl = mullow128(Hhi[i], Hlo[i], Nhi, Nlo)
        y = float(yh) / TWO64                    # {h theta0}, absolute error <= 2^-52
        s0 = math.sin(PI * y)
        f0 = 4.0 * s0 * s0
        Fpt += m * f0
        l = math.ldexp(hf[i], -d)                # arc length h * 2^-d (relative error 2^-53)
        if l >= 0.999:
            continue                             # the arc may cover the circle: lower bound 0
        # endpoint bound: on an arc [y, y+l] inside [0, 1] the function sin^2(pi x) is unimodal
        e = 0.0
        if y + l < 1.0 - 1e-9:
            s1 = math.sin(PI * (y + l))
            f1 = 4.0 * s1 * s1
            e = f0 if f0 < f1 else f1
        if l > CLOW:
            hi_part += m * e
        else:
            low_end += m * e
            xm = y + 0.5 * l
            sm = math.sin(PI * xm); cm = math.cos(PI * xm)
            val += m * 4.0 * sm * sm
            der += m * 4.0 * PI * l * sm * cm    # F'(mid) * w/2
            curv += m * PI * PI * l * l          # sup|F''| * w^2/8
    cen = val - abs(der) - curv
    lowb = low_end if low_end > cen else cen
    return hi_part + lowb, Fpt


@njit(cache=True)
def dfs(Rhi, Rlo, d0, dmax, kmin, L, tol, budget, Hhi, Hlo, hf, mu):
    """Branch and bound below the root [R/2^128, R/2^128 + 2^-d0] for the claim  F_mu >= L  on
    [2^-kmin, 1/2].  A node is discarded only if LB >= L + 2e-9 (or, after a violating point with
    value best < L has been found, if LB >= best - tol; the subtree is then not certified anyway).
    returns status (0 certified, 1 violation found, 2 unresolved/budget), best F at a domain point, its N, d,
    nodes, unresolved"""
    one = np.uint64(1)
    z = np.uint64(0)
    top_bit = one << np.uint64(63)
    S = 2 * (dmax + 4)
    shi = np.zeros(S, dtype=np.uint64); slo = np.zeros(S, dtype=np.uint64); sd = np.zeros(S, dtype=np.int64)
    shi[0] = Rhi; slo[0] = Rlo; sd[0] = d0
    top = 1
    best = 1e300; bhi = z; blo = z; bd = 0
    nodes = 0; unres = 0
    # domain boundary 2^-kmin as a 128-bit fraction
    if kmin <= 64:
        Bhi = one << np.uint64(64 - kmin); Blo = z
    else:
        Bhi = z; Blo = one << np.uint64(128 - kmin)
    while top > 0:
        top -= 1
        Nhi = shi[top]; Nlo = slo[top]; d = sd[top]
        if Nhi & top_bit:
            continue                              # theta0 >= 1/2
        # w = 2^-d as 128-bit
        if d <= 64:
            whi = one << np.uint64(64 - d); wlo = z
        else:
            whi = z; wlo = one << np.uint64(128 - d)
        # right end E = N + w  (no overflow since N < 2^127, w <= 2^127)
        elo = Nlo + wlo
        ehi = Nhi + whi + (one if elo < Nlo else z)
        if ehi < Bhi or (ehi == Bhi and elo <= Blo):
            continue                              # node inside [0, 2^-kmin]
        nodes += 1
        if nodes > budget:
            return 2, best, bhi, blo, bd, nodes, unres + 1
        lb, fpt = node_eval(Nhi, Nlo, d, Hhi, Hlo, hf, mu)
        indom = (Nhi > Bhi) or (Nhi == Bhi and Nlo >= Blo)
        if indom and fpt < best:
            best = fpt; bhi = Nhi; blo = Nlo; bd = d
        if best < L:
            thr = best - tol
        else:
            thr = L + 2e-9
        if lb >= thr:
            continue
        if d >= dmax:
            if best >= L:
                unres += 1
            continue
        # children: left (same N), right (N + w/2)
        if d + 1 <= 64:
            hhi = one << np.uint64(64 - d - 1); hlo = z
        else:
            hhi = z; hlo = one << np.uint64(128 - d - 1)
        rlo = Nlo + hlo
        rhi = Nhi + hhi + (one if rlo < Nlo else z)
        shi[top] = rhi; slo[top] = rlo; sd[top] = d + 1; top += 1
        shi[top] = Nhi; slo[top] = Nlo; sd[top] = d + 1; top += 1
    status = 0
    if best < L:
        status = 1
    elif unres > 0:
        status = 2
    return status, best, bhi, blo, bd, nodes, unres


@njit(parallel=True, cache=True)
def dfs_many(Rhi, Rlo, d0, dmax, kmin, L, tol, budget, Hhi, Hlo, hf, mu):
    m = Rhi.shape[0]
    st = np.zeros(m, dtype=np.int64); bf = np.zeros(m); ohi = np.zeros(m, dtype=np.uint64)
    olo = np.zeros(m, dtype=np.uint64); od = np.zeros(m, dtype=np.int64)
    nn = np.zeros(m, dtype=np.int64); un = np.zeros(m, dtype=np.int64)
    for i in prange(m):
        s, b, h_, l_, d_, n_, u_ = dfs(Rhi[i], Rlo[i], d0, dmax, kmin, L, tol, budget, Hhi, Hlo, hf, mu)
        st[i] = s; bf[i] = b; ohi[i] = h_; olo[i] = l_; od[i] = d_; nn[i] = n_; un[i] = u_
    return st, bf, ohi, olo, od, nn, un


@njit(parallel=True, cache=True)
def eval_many(Nhi, Nlo, d, Hhi, Hlo, hf, mu):
    m = Nhi.shape[0]
    lb = np.zeros(m); fp = np.zeros(m)
    for i in prange(m):
        a, b = node_eval(Nhi[i], Nlo[i], d, Hhi, Hlo, hf, mu)
        lb[i] = a; fp[i] = b
    return lb, fp


class Problem:
    def __init__(self, K, lw, filt=None):
        """M = 2^K, omega = 2^lw.  filt(a, b) -> bool restricts the support (any sub-family of T_M gives a
        valid lower bound for lambda; upper bounds must use the full T_M)."""
        self.K = K; self.lw = lw; self.kmin = K - lw
        self.T = make_T(K)
        if filt is not None:
            self.T = [t for t in self.T if filt(t[1], t[2])]
        self.hs = [t[0] for t in self.T]
        self.nT = len(self.hs)

    def kernel_arrays(self, mu, total=None):
        """mu: dense float array over T (>= 0).  Returns arrays restricted to the support, mu normalised
        so that the float sum is <= 1 (see REPORT, Section 2).
        total: if given, the weights are divided by total*(1+1e-15) instead of their own sum (used for
        TRUNCATED measures: mu is a part of a measure of total mass `total`; total >= fsum(mu) is required)."""
        idx = np.nonzero(mu > 0)[0]
        w = np.array(mu[idx], dtype=np.float64)
        if total is None:
            total = math.fsum(w)
        assert total >= math.fsum(w) * (1 - 1e-15)
        w = w / (total * (1 + 1e-15))
        Hhi = np.array([(self.hs[i] >> 64) & MASK64 for i in idx], dtype=np.uint64)
        Hlo = np.array([self.hs[i] & MASK64 for i in idx], dtype=np.uint64)
        hf = np.array([float(self.hs[i]) for i in idx])
        return idx, Hhi, Hlo, hf, w

    def bnb(self, mu, L, d0=None, extra=14, tol=None, budget=10**10, max_viol=10**9, chunk=1024, seed=0,
            verbose=False, max_nodes=None):
        """Try to certify F_mu >= L on [2^-kmin, 1/2].
        returns dict(certified, violators [(F, n, d)], nodes, unresolved, roots_done, roots)"""
        K = self.K
        if d0 is None:
            d0 = max(2, min(K - 2, 13))
        dmax = min(K + extra, 120)
        if tol is None:
            tol = 1e-4
        idx, Hhi, Hlo, hf, w = self.kernel_arrays(mu)
        if max_nodes is not None:
            # a node budget is only tested between chunks: use small chunks and a budget per subtree
            chunk = min(chunk, 128)
            budget = min(budget, int(max_nodes / 16) + 1)
        roots = np.arange(0, 1 << (d0 - 1), dtype=np.uint64)
        rng = np.random.default_rng(seed)
        rng.shuffle(roots)
        Rhi = roots << np.uint64(64 - d0)
        Rlo = np.zeros(len(roots), dtype=np.uint64)
        viol = []; nodes = 0; unres = 0; done = 0; bad = 0
        for s in range(0, len(roots), chunk):
            st, bf, ohi, olo, od, nn, un = dfs_many(Rhi[s:s + chunk], Rlo[s:s + chunk], d0, dmax, self.kmin,
                                                    L, tol, budget, Hhi, Hlo, hf, w)
            nodes += int(nn.sum()); unres += int(un.sum()); done += len(st)
            bad += int((st == 2).sum())
            for i in np.nonzero(st == 1)[0]:
                N = (int(ohi[i]) << 64) | int(olo[i])
                d = int(od[i])
                viol.append((float(bf[i]), N >> (128 - d), d))
            if verbose:
                print(f"    bnb: roots {done}/{len(roots)} nodes {nodes} viol {len(viol)} unres {unres}", flush=True)
            if len(viol) >= max_viol:
                break
            if max_nodes is not None and (nodes > max_nodes or bad):
                break
        cert = (done == len(roots)) and not viol and bad == 0 and unres == 0
        return dict(certified=cert, violators=viol, nodes=nodes, unresolved=unres, bad=bad,
                    roots_done=done, roots=len(roots), d0=d0, dmax=dmax)

    def beam(self, mu, B=4096, extra=12, keep=400, thr=None, octave=None, spread=10, total=None):
        """Heuristic search for small values of F_mu on [2^-kmin, 1/2] (no certificate).
        Level by level, the B intervals with the smallest lower bound are kept.  Every visited point of depth
        >= kmin - 2 with value < thr is recorded; the best point of each cell of width 2^-(K+1) is returned.
        octave = j restricts the search to [2^-(j+1), 2^-j].
        returns list of (F, n, d), sorted by F."""
        K = self.K
        dmax = min(K + extra, 120)
        if thr is None:
            thr = 1e300
        idx, Hhi, Hlo, hf, w = self.kernel_arrays(mu, total)
        if octave is None:
            d0 = max(2, min(K - 2, 12))
            cur = [n << (128 - d0) for n in range(0, 1 << (d0 - 1))]
        else:
            s_ = max(1, min(spread, dmax - octave - 2))
            d0 = octave + 1 + s_
            cur = [n << (128 - d0) for n in range(1 << s_, 2 << s_)]
        Nhi = np.array([(N >> 64) & MASK64 for N in cur], dtype=np.uint64)
        Nlo = np.array([N & MASK64 for N in cur], dtype=np.uint64)
        Bhi, Blo = split128(1 << (128 - self.kmin))
        pool = {}
        gs = 128 - (K + 1)
        pbest = None
        one = np.uint64(1); z = np.uint64(0)
        for d in range(d0, dmax + 1):
            if d > d0:
                hh, hl = split128(1 << (128 - d))
                rlo = Nlo + hl
                rhi = Nhi + hh + (rlo < Nlo).astype(np.uint64)
                Nhi = np.concatenate([Nhi, rhi]); Nlo = np.concatenate([Nlo, rlo])
                # keep nodes with theta0 < 1/2 and theta0 + 2^-d > 2^-kmin
                wh, wl = split128(1 << (128 - d))
                elo = Nlo + wl
                ehi = Nhi + wh + (elo < Nlo).astype(np.uint64)
                ok = (Nhi < (one << np.uint64(63))) & ((ehi > Bhi) | ((ehi == Bhi) & (elo > Blo)))
                Nhi = Nhi[ok]; Nlo = Nlo[ok]
            lb, fp = eval_many(Nhi, Nlo, d, Hhi, Hlo, hf, w)
            indom = (Nhi > Bhi) | ((Nhi == Bhi) & (Nlo >= Blo))
            fpd = np.where(indom, fp, 1e300)
            if d >= self.kmin - 2:
                for i in np.nonzero(fpd < thr)[0]:
                    N = (int(Nhi[i]) << 64) | int(Nlo[i])
                    f = float(fp[i]); g = N >> gs
                    if g not in pool or pool[g][0] > f:
                        pool[g] = (f, N, d)
            i = int(np.argmin(fpd))
            if fpd[i] < 1e299 and (pbest is None or fpd[i] < pbest[0]):
                N = (int(Nhi[i]) << 64) | int(Nlo[i])
                pbest = (float(fpd[i]), N >> (128 - d), d)
            if len(lb) > B:
                sel = np.argpartition(lb, B)[:B]
                Nhi = Nhi[sel]; Nlo = Nlo[sel]
        out = [(f, N >> (128 - d), d) for (f, N, d) in pool.values()]
        out.sort()
        out = out[:keep]
        if pbest is not None and (not out or out[0][0] > pbest[0]):
            out.insert(0, pbest)
        return out

    def beam_all(self, mu, B=4096, Boct=1024, thr=None, keep=600, octaves=True):
        """global beam plus (optionally) one beam per octave [2^-(j+1), 2^-j], j = 1 .. kmin-1."""
        pts = self.beam(mu, B=B, thr=thr, keep=keep)
        if octaves:
            for j in range(1, self.kmin):
                pts += self.beam(mu, B=Boct, thr=thr, keep=keep, octave=j)
        seen = set(); out = []
        for f, n, d in sorted(pts):
            key = (n << (130 - d))
            if key not in seen:
                seen.add(key); out.append((f, n, d))
        return out
