"""Exact branch and bound for  min_theta mu*_M{h : ||h theta|| >= 1/12},  theta in [1/M, 1/2],  M = 2^K.

mu*_M = 1/4 (uniform on P2) + 1/4 (uniform on P3) + 1/4 (uniform on T_M) + 1/4 (uniform on B_M = H cap (M/2, M]).

Nodes are dyadic intervals I = [n/2^d, (n+1)/2^d].  For h in T_M the image h*I mod 1 is the arc
[x0, x0+h]/2^d with x0 = h*n mod 2^d (exact in uint64, because 2^d | 2^64).
  h is CERTAINLY DETECTED on I   iff  2^d/12 <= x0  and  x0 + h <= 11*2^d/12;
  h is CERTAINLY UNDETECTED on I iff the arc lies in the open arc (-1/12, 1/12) mod 1.
LB(I) = total weight of certainly detected h  <=  inf_I mu*(detected).
If no h is uncertain, mu*(detected) is constant = LB on I ("pure" node): this gives exact upper bounds.
A node is discarded iff LB >= incumbent.  Unresolved nodes at the depth cap are reported (none => exact minimum).
All weights are integers (common denominator W), so there is no rounding anywhere.

Nodes still alive at the uint64 depth cap (59) are continued with Python integers down to depth 2K+12,
where every cell of the arrangement is resolved; "unresolved=0" therefore certifies the exact minimum.

usage: python bb_mustar.py K [K ...]
"""
import sys, math, time
import numpy as np
from numba import njit, prange

def setup(K):
    M = 1 << K
    T = sorted(2**a * 3**b for a in range(K + 1) for b in range(K) if 2**a * 3**b <= M)
    P2 = [h for h in T if h & (h - 1) == 0]
    P3 = [3**b for b in range(K) if 3**b <= M]
    B = [h for h in T if 2 * h > M]
    W = len(P2) * len(P3) * len(T) * len(B)
    s2, s3, sT, sB = set(P2), set(P3), set(T), set(B)
    w = [(W // len(P2)) * (h in s2) + (W // len(P3)) * (h in s3) + W // len(T) + (W // len(B)) * (h in sB) for h in T]
    return M, T, w, 4 * W, (len(P2), len(P3), len(T), len(B))

def exact_value(num, den, T, w):
    s = 0
    for h, wh in zip(T, w):
        r = (h * num) % den
        if 12 * min(r, den - r) >= den:
            s += wh
    return s

@njit(cache=True)
def node_eval(n, d, T, w):
    """returns (LB, number of uncertain h)"""
    one = np.uint64(1)
    mod = one << np.uint64(d)
    mask = mod - one
    lo = (mod + np.uint64(11)) // np.uint64(12)          # ceil(2^d/12): x0 >= lo  <=> x0/2^d >= 1/12
    hi = (np.uint64(11) * mod) // np.uint64(12)          # x0+h <= hi <=> (x0+h)/2^d <= 11/12
    lb = 0
    unc = 0
    nn = np.uint64(n)
    for i in range(T.shape[0]):
        h = T[i]
        x0 = (h * nn) & mask
        x1 = x0 + h
        if x0 >= lo and x1 <= hi:
            lb += w[i]
        else:
            # certainly undetected: arc inside open (-1/12,1/12): 12*dist < 2^d at both ends and no wrap past 1/2
            # case A: arc within [0, 1/12): 12*x1 < 2^d
            # case B: arc within (11/12, 1]: 12*x0 > 11*2^d and x1 <= 2^d
            # case C: arc crosses an integer: 12*x0 > 11*2^d and 12*(x1-2^d) < 2^d, x1 > 2^d, h < 2^d
            und = False
            if np.uint64(12) * x1 < mod:
                und = True
            elif np.uint64(12) * x0 > np.uint64(11) * mod:
                if x1 <= mod:
                    und = True
                elif h < mod and np.uint64(12) * (x1 - mod) < mod:
                    und = True
            if not und:
                unc += 1
    return lb, unc

@njit(cache=True)
def dfs(n0, d0, K, dmax, T, w, best0, ubuf):
    """DFS below node (n0,d0). returns best value, argmin (n,d), nodes, unresolved count, min LB among unresolved.
    The first len(ubuf) unresolved nodes (all at depth dmax) are stored in ubuf."""
    best = best0
    bn = np.uint64(0); bd = 0
    nodes = 0; unres = 0; unres_lb = best0
    sn = np.zeros(4 * dmax + 16, dtype=np.uint64)
    sd = np.zeros(4 * dmax + 16, dtype=np.int64)
    top = 0
    sn[0] = n0; sd[0] = d0; top = 1
    one = np.uint64(1)
    while top > 0:
        top -= 1
        n = sn[top]; d = sd[top]
        # domain: need I cap [1/M, 1/2] nonempty:  (n+1)/2^d >= 2^-K  and n/2^d <= 1/2
        if d >= 1 and n > (one << np.uint64(d - 1)):
            continue
        if d > K and (n + one) < (one << np.uint64(d - K)):
            continue
        nodes += 1
        lb, unc = node_eval(n, d, T, w)
        if lb >= best:
            continue
        inside = (d >= K) and (n >= (one << np.uint64(d - K))) and (d >= 1 and n < (one << np.uint64(d - 1)))
        if unc == 0 and inside:
            best = lb; bn = n; bd = d
            continue
        if d >= dmax:
            if unres < ubuf.shape[0]:
                ubuf[unres] = n
            unres += 1
            if lb < unres_lb:
                unres_lb = lb
            continue
        sn[top] = n * np.uint64(2) + one; sd[top] = d + 1; top += 1
        sn[top] = n * np.uint64(2); sd[top] = d + 1; top += 1
    return best, bn, bd, nodes, unres, unres_lb

UCAP = 4096

def py_node_eval(n, d, T, w):
    """big-integer version of node_eval (any depth)"""
    mod = 1 << d; lb = 0; unc = 0
    for h, wh in zip(T, w):
        x0 = (h * n) % mod; x1 = x0 + h
        if 12 * x0 >= mod and 12 * x1 <= 11 * mod:
            lb += wh
        elif 12 * x1 < mod or (12 * x0 > 11 * mod and (x1 <= mod or (h < mod and 12 * (x1 - mod) < mod))):
            pass
        else:
            unc += 1
    return lb, unc

def py_refine(nodes, d, K, T, w, best, arg, dcap):
    """continue the search below the given depth-d nodes with Python integers, down to depth dcap.
    returns best, arg, number of python nodes, list of (lb) still unresolved at dcap"""
    stack = [(n, d) for n in nodes]; cnt = 0; still = []
    while stack:
        n, dd = stack.pop(); cnt += 1
        if n > (1 << (dd - 1)) or (dd > K and n + 1 < (1 << (dd - K))):
            continue
        lb, unc = py_node_eval(n, dd, T, w)
        if lb >= best:
            continue
        inside = dd >= K and n >= (1 << (dd - K)) and n < (1 << (dd - 1))
        if unc == 0 and inside:
            best = lb; arg = (n, 1 << dd); continue
        if dd >= dcap:
            still.append(lb); continue
        stack.append((2 * n + 1, dd + 1)); stack.append((2 * n, dd + 1))
    return best, arg, cnt, still

@njit(parallel=True, cache=True)
def run_chunk(ns, d0, K, dmax, T, w, best0):
    m = ns.shape[0]
    rb = np.zeros(m, dtype=np.int64); rn = np.zeros(m, dtype=np.uint64); rd = np.zeros(m, dtype=np.int64)
    rnodes = np.zeros(m, dtype=np.int64); ru = np.zeros(m, dtype=np.int64); rul = np.zeros(m, dtype=np.int64)
    ubuf = np.zeros((m, UCAP), dtype=np.uint64)
    for i in prange(m):
        b, bn, bd, nodes, unres, ul = dfs(ns[i], d0, K, dmax, T, w, best0, ubuf[i])
        rb[i] = b; rn[i] = bn; rd[i] = bd; rnodes[i] = nodes; ru[i] = unres; rul[i] = ul
    return rb, rn, rd, rnodes, ru, rul, ubuf

def seeds(K, M):
    out = []
    for k in range(1, K + 1):
        out.append((1, 2**k)); out.append((3, 2**k)); out.append((5, 2**k))
    j = 1
    while 3**j <= M:
        out.append((1, 3**j)); out.append((2, 3**j)); j += 1
    for c in range(12, 40):
        out.append((c, 12 * M))
    return out

def solve(K, dextra=20, d0=None, verbose=True):
    M, T, w, W4, sizes = setup(K)
    Tn = np.array(T, dtype=np.uint64); wn = np.array(w, dtype=np.int64)
    best = W4 + 1; arg = None
    for num, den in seeds(K, M):
        if num * M >= den and 2 * num <= den:
            v = exact_value(num, den, T, w)
            if v < best:
                best, arg = v, (num, den)
    if verbose:
        print(f"K={K}: |P2|,|P3|,|T|,|B| = {sizes}; seed incumbent {best/W4:.5f} at {arg[0]}/{arg[1]}", flush=True)
    dmax = min(59, K + dextra)   # 12*x1 < 12*2^(d+1) must fit in uint64
    if d0 is None:
        d0 = min(K, 14)
    t0 = time.time()
    allns = np.arange(0, (1 << (d0 - 1)) + 1, dtype=np.uint64)
    # process the subtrees in an order that visits small theta-prefix patterns first is not needed; chunk and update incumbent
    tot_nodes = 0; tot_unres = 0; unres_lb = None; pending = []; overflow = 0
    chunk = 256
    for s in range(0, len(allns), chunk):
        ns = allns[s:s + chunk]
        rb, rn, rd, rnodes, ru, rul, ubuf = run_chunk(ns, d0, K, dmax, Tn, wn, best)
        tot_nodes += int(rnodes.sum()); tot_unres += int(ru.sum())
        for i in np.nonzero(ru)[0]:
            c = int(ru[i]); overflow += max(0, c - UCAP)
            pending.extend(int(x) for x in ubuf[i, :min(c, UCAP)])
        i = int(np.argmin(rb))
        if rb[i] < best:
            best = int(rb[i]); arg = (int(rn[i]), 1 << int(rd[i]))
    # exact refinement of the nodes left at the uint64 depth cap, with Python integers
    best, arg, pycnt, still = py_refine(pending, dmax, K, T, w, best, arg, 2 * K + 12)
    tot_nodes += pycnt
    tot_unres = len(still) + overflow
    unres_lb = min(still) if still else None
    if overflow: unres_lb = 0
    el = time.time() - t0
    num, den = arg
    g = math.gcd(num, den)
    return dict(K=K, value=best / W4, num=num // g, den=den // g, nodes=tot_nodes, unresolved=tot_unres,
                unres_lb=(None if unres_lb is None else unres_lb / W4), time=el, T=T, sizes=sizes, raw=(best, W4))

def components(num, den, K):
    M = 1 << K
    T = [2**a * 3**b for a in range(K + 1) for b in range(K) if 2**a * 3**b <= M]
    det = lambda h: 12 * min((h * num) % den, den - (h * num) % den) >= den
    P2 = [h for h in T if h & (h - 1) == 0]; P3 = [3**b for b in range(K) if 3**b <= M]; B = [h for h in T if 2 * h > M]
    return (sum(map(det, P2)), len(P2)), (sum(map(det, P3)), len(P3)), (sum(map(det, T)), len(T)), (sum(map(det, B)), len(B))

if __name__ == '__main__':
    for K in [int(x) for x in sys.argv[1:]] or [16, 20, 24]:
        r = solve(K)
        L = K * math.log(2)
        c = components(r['num'], r['den'], K)
        # a point strictly inside the minimising cell: for a pure node any interior point works; use the midpoint
        print(f"K={K}: MIN mu*-proportion = {r['value']:.6f} = {r['raw'][0]}/{r['raw'][1]}  on the cell starting at theta = {r['num']}/{r['den']}"
              f" (log2 theta = {math.log2(r['num']/r['den']):.3f}, M*theta = {r['num']*2**K/r['den']:.4g});"
              f" value*logM/loglogM = {r['value']*L/math.log(L):.3f}; nodes={r['nodes']}, unresolved={r['unresolved']}"
              f" (minLB {r['unres_lb']}); {r['time']:.1f}s", flush=True)
        print(f"      [left endpoint of the cell, closed detection] P2 {c[0]}, P3 {c[1]}, T {c[2]}, B {c[3]}", flush=True)
