"""Multi-limb fixed-point kernel for F_mu(theta) = sum_h mu(h) 4 sin^2(pi h theta), h = 2^a 3^b <= 2^K, any K.

theta is represented by an integer N, theta = N / 2^P, P = 32 * nl >= K + 64.  Limbs are 32-bit values held in
uint64 arrays (little endian).  (3^b N) mod 2^P is exact; {h theta} is read from 64 bits of it at offset a.
Everything here is used only to FIND measures (LP rows, oracles); the certified numbers are recomputed by
verify_ub.py / ub_check3.py with exact integer residues.
"""
import math
import numpy as np
from numba import njit, prange

M32 = np.uint64(0xFFFFFFFF)
TWO64 = 18446744073709551616.0
U0 = np.uint64(0); U1 = np.uint64(1); U3 = np.uint64(3); U32 = np.uint64(32)


def to_limbs(N, nl):
    return np.array([(N >> (32 * i)) & 0xFFFFFFFF for i in range(nl)], dtype=np.uint64)


def from_limbs(a):
    v = 0
    for i in range(len(a) - 1, -1, -1):
        v = (v << 32) | int(a[i])
    return v


def limbs_matrix(Ns, nl):
    out = np.zeros((len(Ns), nl), dtype=np.uint64)
    for t, N in enumerate(Ns):
        for i in range(nl):
            out[t, i] = (N >> (32 * i)) & 0xFFFFFFFF
    return out


@njit(inline='always')
def bits64(T, s, nl):
    """bits [s, s+64) of the limb array T (bits beyond the array are 0), as a float in [0, 1]"""
    q = s >> 5
    r = np.uint64(s & 31)
    v = T[q] >> r
    if q + 1 < nl:
        v |= T[q + 1] << (U32 - r)
        if r > U0 and q + 2 < nl:
            v |= T[q + 2] << (np.uint64(64) - r)
    return float(v) / TWO64


@njit(inline='always')
def f4(x):
    s = math.sin(math.pi * x)
    return 4.0 * s * s


@njit(parallel=True, cache=True)
def rows(NL, P, colb_start, cola, bmax):
    """A[t, c] = f(h_c theta_t); columns sorted by b then a: columns colb_start[b] .. colb_start[b+1]-1 have
    exponent b and a = cola[c]"""
    n = NL.shape[0]; nl = NL.shape[1]
    nc = cola.shape[0]
    A = np.empty((n, nc))
    for t in prange(n):
        T = NL[t].copy()
        for b in range(bmax + 1):
            for c in range(colb_start[b], colb_start[b + 1]):
                A[t, c] = f4(bits64(T, P - cola[c] - 64, nl))
            carry = U0
            for i in range(nl):
                v = T[i] * U3 + carry
                T[i] = v & M32; carry = v >> U32
    return A


@njit(parallel=True, cache=True)
def fbatch(NL, P, sb, sa, sw, bmax):
    """F_mu at the points NL; support sorted by b: (sb, sa, sw)"""
    n = NL.shape[0]; nl = NL.shape[1]; ns = sb.shape[0]
    out = np.empty(n)
    for t in prange(n):
        T = NL[t].copy()
        F = 0.0; q = 0
        for b in range(bmax + 1):
            while q < ns and sb[q] == b:
                F += sw[q] * f4(bits64(T, P - sa[q] - 64, nl))
                q += 1
            if q >= ns:
                break
            carry = U0
            for i in range(nl):
                v = T[i] * U3 + carry
                T[i] = v & M32; carry = v >> U32
        out[t] = F
    return out


@njit(inline='always')
def mullow(a, b, n, out):
    for i in range(n):
        out[i] = U0
    for i in range(n):
        ai = a[i]
        if ai == U0:
            continue
        carry = U0
        for j in range(n - i):
            t = ai * b[j] + out[i + j] + carry
            out[i + j] = t & M32; carry = t >> U32


@njit(parallel=True, cache=True)
def level2(R, part, l, wb, wv, ph, P3):
    """2-adic tree: residues r mod 2^(l-1) -> r, r + 2^(l-1); cost of the column: sum_q wv[q] f(3^wb[q] r / 2^l)"""
    n = R.shape[0]; nlim = R.shape[1]
    nn = (l + 31) >> 5
    R2 = np.empty((2 * n, nlim), dtype=np.uint64); p2 = np.empty(2 * n)
    bl = (l - 1) >> 5; bm = U1 << np.uint64((l - 1) & 31)
    nq = wb.shape[0]
    for t in prange(n):
        tmp = np.empty(nn, dtype=np.uint64)
        for u in range(2):
            row = R2[2 * t + u]
            for i in range(nlim):
                row[i] = R[t, i]
            if u == 1:
                row[bl] |= bm
            c = 0.0
            for q in range(nq):
                mullow(row, P3[wb[q]], nn, tmp)
                if l >= 64:
                    x = bits64(tmp, l - 64, nn)
                else:
                    v = tmp[0]
                    if nn > 1:
                        v |= tmp[1] << U32
                    v = v << np.uint64(64 - l)
                    x = float(v) / TWO64
                c += wv[q] * f4(x + ph[q])
            p2[2 * t + u] = part[t] + c
    return R2, p2


@njit(parallel=True, cache=True)
def level3(X, part, P, wa, wv, ph, first):
    """3-adic tree: x -> (x + u)/3, u = 0, 1, 2 (u = 1, 2 if first); cost sum_q wv[q] f(2^wa[q] x')"""
    n = X.shape[0]; nl = X.shape[1]
    nu = 2 if first else 3
    X3 = np.empty((nu * n, nl), dtype=np.uint64); p3 = np.empty(nu * n)
    nq = wa.shape[0]
    for t in prange(n):
        for uu in range(nu):
            u = uu + 1 if first else uu
            row = X3[nu * t + uu]
            rem = np.uint64(u)
            for i in range(nl - 1, -1, -1):
                cur = (rem << U32) | X[t, i]
                qd = cur // U3
                rem = cur - U3 * qd
                row[i] = qd
            c = 0.0
            for q in range(nq):
                c += wv[q] * f4(bits64(row, P - wa[q] - 64, nl) + ph[q])
            p3[nu * t + uu] = part[t] + c
    return X3, p3


def limbs_matrix_fast(Ns, nl):
    buf = b''.join(N.to_bytes(4 * nl, 'little') for N in Ns)
    return np.frombuffer(buf, dtype=np.uint32).reshape(len(Ns), nl).astype(np.uint64)


@njit(parallel=True, cache=True)
def combo_F(V, I1, I2, I3, S2, S3, P, K, tb, ta, tw, bmax, thr):
    """F_mu at theta = V[I1] + S2*V[I2] + S3*V[I3] mod 1 (I2, I3 < 0: term absent; S = +1/-1).
    Terms (tb, ta, tw) in any order (decreasing weight is best): the sum stops once it exceeds thr.
    Returns 9.0 when |theta| mod 1 < 2^-K (outside the domain)."""
    n = I1.shape[0]; nl = V.shape[1]; nt = tb.shape[0]
    out = np.empty(n)
    lowbit = P - K; li = lowbit >> 5; rr = np.uint64(lowbit & 31)
    for t in prange(n):
        T = np.empty((bmax + 1, nl), dtype=np.uint64)
        for i in range(nl):
            T[0, i] = V[I1[t], i]
        for rep in range(2):
            idx = I2[t] if rep == 0 else I3[t]
            sg = S2[t] if rep == 0 else S3[t]
            if idx < 0:
                continue
            if sg > 0:
                c = U0
                for i in range(nl):
                    v = T[0, i] + V[idx, i] + c
                    T[0, i] = v & M32; c = v >> U32
            else:
                c = U1
                for i in range(nl):
                    v = T[0, i] + (M32 - V[idx, i]) + c
                    T[0, i] = v & M32; c = v >> U32
        zero = True; ones = True
        for i in range(li, nl):
            x = T[0, i]; full = M32
            if i == li:
                x = x >> rr; full = M32 >> rr
            if x != U0:
                zero = False
            if x != full:
                ones = False
        if zero or ones:
            out[t] = 9.0
            continue
        for b in range(1, bmax + 1):
            c = U0
            for i in range(nl):
                v = T[b - 1, i] * U3 + c
                T[b, i] = v & M32; c = v >> U32
        F = 0.0
        for q in range(nt):
            F += tw[q] * f4(bits64(T[tb[q]], P - ta[q] - 64, nl))
            if F > thr:
                break
        out[t] = F
    return out


@njit(parallel=True, cache=True)
def smallnum_F(V, I, Km, P, K, tb, ta, tw, bmax, thr):
    """F_mu at theta = Km[t] * V[I[t]] mod 1 (Km < 2^31); conventions of combo_F"""
    n = I.shape[0]; nl = V.shape[1]; nt = tb.shape[0]
    out = np.empty(n)
    lowbit = P - K; li = lowbit >> 5; rr = np.uint64(lowbit & 31)
    for t in prange(n):
        T = np.empty((bmax + 1, nl), dtype=np.uint64)
        km = np.uint64(Km[t]); c = U0
        for i in range(nl):
            v = V[I[t], i] * km + c
            T[0, i] = v & M32; c = v >> U32
        zero = True; ones = True
        for i in range(li, nl):
            x = T[0, i]; full = M32
            if i == li:
                x = x >> rr; full = M32 >> rr
            if x != U0:
                zero = False
            if x != full:
                ones = False
        if zero or ones:
            out[t] = 9.0
            continue
        for b in range(1, bmax + 1):
            c = U0
            for i in range(nl):
                v = T[b - 1, i] * U3 + c
                T[b, i] = v & M32; c = v >> U32
        F = 0.0
        for q in range(nt):
            F += tw[q] * f4(bits64(T[tb[q]], P - ta[q] - 64, nl))
            if F > thr:
                break
        out[t] = F
    return out
