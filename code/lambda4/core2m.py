"""Collect variant of the branch and bound of core2.py (kernel node_step / point_value imported UNCHANGED).

dfs2c certifies the same claim as core2.dfs2 on every part of the root interval that it does not flag:
  status 0: G(theta) >= L on the whole root interval (same proof as dfs2);
  status 1: at least one node of depth >= dfull whose left end has value < L was met; such a node is recorded
            (the lowest value seen) and NOT subdivided; the root is NOT certified;
  status 2: budget exhausted or a node of depth dmax unresolved; the root is NOT certified.
So an octave is certified iff every root returns 0; otherwise the list of flagged roots is a complete list of the
roots that contain a point with value < L (plus possibly roots that are merely unresolved).
"""
import numpy as np
from numba import njit, prange
from core import MASK64
import core2
from core2 import node_step, point_value, CT, ST, EPS0, CMID, weights


@njit(cache=True)
def dfs2c(Rhi, Rlo, d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    one = np.uint64(1); z = np.uint64(0)
    top_bit = one << np.uint64(63)
    S = 2 * (dmax - d0 + 4)
    shi = np.zeros(S, dtype=np.uint64); slo = np.zeros(S, dtype=np.uint64); sd = np.zeros(S, dtype=np.int64)
    si = np.zeros(S, dtype=np.int64); sV = np.zeros(S); sG = np.zeros(S); sC = np.zeros(S); ss = np.zeros(S)
    shi[0] = Rhi; slo[0] = Rlo; sd[0] = d0
    top = 1
    nodes = 0; unres = 0; nviol = 0
    bf = 9.0; bhi = z; blo = z; bd = 0
    if kmin <= 64:
        Bhi = one << np.uint64(64 - kmin); Blo = z
    else:
        Bhi = z; Blo = one << np.uint64(128 - kmin)
    while top > 0:
        top -= 1
        Nhi = shi[top]; Nlo = slo[top]; d = sd[top]
        if Nhi & top_bit:
            continue
        if d <= 64:
            whi = one << np.uint64(64 - d); wlo = z
        else:
            whi = z; wlo = one << np.uint64(128 - d)
        elo = Nlo + wlo
        ehi = Nhi + whi + (one if elo < Nlo else z)
        if ehi < Bhi or (ehi == Bhi and elo <= Blo):
            continue
        nodes += 1
        if nodes > budget:
            return 2, nodes, unres + 1, nviol, bf, bhi, blo, bd
        lb, i0, V, G, C = node_step(Nhi, Nlo, d, si[top], sV[top], sG[top], sC[top], ss[top],
                                    Hhi, Hlo, hf, mu, CT, ST, eps0, cmid)
        if lb >= L + 2e-9:
            continue
        if d >= dfull:
            indom = (Nhi > Bhi) or (Nhi == Bhi and Nlo >= Blo)
            if indom:
                fp = point_value(Nhi, Nlo, Hhi, Hlo, mu)
                if fp < L:
                    nviol += 1
                    if fp < bf:
                        bf = fp; bhi = Nhi; blo = Nlo; bd = d
                    continue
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
    st = 1 if nviol > 0 else (2 if unres > 0 else 0)
    return st, nodes, unres, nviol, bf, bhi, blo, bd


@njit(parallel=True, cache=True)
def dfs2c_many(Rhi, Rlo, d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    m = Rhi.shape[0]
    st = np.zeros(m, dtype=np.int64); nn = np.zeros(m, dtype=np.int64); un = np.zeros(m, dtype=np.int64)
    nv = np.zeros(m, dtype=np.int64)
    bf = np.zeros(m); ohi = np.zeros(m, dtype=np.uint64); olo = np.zeros(m, dtype=np.uint64)
    od = np.zeros(m, dtype=np.int64)
    for i in prange(m):
        s, n_, u_, v_, f_, h_, l_, d_ = dfs2c(Rhi[i], Rlo[i], d0, dmax, dfull, kmin, L, budget, Hhi, Hlo, hf, mu,
                                              CT, ST, eps0, cmid)
        st[i] = s; nn[i] = n_; un[i] = u_; nv[i] = v_; bf[i] = f_; ohi[i] = h_; olo[i] = l_; od[i] = d_
    return st, nn, un, nv, bf, ohi, olo, od


def octave_roots(K, j, s):
    s = max(1, min(s, 118 - j))
    d0 = j + 1 + s
    return s, d0, np.arange(1 << s, 2 << s, dtype=np.uint64)


def run_roots(P, mu, j, L, roots, d0, budget=10**12, chunk=None, total=None, progress=None):
    """collect-mode branch and bound on the given roots (integers n: interval [n/2^d0, (n+1)/2^d0]) of octave j.
    returns dict with per-root status; flagged = [(n, status, nodes, nviol, bestF, N, d)]"""
    K = P.K
    idx, Hhi, Hlo, hf, w = weights(P, mu, total, None)
    dmax = max(min(K + 14, 124), d0)
    dfull = min(K + 3, dmax)
    roots = [int(n) for n in roots]            # Python integers (root indices exceed 64 bits for K - R > 64)
    Ns = [int(n) << (128 - d0) for n in roots]
    Rhi = np.array([(N >> 64) & MASK64 for N in Ns], dtype=np.uint64)
    Rlo = np.array([N & MASK64 for N in Ns], dtype=np.uint64)
    if chunk is None:
        chunk = len(roots)
    nodes = 0; flagged = []; ncert = 0
    for a in range(0, len(roots), chunk):
        st, nn, un, nv, bf, ohi, olo, od = dfs2c_many(Rhi[a:a + chunk], Rlo[a:a + chunk], d0, dmax, dfull, K, L,
                                                      budget, Hhi, Hlo, hf, w, CT, ST, EPS0, CMID)
        nodes += int(nn.sum()); ncert += int((st == 0).sum())
        for i in np.nonzero(st != 0)[0]:
            N = (int(ohi[i]) << 64) | int(olo[i]); d = int(od[i])
            flagged.append((int(roots[a + i]), int(st[i]), int(nn[i]), int(nv[i]), float(bf[i]),
                            str(N >> (128 - d)) if d else '0', d))
        if progress:
            progress(a + len(st), len(roots), nodes, len(flagged))
    return dict(j=j, d0=d0, dmax=dmax, dfull=dfull, nodes=nodes, roots=len(roots), certified_roots=ncert,
                flagged=flagged, certified=(ncert == len(roots)))
