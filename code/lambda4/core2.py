"""Fast branch and bound for lambda(2^K, 1) (Erdos problem #1146), second kernel.

Claim certified by `dfs2`:   G(theta) := sum_i w_i * 4 sin^2(pi h_i theta)  >=  L   for every real theta in the
root interval [R/2^128, R/2^128 + 2^-d0] (intersected with [2^-kmin, 1/2]).

Differences with core.py (the mathematics of each bound is in REPORT.md, Section 2):
  * the terms are sorted by h; the terms whose arc h*|I| is >= 0.999 get the bound 0 and the loop stops there;
  * terms with arc  l = h*|I| in (CMID, 0.999):  exact endpoint bound (f is unimodal on an arc inside [0,1]);
  * terms with arc  l in (EPS0, CMID]:  Taylor expansion at the midpoint of I (value, slope, curvature bound);
  * terms with arc  l <= EPS0:  they were put, at the ancestor A where l first became <= EPS0, into a GLOBAL
    quadratic minorant  Q(theta) = V + G (theta - m) - C (theta - m)^2 / 2  (valid for all real theta because
    |f_h''| <= 8 pi^2 h^2 everywhere); Q is passed to the children and re-centred exactly (a polynomial identity);
  * sin/cos come from a table of 4097 values of cos, sin(2 pi k/4096) and a Taylor polynomial of degree 5;
  * no point value is computed at ordinary nodes.  At depth >= dfull (all arcs <= 1/8) the value at the left
    end of an open node is computed; a value < L stops the run with status 1 (the claim is false or too tight).
{h theta0} is exact (128-bit integer product), as in core.py.
"""
import math
import numpy as np
from numba import njit, prange
from core import mullow128, make_T, MASK64, split128, TWO64, Problem

PI = math.pi
NTAB = 4096
NEXT = 1024           # the table covers 0 <= x <= 1.25 (arguments y + l/2 with y < 1, l <= 1/8 occur)
CT = np.array([math.cos(2 * math.pi * (k % NTAB) / NTAB) for k in range(NTAB + NEXT + 1)])
ST = np.array([math.sin(2 * math.pi * (k % NTAB) / NTAB) for k in range(NTAB + NEXT + 1)])
for _k, _c, _s in ((0, 1.0, 0.0), (1024, 0.0, 1.0), (2048, -1.0, 0.0), (3072, 0.0, -1.0), (4096, 1.0, 0.0), (5120, 0.0, 1.0)):
    CT[_k] = _c; ST[_k] = _s
RSC = 2 * math.pi / NTAB
EPS0 = 1.0 / 256.0
CMID = 1.0 / 8.0


@njit(inline='always')
def cs2pi(x, CT, ST):
    """(cos(2 pi x), sin(2 pi x)) for 0 <= x <= 1.25; absolute error <= 1e-15 (see REPORT, Section 2)."""
    t = x * 4096.0
    k = int(t + 0.5)
    r = (t - k) * RSC
    r2 = r * r
    c = 1.0 - r2 * (0.5 - r2 * (1.0 / 24.0))
    s = r * (1.0 - r2 * (1.0 / 6.0 - r2 * (1.0 / 120.0)))
    return CT[k] * c - ST[k] * s, ST[k] * c + CT[k] * s


@njit(inline='always')
def node_step(Nhi, Nlo, d, i0, V, G, C, sgn, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    """One node I = [N/2^128, N/2^128 + 2^-d].  (i0, V, G, C): quadratic minorant of the terms [0, i0), centred
    at the midpoint of the parent; sgn = -1/+1 for a left/right child (0 for a root: then i0 = 0).
    returns (LB, i0', V', G', C') with the minorant re-centred at the midpoint of I and extended."""
    n = mu.shape[0]
    W = math.ldexp(1.0, -d)
    if sgn != 0.0:
        dl = sgn * 0.5 * W
        V = V + G * dl - 0.5 * C * dl * dl
        G = G - C * dl
    # new tiny terms
    while i0 < n:
        l = hf[i0] * W
        if l > eps0:
            break
        yh, yl = mullow128(Hhi[i0], Hlo[i0], Nhi, Nlo)
        xm = float(yh) / TWO64 + 0.5 * l
        c, s = cs2pi(xm, CT, ST)
        m = mu[i0]
        V += m * (2.0 - 2.0 * c)
        G += m * 4.0 * PI * hf[i0] * s
        C += m * 8.0 * PI * PI * hf[i0] * hf[i0]
        i0 += 1
    Vt = V; Gt = G; Ct = C
    hi_part = 0.0
    i = i0
    while i < n:
        l = hf[i] * W
        if l >= 0.999:
            break
        yh, yl = mullow128(Hhi[i], Hlo[i], Nhi, Nlo)
        y = float(yh) / TWO64
        m = mu[i]
        if l <= cmid:
            c, s = cs2pi(y + 0.5 * l, CT, ST)
            Vt += m * (2.0 - 2.0 * c)
            Gt += m * 4.0 * PI * hf[i] * s
            Ct += m * 8.0 * PI * PI * hf[i] * hf[i]
        elif y + l < 1.0 - 1e-9:
            c0, s0 = cs2pi(y, CT, ST)
            c1, s1 = cs2pi(y + l, CT, ST)
            cmx = c0 if c0 > c1 else c1
            hi_part += m * (2.0 - 2.0 * cmx)
        i += 1
    lb = Vt - abs(Gt) * 0.5 * W - Ct * W * W * 0.125 + hi_part
    return lb, i0, V, G, C


@njit(cache=True)
def point_value(Nhi, Nlo, Hhi, Hlo, mu):
    """sum_i mu_i 4 sin^2(pi {h_i theta0}), libm sin."""
    F = 0.0
    for i in range(mu.shape[0]):
        yh, yl = mullow128(Hhi[i], Hlo[i], Nhi, Nlo)
        s = math.sin(PI * (float(yh) / TWO64))
        F += mu[i] * 4.0 * s * s
    return F


@njit(cache=True)
def dfs2(Rhi, Rlo, d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    """returns status (0 certified, 1 violating point found, 2 unresolved or budget), nodes, unresolved,
    value and (Nhi, Nlo, d) of the violating point"""
    one = np.uint64(1); z = np.uint64(0)
    top_bit = one << np.uint64(63)
    S = 2 * (dmax - d0 + 4)
    shi = np.zeros(S, dtype=np.uint64); slo = np.zeros(S, dtype=np.uint64); sd = np.zeros(S, dtype=np.int64)
    si = np.zeros(S, dtype=np.int64); sV = np.zeros(S); sG = np.zeros(S); sC = np.zeros(S); ss = np.zeros(S)
    shi[0] = Rhi; slo[0] = Rlo; sd[0] = d0
    top = 1
    nodes = 0; unres = 0
    if kmin <= 64:
        Bhi = one << np.uint64(64 - kmin); Blo = z
    else:
        Bhi = z; Blo = one << np.uint64(128 - kmin)
    while top > 0:
        top -= 1
        Nhi = shi[top]; Nlo = slo[top]; d = sd[top]
        if Nhi & top_bit:
            continue                              # theta0 >= 1/2
        if d <= 64:
            whi = one << np.uint64(64 - d); wlo = z
        else:
            whi = z; wlo = one << np.uint64(128 - d)
        elo = Nlo + wlo
        ehi = Nhi + whi + (one if elo < Nlo else z)
        if ehi < Bhi or (ehi == Bhi and elo <= Blo):
            continue                              # node inside [0, 2^-kmin]
        nodes += 1
        if nodes > budget:
            return 2, nodes, unres + 1, 0.0, z, z, 0
        lb, i0, V, G, C = node_step(Nhi, Nlo, d, si[top], sV[top], sG[top], sC[top], ss[top],
                                    Hhi, Hlo, hf, mu, CT, ST, eps0, cmid)
        if lb >= L + 2e-9:
            continue
        if d >= dfull:
            indom = (Nhi > Bhi) or (Nhi == Bhi and Nlo >= Blo)
            if indom:
                fp = point_value(Nhi, Nlo, Hhi, Hlo, mu)
                if fp < L:
                    return 1, nodes, unres, fp, Nhi, Nlo, d
        if d >= dmax:
            unres += 1
            continue
        if d + 1 <= 64:
            hhi = one << np.uint64(64 - d - 1); hlo = z
        else:
            hhi = z; hlo = one << np.uint64(128 - d - 1)
        rlo = Nlo + hlo
        rhi = Nhi + hhi + (one if rlo < Nlo else z)
        shi[top] = rhi; slo[top] = rlo; sd[top] = d + 1; si[top] = i0; sV[top] = V; sG[top] = G; sC[top] = C
        ss[top] = 1.0; top += 1
        shi[top] = Nhi; slo[top] = Nlo; sd[top] = d + 1; si[top] = i0; sV[top] = V; sG[top] = G; sC[top] = C
        ss[top] = -1.0; top += 1
    return (2 if unres > 0 else 0), nodes, unres, 0.0, z, z, 0


@njit(parallel=True, cache=True)
def dfs2_many(Rhi, Rlo, d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    m = Rhi.shape[0]
    st = np.zeros(m, dtype=np.int64); nn = np.zeros(m, dtype=np.int64); un = np.zeros(m, dtype=np.int64)
    bf = np.zeros(m); ohi = np.zeros(m, dtype=np.uint64); olo = np.zeros(m, dtype=np.uint64)
    od = np.zeros(m, dtype=np.int64)
    for i in prange(m):
        s, n_, u_, f_, h_, l_, d_ = dfs2(Rhi[i], Rlo[i], d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu,
                                         CT, ST, eps0, cmid)
        st[i] = s; nn[i] = n_; un[i] = u_; bf[i] = f_; ohi[i] = h_; olo[i] = l_; od[i] = d_
    return st, nn, un, bf, ohi, olo, od


@njit(cache=True)
def _step(Nhi, Nlo, d, i0, V, G, C, sgn, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    return node_step(Nhi, Nlo, d, i0, V, G, C, sgn, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid)


def path_lb(N, d, d0, Hhi, Hlo, hf, mu, eps0=EPS0, cmid=CMID):
    """the bound that dfs2 computes at the node (N, d) (N = n * 2^(128-d), a Python integer) when it is reached
    from its ancestor of depth d0 (used by the tests)."""
    i0 = 0; V = 0.0; G = 0.0; C = 0.0; lb = 0.0
    for dd in range(d0, d + 1):
        A = (N >> (128 - dd)) << (128 - dd)
        sgn = 0.0 if dd == d0 else (1.0 if (N >> (128 - dd)) & 1 else -1.0)
        lb, i0, V, G, C = _step(np.uint64(A >> 64), np.uint64(A & MASK64), dd, i0, V, G, C, sgn,
                                Hhi, Hlo, hf, mu, CT, ST, eps0, cmid)
    return lb


def weights(P, mu, total=None, hcap_exp=None):
    """kernel arrays of the measure mu (dense over P.T), restricted to h <= 2^hcap_exp, divided by
    total*(1+1e-15) (total = fsum of the FULL mu by default).  The terms are in increasing order of h."""
    if total is None:
        total = math.fsum(mu)
    m = np.array(mu, dtype=np.float64)
    if hcap_exp is not None:
        cap = 1 << hcap_exp
        for i, h in enumerate(P.hs):
            if h > cap:
                m[i] = 0.0
    idx, Hhi, Hlo, hf, w = P.kernel_arrays(m, total)
    assert all(P.hs[idx[i]] < P.hs[idx[i + 1]] for i in range(len(idx) - 1))
    return idx, Hhi, Hlo, hf, w


def certify_octave(P, mu, j, L, D=None, s=11, budget=10**12, chunk=None, eps0=EPS0, cmid=CMID, seed=0,
                   max_nodes=None, total=None, collect=False):
    """Try to certify   sum_{h <= 2^e} mu(h) f_h(theta) >= L * (total mass)   on the octave
    O_j = [2^-(j+1), 2^-j], where e = min(j + 1 + D, K) (D=None: no truncation).  Requires 1 <= j <= K-1."""
    K = P.K
    assert 1 <= j <= K - 1
    assert 0 < eps0 <= cmid <= 0.25      # the table of cs2pi covers arguments up to 1 + cmid/2 only
    e = K if D is None else min(j + 1 + D, K)
    idx, Hhi, Hlo, hf, w = weights(P, mu, total, e if e < K else None)
    s = max(1, min(s, 118 - j))
    d0 = j + 1 + s
    dmax = min(e + 14, 124)
    dmax = max(dmax, d0)
    dfull = min(e + 3, dmax)
    roots = np.arange(1 << s, 2 << s, dtype=np.uint64)
    rng = np.random.default_rng(seed + j)
    rng.shuffle(roots)
    Ns = [int(n) << (128 - d0) for n in roots]
    Rhi = np.array([(N >> 64) & MASK64 for N in Ns], dtype=np.uint64)
    Rlo = np.array([N & MASK64 for N in Ns], dtype=np.uint64)
    if chunk is None:
        chunk = len(roots)
    nodes = 0; unres = 0; viol = None; bad = 0; done = 0; viols = []
    for a in range(0, len(roots), chunk):
        st, nn, un, bf, ohi, olo, od = dfs2_many(Rhi[a:a + chunk], Rlo[a:a + chunk], d0, dmax, dfull, K, L,
                                                 budget, Hhi, Hlo, hf, w, CT, ST, eps0, cmid)
        nodes += int(nn.sum()); unres += int(un.sum()); done += len(st)
        bad += int((st == 2).sum())
        v = np.nonzero(st == 1)[0]
        if len(v):
            i = v[int(np.argmin(bf[v]))]
            N = (int(ohi[i]) << 64) | int(olo[i]); d = int(od[i])
            viol = (float(bf[i]), N >> (128 - d), d)
            if collect:
                for i in v:
                    N = (int(ohi[i]) << 64) | int(olo[i]); d = int(od[i])
                    viols.append((float(bf[i]), N >> (128 - d), d))
            break
        if bad or (max_nodes is not None and nodes > max_nodes):
            break
    ok = (done == len(roots)) and viol is None and bad == 0 and unres == 0
    return dict(j=j, e=e, certified=ok, nodes=nodes, unresolved=unres, bad=bad, violator=viol, d0=d0, dmax=dmax,
                nterms=len(w), roots=len(roots), roots_done=done, violators=viols)
