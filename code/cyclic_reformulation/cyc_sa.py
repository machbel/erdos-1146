# Simulated annealing for the cyclic vertex-boundary problem
#   g(q) = min { |(X + G) \ X| / q : X subset of Z/q, |X| = q/2 },   q = 2^k,
# for several generator sets G (3-smooth numbers, powers of 2, axes, random control).
# Every reported value is the boundary of an explicit set, recomputed from scratch
# before printing, so each value is a rigorous UPPER bound for g(q) (label (d)).
#
# usage: python cyc_sa.py KIND k seeds sweeps [outfile]
#   KIND in {H, P2, AX, RND}
import sys, time
import numpy as np
from numba import njit


def gens(kind, k, rng=None):
    q = 1 << k
    if kind == 'H':
        g = sorted({(2**a * 3**b) % q for a in range(k + 1) for b in range(k + 1)
                    if 2**a * 3**b < q})
    elif kind == 'P2':
        g = [1 << a for a in range(k)]
    elif kind == 'AX':
        g = sorted({1 << a for a in range(k)} | {3**b for b in range(k) if 3**b < q})
    elif kind == 'RND':
        m = len(gens('H', k))
        s = {1}
        while len(s) < m:
            s.add(int(rng.integers(1, q)))
        g = sorted(s)
    else:
        raise ValueError(kind)
    return np.array(g, dtype=np.int64)


@njit(cache=True)
def boundary(X, G, q):
    cnt = np.zeros(q, np.int32)
    for x in range(q):
        if X[x]:
            for j in range(G.size):
                cnt[(x + G[j]) & (q - 1)] += 1
    B = 0
    for y in range(q):
        if (not X[y]) and cnt[y] > 0:
            B += 1
    return B, cnt


@njit(cache=True)
def anneal(X, G, q, sweeps, rho0, t0, t1, seed):
    np.random.seed(seed)
    m = G.size
    B, cnt = boundary(X, G, q)
    bestB = B
    bestX = X.copy()
    nstage = 12
    steps = sweeps * q // nstage
    for st in range(nstage):
        frac = st / (nstage - 1)
        rho = rho0 * (1.0 - frac)          # soft -> hard energy
        temp = t0 * (t1 / t0) ** frac
        phi = np.empty(m + 2)
        for c in range(m + 2):
            phi[c] = 0.0 if c == 0 else 1.0 - rho ** c
        # energy E = sum_{y not in X} phi[cnt[y]]
        for it in range(steps):
            x = np.random.randint(q)
            while not X[x]:
                x = np.random.randint(q)
            z = np.random.randint(q)
            while X[z]:
                z = np.random.randint(q)
            dE = 0.0
            dB = 0
            # remove x
            X[x] = False
            dE += phi[cnt[x]]
            if cnt[x] > 0:
                dB += 1
            for j in range(m):
                y = (x + G[j]) & (q - 1)
                c = cnt[y]
                cnt[y] = c - 1
                if not X[y]:
                    dE += phi[c - 1] - phi[c]
                    if c == 1:
                        dB -= 1
            # add z
            dE -= phi[cnt[z]]
            if cnt[z] > 0:
                dB -= 1
            X[z] = True
            for j in range(m):
                y = (z + G[j]) & (q - 1)
                c = cnt[y]
                cnt[y] = c + 1
                if not X[y]:
                    dE += phi[c + 1] - phi[c]
                    if c == 0:
                        dB += 1
            if dE <= 0.0 or np.random.random() < np.exp(-dE / temp):
                B += dB
                if B < bestB:
                    bestB = B
                    bestX[:] = X
            else:
                # revert
                X[z] = False
                for j in range(m):
                    cnt[(z + G[j]) & (q - 1)] -= 1
                X[x] = True
                for j in range(m):
                    cnt[(x + G[j]) & (q - 1)] += 1
    return bestB, bestX


def init_set(kind, k, rng):
    q = 1 << k
    X = np.zeros(q, np.bool_)
    if kind == 'rand':
        X[rng.permutation(q)[: q // 2]] = True
    elif kind == 'arc':
        X[: q // 2] = True
    elif kind == 'ham':
        s = np.array([bin(x).count('1') for x in range(q)])
        order = np.lexsort((rng.random(q), s))
        X[order[: q // 2]] = True
    return X


if __name__ == '__main__':
    kind = sys.argv[1]
    k = int(sys.argv[2])
    seeds = int(sys.argv[3])
    sweeps = int(sys.argv[4])
    out = sys.argv[5] if len(sys.argv) > 5 else None
    q = 1 << k
    rng = np.random.default_rng(12345 + k)
    G = gens(kind, k, rng)
    best = (q, None, None)
    t = time.time()
    for s in range(seeds):
        for ini in ('rand', 'arc', 'ham'):
            X = init_set(ini, k, rng)
            b0, _ = boundary(X, G, q)
            for (rho0, t0) in ((0.7, 0.5), (0.0, 0.6)):
                bB, bX = anneal(X.copy(), G, q, sweeps, rho0, t0, 0.03, 1000 * s + 7)
                chk, _ = boundary(bX, G, q)
                assert chk == bB and bX.sum() == q // 2
                print(f'{kind} k={k} |G|={G.size} seed={s} init={ini}(B0={b0}) rho0={rho0} '
                      f'B={bB} B/q={bB / q:.4f} t={time.time() - t:.0f}s', flush=True)
                if bB < best[0]:
                    best = (bB, bX.copy(), (s, ini, rho0))
    print(f'BEST {kind} k={k} |G|={G.size} B={best[0]} B/q={best[0] / q:.4f} from {best[2]}', flush=True)
    if out:
        np.save(out, best[1])
