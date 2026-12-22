"""Checks for Lemma A4 (deviation), A5 (transfer, (2.1)), A6-A8 (Proposition R) and
A9-A12 (constants of Theorem A, Corollary A1).  Pure Python.  Run: python -I gapA_lemmaS_propR.py
"""
import random, math, cmath
random.seed(11461)
e = lambda x: cmath.exp(2j * math.pi * x)

print("== A4 Hoeffding bookkeeping")
# both parts < t=2 sqrt(K/d)  =>  modulus < sqrt(2) t = sqrt(8K/d); union over 2Q events of prob 2 e^{-d t^2/2} = 2 e^{-2K}
for K in (1, 2, 3, 5, 10, 20, 50):
    lhs = 2 * 2 ** K * 2 * math.exp(-2 * K)
    rhs = 4 * (2 / math.e ** 2) ** K
    print("  K=%3d  2Q*2e^{-2K} = %.6e   4(2/e^2)^K = %.6e   (<1: %s)" % (K, lhs, rhs, rhs < 1))
print("  note: the bound is >= 1 (vacuous) exactly for K=1:", 4 * (2 / math.e ** 2) > 1)

print("== A5 transfer identity and (2.1), exhaustive over X in Z/16 (Y = largest set with no edge)")
def law(K, beta):
    return [beta ** bin(h).count("1") * (1 - beta) ** (K - bin(h).count("1")) for h in range(1 << K)]
K = 4; Q = 16
maxid = 0.0; viol = 0; ncase = 0; tight = 0.0
for trial in range(12):
    beta = random.choice([0.05, 0.1, 0.2, 0.3, 0.5]); eps = 2 * beta
    d = random.choice([2, 4, 8, 16])
    w = law(K, beta)
    T = random.choices(range(Q), weights=w, k=d)
    pihat = [sum(w[h] * e(h * xi / Q) for h in range(Q)) for xi in range(Q)]
    Delta = max(abs(sum(e(h * xi / Q) for h in T) / d - pihat[xi]) for xi in range(Q))
    # identity check on a few random pairs
    for _ in range(20):
        X = [random.random() < 0.5 for _ in range(Q)]; Y = [random.random() < 0.5 for _ in range(Q)]
        Xh = [sum(X[x] * e(-x * xi / Q) for x in range(Q)) / Q for xi in range(Q)]
        Yh = [sum(Y[x] * e(-x * xi / Q) for x in range(Q)) / Q for xi in range(Q)]
        for h in T[:2]:
            direct = sum(1 for x in range(Q) if X[x] and Y[(x + h) % Q]) / Q
            four = sum(Xh[xi].conjugate() * Yh[xi] * e(h * xi / Q) for xi in range(Q))
            maxid = max(maxid, abs(direct - four))
    if Delta > 1:
        continue
    for Xm in range(1, 1 << Q):
        reach = 0
        for h in set(T):
            reach |= ((Xm << h) | (Xm >> (Q - h))) & (Q * 0 + (1 << Q) - 1)
        Ym = ~reach & ((1 << Q) - 1)
        if Ym == 0:
            continue
        a = bin(Xm).count("1") / Q; b = bin(Ym).count("1") / Q
        ncase += 1
        if a * b > Delta ** eps + 1e-12:
            viol += 1
        tight = max(tight, a * b / Delta ** eps)
print("  max |direct - Fourier| = %.2e ; (2.1) cases = %d, violations = %d, max ab/Delta^eps = %.4f" % (maxid, ncase, viol, tight))
# exponent step: 1/(1/eps - 1/2) >= eps for 0<eps<=1
print("  min over eps of 1/(1/eps-1/2) - eps =", min(1 / (1 / x - 0.5) - x for x in [i / 1000 for i in range(1, 1001)]))

print("== A6-A8 Proposition R: constants on a grid of alpha, and the block inclusions on random instances")
worst = 1e9
for i in range(1, 1000):
    al = i / 1000
    delta = (1 - al) / 12; kappa = al * (1 - al) / 48; tau = min(al / 2, (1 - al) / 4)
    assert abs(kappa - al * delta / 4) < 1e-15
    assert 2 * kappa / delta <= al / 2 + 1e-15          # sum e_j <= alpha/2
    assert math.floor(1 / delta) >= 12                   # J >= 12
    gap = (1 - al - 3 * delta - tau) - 3 * kappa         # must be > 0 (contradiction)
    assert (1 - al - 3 * delta - tau) >= (1 - al) / 2 - 1e-15
    worst = min(worst, gap / (1 - al))
print("  grid alpha=0.001..0.999: all constant identities hold; min (1-a-3d-tau-3kappa)/(1-a) = %.4f (>0)" % worst)
viol = 0; ninst = 0
for trial in range(300):
    K = random.choice([3, 4, 5]); Q = 1 << K; J = random.randrange(4, 9); N = J * Q + random.randrange(Q)
    dens = random.uniform(0.2, 0.9)
    A = set(n for n in range(1, N + 1) if random.random() < dens)
    U = [Q + random.randrange(Q) for _ in range(random.randrange(1, 4))]      # case (ii): U in [2^K, 2^{K+1})
    G = set([1 << i for i in range(0, 12)]) | set(U)
    S = set(A) | set(g for g in G if g <= N)
    for a in A:
        for g in G:
            if a + g <= N:
                S.add(a + g)
    blk = lambda X, j: set(x % Q for x in X if (j - 1) * Q < x <= j * Q)
    Aj = {j: blk(A, j) for j in range(1, J + 1)}; Dj = {j: blk(S - A, j) for j in range(1, J + 1)}
    ninst += 1
    for j in range(1, J):
        if not Aj[j] <= (Aj[j + 1] | Dj[j + 1]):                 # monotonicity (uses Q in G)
            viol += 1
    for j in range(1, J - 1):
        for u in U:
            img = set((x + u) % Q for x in Aj[j])
            if not img <= (Aj[j + 2] | Dj[j + 1] | Dj[j + 2]):   # the shift inclusion, case (ii)
                viol += 1
print("  random instances = %d, violations of A_j <= A_{j+1} u D_{j+1} or (A_j+u') <= A_{j+2} u D_{j+1} u D_{j+2}: %d" % (ninst, viol))

print("== A9 size of H'")
for K0 in (10, 100, 1000, 10 ** 5):
    cnt = sum(1 + k ** 3 for k in range(K0 + 1))
    print("  K0=%6d  sum(1+k^3) = %.4e  (K0+1)^4 = %.4e  ratio to (ln 2^K0)^4 = %.4f" % (K0, cnt, (K0 + 1) ** 4, cnt / (K0 * math.log(2)) ** 4))

print("== A10 Lemma Q constant and brute force; |J| >= K0/3")
print("  sum_{d>=1} 4 sin^2(pi 2^-d) = %.6f (<7)" % sum(4 * math.sin(math.pi * 2.0 ** -d) ** 2 for d in range(1, 60)))
def kplus(n):
    s = "0" + bin(n)[2:] + "0"
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
mx = 0
for n in range(1, 1 << 13):
    Qn = sum(abs(e(n / 2 ** j) - 1) ** 2 for j in range(1, 60))
    mx = max(mx, Qn / kplus(n))
print("  max Q(n)/kappa2+(n), n<2^13: %.4f (<=7)" % mx)
bad = 0
for lw in range(0, 12):                       # omega = 2^lw exactly, and non-powers
    for om in (2 ** lw, 2 ** lw + 0.5, 3 * 2 ** lw / 2 + 0.1):
        for K0 in range(max(1, math.ceil(6 * (math.log2(om) + 2))), 400):
            J = range(math.ceil(K0 / 2), K0 - math.ceil(math.log2(om)) + 1)
            if len(J) < K0 / 3 or min(J) < 1:
                bad += 1
print("  |J| >= K0/3 and J subset [1,..] whenever K0 >= 6(log2 omega + 2): violations =", bad)
print("  7*(2+2 eps K0)/(K0/3) = 42(1/K0+eps): check eps=0.1,K0=50:", 7 * (2 + 2 * 0.1 * 50) / (50 / 3), 42 * (1 / 50 + 0.1))

print("== A11 existence of T'_k for the example eps_k = ln(k+2)^(-1/2): P(F fails)+P(W fails) < 1")
k0 = None
for k in range(1, 5000):
    ek = math.log(k + 2) ** -0.5
    pf = 4 * (2 / math.e ** 2) ** k; pw = k ** 3 * math.exp(-(ek / 2) * k / 3)
    ok = pf + pw < 1
    if ok and k0 is None:
        k0 = k
    if not ok:
        k0 = None
print("  least k0 such that the union bound is <1 for all k0<=k<5000:", k0)

print("== A12 how large K must be for (CE):  (sqrt8/K)^{eps_K} < alpha*tau/2")
for al in (0.5, 0.1, 0.01):
    tau = min(al / 2, (1 - al) / 4); target = al * tau / 2
    # solve eps_K (ln K - ln sqrt 8) > ln(1/target) with eps_K = ln(K+2)^(-1/2):  ~ sqrt(ln K) > ln(1/target)
    lnK = math.log(1 / target) ** 2
    for _ in range(200):
        lnK = (math.log(1 / target) * math.sqrt(lnK) + math.log(math.sqrt(8)))
    print("  alpha=%.2f: target=%.3e, need ln K > about %.1f, i.e. K > e^%.1f, N > 2^K" % (al, target, lnK, lnK))
print("== Corollary A1: 42/90 = %.4f < ln 2 = %.4f (so the constant 90 works for log base e or 2)" % (42 / 90, math.log(2)))
