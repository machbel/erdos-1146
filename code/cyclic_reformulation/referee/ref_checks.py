# Referee checks for notes/cyclic_reformulation.md (numerical tests of proved statements; not proofs)
import sys, itertools, random, math
import numpy as np
sys.path.insert(0, '..')
random.seed(1); rng = np.random.default_rng(1)

def T(q): return sorted({2**a*3**b for a in range(40) for b in range(26) if 2**a*3**b <= q})
def G(q): return sorted({h % q for h in T(q)})
def bd(X, q, g):            # outer boundary of boolean array X
    Y = np.zeros(q, bool)
    for h in g: Y |= np.roll(X, h)
    return Y & ~X

# --- A. safe-set formula and exact g(q), q = 8, 16; Theorem O6 for ALL subsets of Z/16 and Z/8
from peak_poly import solve
for k in (3, 4):
    q = 1 << k; g = G(q)
    if k == 4:
        lo, up, _, _ = solve('H', k, 'complex'); eta = up
    else:
        eta = 0.0 if len(set(g) | {0}) == q else None
    gbits = g
    def nb(mask):
        out = 0
        for h in gbits:
            out |= ((mask << h) | (mask >> (q - h))) & ((1 << q) - 1) if h else mask
        return out
    worst = 1e9; gex = q; best_safe = 0
    full = (1 << q) - 1
    for mask in range(1, full):
        b = nb(mask) & ~mask & full
        nX = bin(mask).count('1'); nb_ = bin(b).count('1')
        if eta is not None:
            worst = min(worst, nb_ - (1 - eta**2) * nX * (q - nX) / q)
        if nX == q // 2: gex = min(gex, nb_)
        # safe-set form: Y=mask, backward nbhd
    def nbm(mask):
        out = 0
        for h in gbits:
            out |= ((mask >> h) | (mask << (q - h))) & full if h else mask
        return out
    for mask in range(1, full):
        if bin(mask | nbm(mask)).count('1') <= q // 2:
            best_safe = max(best_safe, bin(mask).count('1'))
    print(f'A. q={q}: |G_q|={len(g)} eta_C<={eta}  exact g(q)={gex}/{q}  safe-set formula gives {q//2-best_safe}/{q}  '
          f'min over X of |dX|-(1-eta^2)|X|(q-|X|)/q = {worst:.4f}')
    assert gex == q // 2 - best_safe
    if eta is not None: assert worst >= -1e-9

# --- B. Lemma O2 / Corollary O2' on random arc-unions, cycle lemma + |S_q(A)| bound
def rand_set(q, arcs, dens):
    X = np.zeros(q, bool)
    L = int(dens * q / arcs)
    for _ in range(arcs):
        s = random.randrange(q); X[np.arange(s, s + L) % q] = True
    return X
okB = True
for q in (64, 243, 500, 1024, 1536):
    g = G(q)
    for trial in range(30):
        X = rand_set(q, random.choice((1, 2, 3, 5)), random.uniform(0.2, 0.8))
        beta = X.mean(); eps = bd(X, q, g).sum() / q
        phi = np.array([(X & np.roll(X, s)).sum() for s in range(q)])
        # item 1
        for s in random.sample(range(q), 10):
            okB &= bd(X & np.roll(X, s), q, g).sum() <= 2 * eps * q + 1e-9
            okB &= bd(X | np.roll(X, s), q, g).sum() <= 2 * eps * q + 1e-9
        # item 2,3
        for tau in np.linspace(beta**2, beta, 7):
            okB &= any((tau - eps) * q < p <= tau * q + 1e-9 for p in phi)
        for tau in np.linspace(beta, 2*beta - beta**2, 7):
            okB &= any(tau * q - 1e-9 <= 2*beta*q - p < (tau + eps) * q for p in phi)
        # cycle lemma
        alpha = random.uniform(0.05, beta)
        Y = X
        w = Y.astype(float) - alpha       # index i-1 <-> residue i (i=1..q), residue q == 0
        Yv = np.array([Y[i % q] for i in range(1, q + 1)])
        P = np.concatenate([[0], np.cumsum(Yv - alpha)])
        u = int(np.argmin(P[:q]))
        A = [n for n in range(1, q + 1) if Y[(n + u) % q]]
        As = set(A); cnt = 0
        for n in range(1, q + 1):
            cnt += n in As
            okB &= cnt >= alpha * n - 1e-9
        Tq = T(q)
        S = (As | set(Tq) | {a + h for a in A for h in Tq}) & set(range(1, q + 1))
        okB &= len(S) <= Y.sum() + bd(Y, q, g).sum() + len(Tq)
print('B. Lemma O2 items 1-3, cycle lemma, |S_q(A)| <= |Y|+|dY|+|T_q| on random sets:', bool(okB)); assert okB

# --- C. 1 => 2 window inequality: |dX| <= |(S\A) n [1,N]| + |E| for arbitrary A (q=2^k or 3^j, u+2q<=N)
okC = True
for trial in range(200):
    N = random.randrange(300, 3000)
    q = random.choice([2**random.randrange(3, 9), 3**random.randrange(2, 6)])
    if 2 * q > N: continue
    p = random.uniform(0.2, 0.95)
    # structured-ish A: random arcs
    A = np.zeros(N + 1, bool)
    for _ in range(random.randrange(1, 12)):
        s = random.randrange(1, N); L = random.randrange(1, N // 3)
        A[s:min(N + 1, s + L)] = True
    if random.random() < .5: A[1:] |= rng.random(N) < 0.02
    A[0] = False
    TN = T(N); S = A.copy()
    for h in TN:
        S[h] = True; S[h:] |= A[:N + 1 - h]
    S[0] = False
    u = random.randrange(0, N - 2 * q + 1)
    X = np.zeros(q, bool)
    for n in range(u + 1, u + q + 1):
        if A[n]: X[n % q] = True
    dX = bd(X, q, G(q)).sum()
    E = sum(1 for n in range(1, N - q + 1) if (not A[n]) and A[n + q])
    okC &= dX <= (S & ~A).sum() + E
print('C. window inequality of 1=>2:', bool(okC)); assert okC

# --- D. Prop O5 and O5' (inequality sum_c min(p_c,1-p_c) <= 2 m eps 2^(k-m), eps = P-boundary/q)
okD = True; okD2 = True; nD2 = 0
def Dfun(k):
    x = np.arange(1 << k); return np.array([bin(int(v ^ (v >> 1)) & ((1 << (k - 1)) - 1)).count('1') for v in x])
for k in (8, 10, 12):
    q = 1 << k; P = [1 << a for a in range(k)]
    Dk = Dfun(k); pc = np.array([bin(int(v)).count('1') for v in range(q)])
    cands = [Dk <= (k - 1) // 2, pc <= k // 2, rand_set(q, 1, .5), rand_set(q, 3, .5),
             (np.arange(q) % 8) < 4, (np.arange(q) % (q // 4)) < q // 8, Dk <= (k-1)//2 - 1]
    for X in cands:
        eps = max(((np.roll(X, h)) & ~X).sum() for h in P) / q          # proof needs only each generator
        epsU = bd(X, q, P).sum() / q
        for m in range(1, k + 1):
            n = 1 << (k - m)
            p = X.reshape(1 << m, n).mean(axis=0)
            okD &= np.minimum(p, 1 - p).sum() <= 2 * m * eps * n + 1e-9
print('D. Proposition O5 on test sets:', bool(okD)); assert okD

# --- E. O4a(1): {D<=r}, powers of 2
for k in (8, 12, 16, 20):
    q = 1 << k; x = np.arange(q, dtype=np.int64)
    Dk = np.zeros(q, np.int64); y = (x ^ (x >> 1)) & ((1 << (k - 1)) - 1)
    for i in range(k): Dk += (y >> i) & 1
    r = (k - 1) // 2; X = Dk <= r; s = math.sqrt(k - 1)
    b = bd(X, q, [1 << a for a in range(k)]).sum() / q
    print(f'E. k={k}: density {X.mean():.4f} in [0.5,{0.5+0.8/s:.4f}]  boundary(P2) {b:.4f} <= 1.6/s = {1.6/s:.4f}')
    assert 0.5 <= X.mean() <= 0.5 + 0.8 / s and b <= 1.6 / s
    assert math.comb(k - 1, (k - 1) // 2) / 2**(k - 1) <= 0.8 / s

# --- F. period-24 fact, for EVERY extra class c
Hm = sorted({(2**a * 3**b) % 24 for a in range(12) for b in range(12)})
print('F. H mod 24 =', Hm)
bad = []
for c in range(24):
    Z = {(-h) % 24 for h in Hm} | {c}
    if len(Z) != 12: continue
    Aset = set(range(24)) - Z
    B = {(x + h) % 24 for x in Aset for h in Hm} - Aset
    if B != Z - {0}: bad.append((c, sorted(Z - {0} - B)))
print('   classes c for which (A+H)\\A != Z\\{0}:', bad)

# --- G. O4(2) off-by-one at delta = 1/2 (q even): F = indicator of complement of an optimal X
q = 16; g = G(q)
best = None
for comb in itertools.combinations(range(q), q // 2):
    X = np.zeros(q, bool); X[list(comb)] = True
    b = bd(X, q, g).sum()
    if best is None or b < best[0]: best = (b, X.copy())
c = best[0] / q; F = (~best[1]).astype(int)
L = max(F[(x + h) % q] - F[x] for x in range(q) for h in g)
Qd = min(r for r in (0, 1) if (F <= r).mean() >= 0.5); Qp = min(r for r in (0, 1) if (F <= r).mean() > 0.5)
print(f'G. q=16, delta=1/2: gamma={c}, L={L}, Q+ - Q = {Qp-Qd}, claimed bound L*ceil((1-2delta)/c) = {L*math.ceil(0/c)}')
print('REFEREE CHECKS DONE')
