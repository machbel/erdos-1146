# Cyclic vertex-boundary problem, "safe set" form.
#
#   g(q) = min { |(X + G) \ X| / q : X subset of Z/q, |X| = q/2 }      (q = 2^k)
#
# For X with |X| = q/2 put Z = complement of X and Y = { y in Z : y - g in Z for all g in G }
# (the "safe" points).  Then (X+G)\X = Z \ Y, so
#
#   g(q) = 1/2 - max { |Y| : |Y u (Y - G)| <= q/2 } / q .
#
# This program searches for large Y with |N[Y]| <= q/2, N[Y] = Y u (Y - G), by greedy growth
# followed by simulated annealing with swap moves at fixed |Y|.  The final X is rebuilt and its
# boundary recomputed from scratch, so every printed value is a rigorous upper bound for g(q).
#
# usage: python cyc_core.py KIND k rounds sa_sweeps seed [outfile]
import sys, time
import numpy as np
from numba import njit
from cyc_sa import gens, boundary


@njit(cache=True)
def add_pt(z, Y, cov, D, q):
    """add z to Y; return number of newly covered points"""
    Y[z] = True
    new = 0
    for j in range(D.size):
        w = (z + D[j]) & (q - 1)
        if cov[w] == 0:
            new += 1
        cov[w] += 1
    return new


@njit(cache=True)
def rem_pt(y, Y, cov, D, q):
    Y[y] = False
    lost = 0
    for j in range(D.size):
        w = (y + D[j]) & (q - 1)
        cov[w] -= 1
        if cov[w] == 0:
            lost += 1
    return lost


@njit(cache=True)
def gain(z, cov, D, q):
    n = 0
    for j in range(D.size):
        if cov[(z + D[j]) & (q - 1)] == 0:
            n += 1
    return n


@njit(cache=True)
def greedy_add(Y, cov, D, q, ncand):
    """add the point with the smallest gain among ncand random candidates (all points if ncand>=q)"""
    bestz = -1
    bestg = 1 << 30
    if ncand >= q:
        off = np.random.randint(q)
        for i in range(q):
            z = (i + off) & (q - 1)
            if not Y[z]:
                g = gain(z, cov, D, q)
                if g < bestg:
                    bestg = g
                    bestz = z
                    if g == 0:
                        break
    else:
        for i in range(ncand):
            z = np.random.randint(q)
            if not Y[z]:
                g = gain(z, cov, D, q)
                if g < bestg:
                    bestg = g
                    bestz = z
    return bestz, add_pt(bestz, Y, cov, D, q)


@njit(cache=True)
def sa_fixed(Y, cov, C, D, q, steps, t0, t1, target):
    """swap moves at fixed |Y|, energy C = #covered; stops when C <= target. returns C"""
    ys = np.nonzero(Y)[0]
    n = ys.size
    for it in range(steps):
        temp = t0 * (t1 / t0) ** (it / steps)
        i = np.random.randint(n)
        y = ys[i]
        lost = rem_pt(y, Y, cov, D, q)
        # candidate: random neighbour-ish point (near the set) or uniform
        if np.random.random() < 0.8:
            base = ys[np.random.randint(n)]
            z = (base + D[np.random.randint(D.size)] - D[np.random.randint(D.size)]) & (q - 1)
        else:
            z = np.random.randint(q)
        if Y[z] or z == y:
            add_pt(y, Y, cov, D, q)
            continue
        new = add_pt(z, Y, cov, D, q)
        d = new - lost
        if d <= 0 or np.random.random() < np.exp(-d / temp):
            C += d
            ys[i] = z
            if C <= target:
                return C
        else:
            rem_pt(z, Y, cov, D, q)
            add_pt(y, Y, cov, D, q)
    return C


@njit(cache=True)
def run(D, q, rounds, sa_steps, ncand, seed):
    np.random.seed(seed)
    Y = np.zeros(q, np.bool_)
    cov = np.zeros(q, np.int32)
    C = 0
    half = q // 2
    size = 0
    bestY = Y.copy()
    bestsize = 0
    # greedy phase
    while True:
        z, new = greedy_add(Y, cov, D, q, ncand)
        C += new
        size += 1
        if C > half:
            break
        bestsize = size
        bestY[:] = Y
    # now |Y| = bestsize + 1 and C > half: try to repair by SA; if repaired, grow again
    for r in range(rounds):
        C = sa_fixed(Y, cov, C, D, q, sa_steps, 1.5, 0.05, half)
        if C <= half:
            bestsize = size
            bestY[:] = Y
            while True:
                z, new = greedy_add(Y, cov, D, q, ncand)
                C += new
                size += 1
                if C > half:
                    break
                bestsize = size
                bestY[:] = Y
    return bestsize, bestY


def build_X(Y, G, q):
    """complement of a q/2-set containing N[Y]; returns X (|X| = q/2)"""
    Z = Y.copy()
    idx = np.nonzero(Y)[0]
    for g in G:
        Z[(idx - g) % q] = True
    Z[idx] = True
    need = q // 2 - int(Z.sum())
    assert need >= 0
    if need:
        free = np.nonzero(~Z)[0]
        Z[free[:need]] = True
    return ~Z


if __name__ == '__main__':
    kind = sys.argv[1]
    k = int(sys.argv[2])
    rounds = int(sys.argv[3])
    sweeps = float(sys.argv[4])
    seed = int(sys.argv[5])
    out = sys.argv[6] if len(sys.argv) > 6 else None
    q = 1 << k
    rng = np.random.default_rng(12345 + k)
    G = gens(kind, k, rng)
    D = np.concatenate(([0], (-G) % q)).astype(np.int64)
    t = time.time()
    ncand = q if k <= 16 else 1 << 14
    size, Y = run(D, q, rounds, int(sweeps * q), ncand, seed)
    X = build_X(Y, G, q)
    B, _ = boundary(X, G, q)
    assert X.sum() == q // 2
    print(f'{kind} k={k} |G|={G.size} seed={seed} safe={size} B={B} g_ub={B / q:.4f} '
          f'(1/2-safe/q={0.5 - size / q:.4f}) t={time.time() - t:.0f}s', flush=True)
    if out:
        np.save(out, X)
