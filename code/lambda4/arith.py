"""Heuristic oracle (no certificate): values of F_mu at the fractions k/2^i (i <= imax) and k/3^j (j <= jmax)
in [2^-K, 1/2].  The branch and bound showed that the deep dips which the beam search misses sit next to such
points.  Points with F < thr are returned (as exact fractions); lam2.polish then moves them to the local minimum."""
import math
from fractions import Fraction
import numpy as np
from numba import njit, prange
from core import mullow128, TWO64, MASK64
import core2

@njit(parallel=True, cache=True)
def values_dyadic(i, Hhi, Hlo, mu, CT, ST):
    """F at k/2^i for odd k < 2^(i-1)"""
    n = 1 << (i - 2)
    out = np.zeros(n)
    sh = np.uint64(64 - i)
    for t in prange(n):
        k = np.uint64(2 * t + 1)
        Nhi = k << sh; Nlo = np.uint64(0)
        F = 0.0
        for q in range(mu.shape[0]):
            yh, yl = mullow128(Hhi[q], Hlo[q], Nhi, Nlo)
            c, s = core2.cs2pi(float(yh) / TWO64, CT, ST)
            F += mu[q] * (2.0 - 2.0 * c)
        out[t] = F
    return out

@njit(parallel=True, cache=True)
def values_at(Nhi, Nlo, Hhi, Hlo, mu, CT, ST):
    n = Nhi.shape[0]
    out = np.zeros(n)
    for t in prange(n):
        F = 0.0
        for q in range(mu.shape[0]):
            yh, yl = mullow128(Hhi[q], Hlo[q], Nhi[t], Nlo[t])
            c, s = core2.cs2pi(float(yh) / TWO64, CT, ST)
            F += mu[q] * (2.0 - 2.0 * c)
        out[t] = F
    return out

def arith_oracle(P, mu, thr, imax=24, jmax=14, keep=300):
    K = P.K
    idx, Hhi, Hlo, hf, w = core2.weights(P, mu)
    out = []
    for i in range(2, min(imax, K) + 1):
        v = values_dyadic(i, Hhi, Hlo, w, core2.CT, core2.ST)
        sel = np.nonzero(v < thr)[0]
        if len(sel) > keep:
            sel = sel[np.argsort(v[sel])[:keep]]
        out += [(float(v[t]), Fraction(2 * int(t) + 1, 1 << i)) for t in sel]
    for j in range(1, jmax + 1):
        q = 3 ** j
        if q > (1 << K):
            break
        ks = np.array([k for k in range(1, q // 2 + 1) if k % 3], dtype=object) if q < 200000 else None
        if ks is None:
            kk = np.arange(1, q // 2 + 1, dtype=np.int64); kk = kk[kk % 3 != 0]
            Ns = [(int(k) << 120) // q << 8 for k in kk]
        else:
            kk = ks; Ns = [(int(k) << 120) // q << 8 for k in kk]
        Nhi = np.array([(N >> 64) & MASK64 for N in Ns], dtype=np.uint64)
        Nlo = np.array([N & MASK64 for N in Ns], dtype=np.uint64)
        v = values_at(Nhi, Nlo, Hhi, Hlo, w, core2.CT, core2.ST)
        sel = np.nonzero(v < thr)[0]
        if len(sel) > keep:
            sel = sel[np.argsort(v[sel])[:keep]]
        out += [(float(v[t]), Fraction(int(kk[t]), q)) for t in sel]
    out.sort(key=lambda x: x[0])
    return out[:3 * keep]

if __name__ == '__main__':
    import sys, json, time
    from core import Problem
    from verify import load_mu
    fn = sys.argv[1]; imax = int(sys.argv[2]); jmax = int(sys.argv[3])
    c = json.load(open(fn)); K = c['K']; P = Problem(K, 0); mu = load_mu(P, c['mu_lp']); t = c['LP']
    t0 = time.time()
    pts = arith_oracle(P, mu, 0.97 * t, imax, jmax)
    print(f"K={K} LP={t:.5f}: {len(pts)} points below 0.97 LP in {time.time()-t0:.0f}s; lowest:")
    for f, th in pts[:12]:
        print(f"   F={f:.5f} = {f/t:.4f} LP at {th}")


# ----------------------------------------------------------------------------------------------------------
# p-adic beam search (heuristic).  For theta = k/2^i only the columns a < i contribute and
#     F(k/2^i) = sum_{l=1..i} C_l(k mod 2^l),   C_l(r) = sum_b mu(i-l, b) f(3^b r / 2^l):
# a sum over the levels of the binary tree of the residues of k.  The beam keeps, level by level (low bits of k
# first), the B residues with the smallest partial sums.  In the same way F(k/3^j) = sum_l R_l(k mod 3^l),
# R_l(r) = sum_a mu(a, j-l) f(2^a r / 3^l).
@njit(parallel=True, cache=True)
def _level2(rhi, rlo, part, l, wcol, p3hi, p3lo):
    """children r, r + 2^(l-1) of the residues r mod 2^(l-1) (128-bit, l <= 128); cost of the column added.
    x = ((3^b r) mod 2^l) / 2^l is taken from the top 64 bits of the exact low 128 bits of the product."""
    n = rhi.shape[0]
    r2h = np.empty(2 * n, dtype=np.uint64); r2l = np.empty(2 * n, dtype=np.uint64); p2 = np.empty(2 * n)
    z = np.uint64(0); one = np.uint64(1)
    if l - 1 >= 64:
        hh = one << np.uint64(l - 1 - 64); hl = z
    else:
        hh = z; hl = one << np.uint64(l - 1)
    sft = 128 - l
    nb = wcol.shape[0]
    for t in prange(n):
        for u in range(2):
            if u == 1:
                ah = rhi[t] | hh; al = rlo[t] | hl
            else:
                ah = rhi[t]; al = rlo[t]
            c = 0.0
            for b in range(nb):
                if wcol[b] > 0.0:
                    yh, yl = mullow128(p3hi[b], p3lo[b], ah, al)
                    if sft == 0:
                        top = yh
                    elif sft >= 64:
                        top = yl << np.uint64(sft - 64)
                    else:
                        top = (yh << np.uint64(sft)) | (yl >> np.uint64(64 - sft))
                    x = float(top) / TWO64
                    sn = math.sin(math.pi * x)
                    c += wcol[b] * 4.0 * sn * sn
            r2h[2 * t + u] = ah; r2l[2 * t + u] = al; p2[2 * t + u] = part[t] + c
    return r2h, r2l, p2

@njit(parallel=True, cache=True)
def _level3(r, part, m_prev, m, wrow, p2m):
    """children r + u*3^(l-1), u = 0,1,2;  m = 3^l (< 2^32), p2m[a] = 2^a mod m"""
    n = r.shape[0]
    r3 = np.empty(3 * n, dtype=np.uint64); p3_ = np.empty(3 * n)
    na = wrow.shape[0]
    inv = 1.0 / float(m)
    for t in prange(n):
        for u in range(3):
            rr = r[t] + np.uint64(u) * m_prev
            c = 0.0
            for a in range(na):
                if wrow[a] > 0.0:
                    x = float((p2m[a] * rr) % m) * inv
                    s = math.sin(math.pi * x)
                    c += wrow[a] * 4.0 * s * s
            r3[3 * t + u] = rr; p3_[3 * t + u] = part[t] + c
    return r3, p3_

def padic_oracle(P, mu, thr, B=1 << 16, imin=20, imax=120, jmin=12, jmax=20, keep=6):
    """returns [(F, Fraction)] with F < thr, at most `keep` per denominator"""
    K = P.K
    tot = math.fsum(mu)
    amax = K; bmax = max(t[2] for t in P.T)
    W = np.zeros((amax + 1, bmax + 1))
    for (h, a, b), w in zip(P.T, mu):
        W[a, b] = w / tot
    p3hi = np.array([(3 ** b >> 64) & MASK64 for b in range(bmax + 1)], dtype=np.uint64)
    p3lo = np.array([3 ** b & MASK64 for b in range(bmax + 1)], dtype=np.uint64)
    out = []
    for i in range(imin, min(imax, K, 120) + 1):
        rh = np.array([0], dtype=np.uint64); rl = np.array([1], dtype=np.uint64); part = np.zeros(1)
        part[0] = 4.0 * W[i - 1].sum()
        for l in range(2, i + 1):
            rh, rl, part = _level2(rh, rl, part, l, W[i - l], p3hi, p3lo)
            if len(part) > B:
                sel = np.argpartition(part, B)[:B]
                rh = rh[sel]; rl = rl[sel]; part = part[sel]
        sel = np.nonzero(part < thr)[0]
        sel = sel[np.argsort(part[sel])[:keep]]
        for t in sel:
            k = (int(rh[t]) << 64) | int(rl[t]); k = min(k, (1 << i) - k)
            out.append((float(part[t]), Fraction(k, 1 << i)))
    for j in range(jmin, jmax + 1):
        if 3 ** j > (1 << K):
            break
        r = np.array([1, 2], dtype=np.uint64)
        part = np.array([sum(W[a, j - 1] * 4 * math.sin(math.pi * ((pow(2, a, 3) * int(rr)) % 3) / 3) ** 2 for a in range(amax + 1)) for rr in (1, 2)])
        for l in range(2, j + 1):
            m = 3 ** l
            p2m = np.array([pow(2, a, m) for a in range(amax + 1)], dtype=np.uint64)
            r, part = _level3(r, part, np.uint64(3 ** (l - 1)), np.uint64(m), W[:, j - l].copy(), p2m)
            if len(r) > B:
                sel = np.argpartition(part, B)[:B]
                r = r[sel]; part = part[sel]
        sel = np.nonzero(part < thr)[0]
        sel = sel[np.argsort(part[sel])[:keep]]
        for t in sel:
            k = int(r[t]); k = min(k, 3 ** j - k)
            out.append((float(part[t]), Fraction(k, 3 ** j)))
    out.sort(key=lambda x: x[0])
    return out
