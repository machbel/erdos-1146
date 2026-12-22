"""Interval beam search (heuristic oracle for ALL real theta, not only p-adic rationals or sparse sums).
usage: python ibeam.py CERT c B [JHI JLO] [tag=] [s=11]
For every octave j: breadth-first version of the branch and bound of core2 (same node bound, kernel node_step
imported unchanged) with threshold L = c*LP: at depth d the nodes [n/2^d, (n+1)/2^d] with lower bound < L are kept;
if there are more than B, only the B nodes with the smallest lower bound survive (the octave is then NOT searched
completely: 'overflow').  At depth K+3 .. K+8 the point values at the left ends are computed; all values < L are
reported (lowest 400 per octave).  If no overflow occurred and no value < L was found down to depth K+12, the octave
is certified exactly as by core2.dfs2 (the same bounds, visited in another order)."""
import sys, json, os, time, math
import numpy as np
from numba import njit, prange
from core import Problem, MASK64
import core2
from core2 import node_step, point_value, CT, ST, EPS0, CMID, weights

HERE = os.path.dirname(os.path.abspath(__file__))


@njit(parallel=True, cache=True)
def level(Nhi, Nlo, i0, V, G, C, d, first, dfull, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid):
    """children at depth d of the nodes (depth d-1); first: the nodes are roots at depth d (no split)"""
    n = Nhi.shape[0]
    m = n if first else 2 * n
    oh = np.empty(m, dtype=np.uint64); ol = np.empty(m, dtype=np.uint64); oi = np.empty(m, dtype=np.int64)
    oV = np.empty(m); oG = np.empty(m); oC = np.empty(m); lb = np.empty(m); fp = np.full(m, 9.0)
    one = np.uint64(1); z = np.uint64(0)
    if d <= 64:
        hhi = one << np.uint64(64 - d); hlo = z
    else:
        hhi = z; hlo = one << np.uint64(128 - d)
    for t in prange(m):
        if first:
            a = Nhi[t]; b = Nlo[t]; sg = 0.0; p = t
        else:
            p = t >> 1
            if t & 1:
                b = Nlo[p] + hlo
                a = Nhi[p] + hhi + (one if b < Nlo[p] else z)
                sg = 1.0
            else:
                a = Nhi[p]; b = Nlo[p]; sg = -1.0
        l_, i_, V_, G_, C_ = node_step(a, b, d, i0[p], V[p], G[p], C[p], sg, Hhi, Hlo, hf, mu, CT, ST, eps0, cmid)
        oh[t] = a; ol[t] = b; oi[t] = i_; oV[t] = V_; oG[t] = G_; oC[t] = C_; lb[t] = l_
        if d >= dfull:
            fp[t] = point_value(a, b, Hhi, Hlo, mu)
    return oh, ol, oi, oV, oG, oC, lb, fp


def run_octave(P, mu, j, L, B, s=11, total=None):
    K = P.K
    idx, Hhi, Hlo, hf, w = weights(P, mu, total, None)
    s = max(1, min(s, 118 - j)); d0 = j + 1 + s
    dfull = K + 3; dmax = min(K + 12, 124)
    roots = np.arange(1 << s, 2 << s, dtype=np.uint64)
    Ns = [int(n) << (128 - d0) for n in roots]
    Nhi = np.array([(N >> 64) & MASK64 for N in Ns], dtype=np.uint64)
    Nlo = np.array([N & MASK64 for N in Ns], dtype=np.uint64)
    i0 = np.zeros(len(Ns), dtype=np.int64); V = np.zeros(len(Ns)); G = np.zeros(len(Ns)); C = np.zeros(len(Ns))
    lo128 = 1 << (128 - K)
    nodes = 0; over = []; found = []; maxw = 0
    for d in range(d0, dmax + 1):
        Nhi, Nlo, i0, V, G, C, lb, fp = level(Nhi, Nlo, i0, V, G, C, d, d == d0, dfull, Hhi, Hlo, hf, w, CT, ST, EPS0, CMID)
        nodes += len(lb)
        if d >= dfull:
            q = np.nonzero(fp < L)[0]
            for t in q[np.argsort(fp[q])[:400]]:
                N = (int(Nhi[t]) << 64) | int(Nlo[t])
                if lo128 <= N <= (1 << 127):
                    found.append((float(fp[t]), N))
        keep = np.nonzero((lb < L + 2e-9) & (Nhi < np.uint64(1 << 63)))[0]
        if d >= dfull:
            keep = keep[fp[keep] >= L]            # violating nodes are recorded, not subdivided (as in core2m)
        maxw = max(maxw, len(keep))
        if len(keep) > B:
            keep = keep[np.argpartition(lb[keep], B)[:B]]
            over.append(d)
        Nhi = Nhi[keep]; Nlo = Nlo[keep]; i0 = i0[keep]; V = V[keep]; G = G[keep]; C = C[keep]
        if len(keep) == 0:
            break
    found.sort()
    return dict(j=j, nodes=nodes, overflow=over, maxwidth=maxw, left=int(len(Nhi)), found=found[:400],
                certified=(not over and not found and len(Nhi) == 0))


if __name__ == '__main__':
    fn = sys.argv[1]; c = float(sys.argv[2]); B = int(float(sys.argv[3]))
    rest = [a for a in sys.argv[4:] if '=' not in a]; kw = dict(a.split('=', 1) for a in sys.argv[4:] if '=' in a)
    cert = json.load(open(fn)); K = cert['K']
    jhi = int(rest[0]) if rest else K - 1; jlo = int(rest[1]) if len(rest) > 1 else 1
    P = Problem(K, 0)
    pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
    mu = np.zeros(P.nT)
    for a, b, w in cert.get('mu', cert.get('mu_cert')):
        mu[pos[(a, b)]] = w
    LP = cert['LP']; L = c * LP
    print(f"K={K} LP={LP:.9f} L={L:.9f} (c={c}) beam B={B} octaves {jhi}..{jlo} threads={os.environ.get('NUMBA_NUM_THREADS')}", flush=True)
    t0 = time.time(); out = dict(K=K, LP=LP, c=c, L=L, B=B, source=os.path.basename(fn), octaves={}, violators=[])
    for j in range(jhi, jlo - 1, -1):
        r = run_octave(P, mu, j, L, B, s=int(kw.get('s', 11)))
        mn = r['found'][0][0] / LP if r['found'] else float('nan')
        out['octaves'][str(j)] = dict(nodes=r['nodes'], overflow=[min(r['overflow']), max(r['overflow'])] if r['overflow'] else [],
                                      maxwidth=r['maxwidth'], certified=r['certified'], nfound=len(r['found']), min=mn)
        out['violators'] += [[f, str(N), 128, j] for f, N in r['found'][:60]]
        print(f"  octave {j}: nodes={r['nodes']:.3e} max width={r['maxwidth']} overflow depths={out['octaves'][str(j)]['overflow']} left={r['left']} found={len(r['found'])} min F/LP={mn:.5f} complete={r['certified']} [{time.time()-t0:.0f}s]", flush=True)
        json.dump(out, open(os.path.join(HERE, 'certs', f"ibeam_K{K}_c{c}_B{B}{kw.get('tag', '')}.json"), 'w'))
    allf = [v[0] for v in out['violators']]
    print(f"RESULT ibeam K={K} c={c} B={B}: octaves complete (no overflow, nothing found): {sum(1 for o in out['octaves'].values() if o['certified'])}/{len(out['octaves'])}; min F/LP found = {min(allf)/LP if allf else float('nan'):.5f}; time {time.time()-t0:.0f}s", flush=True)
