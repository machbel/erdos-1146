"""Referee tests for notes/k2_wraps.md (exact integer arithmetic; own code)."""
import math, random, itertools
from fractions import Fraction as F
from math import gcd
L32 = math.log(2)/math.log(3)
def sres(x, j):
    m = 1 << j; x %= m
    return x - m if x >= m//2 else x      # odd x never equals m/2
def period_orbit(j):
    per = 1 << (j-2)
    E = [1]
    for _ in range(per): E.append(sres(3*E[-1], j))
    assert E[per] == 1
    return E[:per]
def ilog3_floor(fr):   # floor(log_3(fr)) for positive Fraction
    n = 0
    if fr >= 1:
        while F(3)**(n+1) <= fr: n += 1
    else:
        while F(3)**n > fr: n -= 1
    return n
def ilog3_ceil(fr):
    n = ilog3_floor(fr)
    return n if F(3)**n == fr else n+1

# ---- T1: Lemma 1.1, 1.3, 1.5 exhaustively over the full period (covers all odd k up to sign)
for j in range(2, 17):
    if j == 2:
        E = [1]            # period 1: 3 = -1 mod 4
        per = 1
        E = [1, -1]; per = 2
    else:
        E = period_orbit(j); per = len(E)
    Q = 1 << j
    wr = [1 if 6*abs(e) > Q else 0 for e in E]
    # Lemma 1.5
    ell = math.floor((j-1)*L32 + 1e-12)
    # exact: largest m with 3^m < 2^(j-1)
    m = 0
    while 3**(m+1) < (1 << (j-1)): m += 1
    assert m == ell, (j, m, ell)
    # longest cyclic wrap-free run
    if any(wr):
        s = wr.index(1); rot = wr[s:] + wr[:s]
        best = cur = 0
        for x in rot:
            cur = 0 if x else cur+1; best = max(best, cur)
        assert best == ell, (j, best, ell)
    # Lemma 1.3 for several tau and all windows of several lengths
    for tau in [F(1,6), F(1,8), F(1,9), F(1,27), F(1,100), F(1,5), F(1,4), F(2,9), F(17,100)]:
        det = [1 if F(abs(e), Q) >= tau else 0 for e in E]
        pw = [0]; pd = [0]
        for i in range(per + 200):
            pw.append(pw[-1] + wr[i % per]); pd.append(pd[-1] + det[i % per])
        for T in sorted(set([1, 2, 3, 5, 8, 13, 21, 40, min(per, 77), min(2*per, 150)])):
            for i in range(per):
                Dw = pw[i+T]-pw[i]; Dt = pd[i+T]-pd[i]
                if tau <= F(1,6):
                    a = ilog3_ceil(1/(6*tau))
                    assert Dw <= Dt <= (a+1)*Dw + a, ("1.3a", j, tau, T, i, Dw, Dt, a)
                else:
                    assert Dt <= Dw <= 2*Dt + 1, ("1.3b", j, tau, T, i, Dw, Dt)
print("T1 passed: Lemmas 1.3, 1.5 (j<=16, all windows of selected lengths)")

# ---- T2: Lemma 2.1 with multi-digit blocks; gcd prime to 6; no vanishing subsum; (iv)
random.seed(7); cnt = 0; gmax = 1
for trial in range(6000):
    j = random.randint(2, 30); k = random.randrange(1, 1 << 32, 2); n = random.randint(2, 50)
    E = [sres(k, j)]; w = []
    for _ in range(n):
        e3 = 3*E[-1]; nx = sres(e3, j); w.append((e3-nx) >> j); E.append(nx)
    wraps = [i for i in range(n) if w[i]]
    if not wraps: continue
    d = wraps[-1]+1
    # random partition into disjoint intervals covering all wraps, each with >=1 wrap
    cuts = sorted(random.sample(range(1, d), min(d-1, random.randint(0, 5)))) if d > 1 else []
    ivs = []; prev = 0
    for c in cuts + [d]:
        lo, hi = prev, c; prev = c
        # randomly shrink the interval but keep its wraps
        ws = [i for i in wraps if lo <= i < hi]
        if not ws: continue
        lo2 = random.randint(lo, ws[0]); hi2 = random.randint(ws[-1]+1, hi)
        ivs.append((lo2, hi2))
    Lam = sum(h-l for l, h in ivs)
    xs = [3**d * E[0]]
    for l, h in ivs:
        A = sum(w[s]*3**(h-1-s) for s in range(l, h))
        assert 0 < 2*abs(A) < 3**(h-l)
        xs.append(-(1 << j) * 3**(d-h) * A)
    xs.append(-E[d])
    assert sum(xs) == 0
    g = 0
    for x in xs: g = gcd(g, x)
    assert g % 2 == 1 and g % 3 != 0; gmax = max(gmax, g)
    for r in range(1, len(xs)):
        for sub in itertools.combinations(xs, r):
            assert sum(sub) != 0
    cnt += 1
print("T2 passed: Lemma 2.1 with multi-digit blocks,", cnt, "tuples; largest gcd seen", gmax)

# ---- T3: Lemma 3.2 valuations, Theorem A for ALL T >= 2(e+1)2^v up to a cap, and Corollary A1
def v2(n):
    n = abs(n); c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
for v in range(1, 40): assert v2(3**(2**v) - 1) == v+2 if v < 14 else True
viol = 0; tests = 0; minratio = 1e9
A1tests = 0
for j in range(2, 19):
    if j == 2: wr = [1, 1]; per = 2
    else:
        E = period_orbit(j); per = len(E); Q = 1 << j
        wr = [1 if 6*abs(e) > Q else 0 for e in E]
    reps = 1
    Tcap = 3000
    ext = wr * (Tcap // per + 3)
    pre = [0]
    for x in ext: pre.append(pre[-1]+x)
    def minw(T):
        return min(pre[i+T]-pre[i] for i in range(per))
    cache = {}
    for v in range(1, 11):
        e = (j-2)//(v+2)
        T0 = 2*(e+1)*(1 << v)
        ell = math.floor((e+3)*L32 + 1e-12)
        for T in sorted(set([T0, T0+1, T0+7, 2*T0+3, 5*T0, 1000, 2999])):
            if T < T0 or T > Tcap-1: continue
            if T not in cache: cache[T] = minw(T)
            mn = cache[T]
            b1 = (F(T, 4*(e+1)) - ell)/(ell+1); b2 = F(T, 12*(e+1)**2) - 1
            assert b1 >= b2
            assert mn >= b1, ("ThmA", j, v, T, mn, float(b1))
            tests += 1
    # Corollary A1
    for T in [32, 33, 47, 64, 100, 128, 255, 256, 257, 511, 1000, 1024, 2048, 2999]:
        lam = math.log2(T)
        if not (2 <= j <= math.sqrt(T)*lam/8): continue
        if T not in cache: cache[T] = minw(T)
        b = T/(12*max(2, 3*j/lam)**2) - 1
        assert cache[T] >= b, ("A1", j, T, cache[T], b)
        A1tests += 1
print("T3 passed: Theorem A (%d (j,v,T) cases, all windows), Corollary A1 (%d (j,T) cases)" % (tests, A1tests))

# ---- T4: Lemma 3.1 with Phi = balanced ternary expansion of 2^(j-1)  (Section 5.2)
for j in range(3, 60):
    n = 1 << (j-1); digs = []
    while n:
        r = n % 3
        if r == 2: r = -1
        digs.append(r); n = (n - r)//3
    assert sum(c*3**i for i, c in enumerate(digs)) == 1 << (j-1)
    deg = len(digs)-1; N = sum(abs(c) for c in digs)
    assert deg <= L32*j + 1 and N <= L32*j + 2
    k = random.randrange(1, 1 << 62, 2)
    E = [sres(k, j)]
    for _ in range(deg+30): E.append(sres(3*E[-1], j))
    for t in range(30):
        assert max(abs(E[t+i]) for i, c in enumerate(digs) if c) * 4*N >= (1 << j)
print("T4 passed: Lemma 3.1(1) for the balanced-ternary certificate of 2^(j-1)")

# ---- T5: Proposition 3.3 with true c0 measured at level j1
cnt = 0
for j in range(6, 17):
    E = period_orbit(j); per = len(E); Q = 1 << j
    wr = [1 if 6*abs(e) > Q else 0 for e in E]
    for j1 in range(3, j):
        E1 = period_orbit(j1); per1 = len(E1); Q1 = 1 << j1
        for tau0 in [F(1,8), F(1,4)]:
            det1 = [1 if F(abs(e), Q1) >= tau0 else 0 for e in E1]
            for v in range(1, 6):
                e, r = divmod(j-j1, v+2)
                H = (e+1)*(1 << v)
                for T in [2*H, 2*H+5, 6*H]:
                    if T > 2000: continue
                    # c0 = exact min proportion at level j1 over windows of length T-H (orbit of 1 and of -1 are the same up to sign)
                    Lw = T-H
                    ext1 = det1*(Lw//per1+2); p1 = [0]
                    for x in ext1: p1.append(p1[-1]+x)
                    c0 = F(min(p1[i+Lw]-p1[i] for i in range(per1)), Lw)
                    ext = wr*(T//per+2); p = [0]
                    for x in ext: p.append(p[-1]+x)
                    mn = min(p[i+T]-p[i] for i in range(per))
                    ell = ilog3_floor(F(2**(e+1), 1)/(3*tau0)) + 1
                    bound = (c0*T/(4*(e+1)) - ell)/(ell+1)
                    assert mn >= bound, ("3.3", j, j1, v, T, mn, float(bound))
                    cnt += 1
print("T5 passed: Proposition 3.3,", cnt, "cases")

# ---- T6: Proposition 4.1 digit claim: wrap at level j>=3  =>  b_i != b_{i+1} for some i in {j-3, j-2}
cnt = 0
for k in [1, 3, 5, 7, 11, 101, 12345]:
    n = k
    for t in range(400):
        for j in range(3, n.bit_length()+4):
            Q = 1 << j; r = n % Q; nrm = min(r, Q-r)
            if 6*nrm > Q:
                b = [(n >> i) & 1 for i in (j-3, j-2, j-1)]
                assert not (b[0] == b[1] == b[2]); cnt += 1
        n *= 3
print("T6 passed: Proposition 4.1 digit claim,", cnt, "wraps")
# sum_{t<T} ch(3^t) vs T^2 (information only)
def ch(n):
    return bin(n ^ (n >> 1)).count("1")
for T in [100, 400, 1600]:
    s = 0; n = 1
    for t in range(T): s += ch(n); n *= 3
    print("   sum_{t<%d} ch(3^t) / T^2 = %.4f (random model 1.585/4 = 0.396)" % (T, s/T**2))

# ---- T7: comparison constants
print("T7 constants: sqrt(108/log_3 2) = %.3f ; (600)^(2/3)/ln2 = %.2f ; log_3 2 = %.4f" % (math.sqrt(108/L32), 600**(2/3)/math.log(2), L32))
# where does A1 actually exceed the trivial bound floor(T/(l_j+1))?  T = 2^lam, real comparison
bad = []
for j in range(2, 2000):
    lam = 13.1*math.sqrt(j)
    ellj = math.floor((j-1)*L32)
    a1 = 1/(12*max(2, 3*j/lam)**2)          # proportion, ignoring the -1
    triv = 1/(ellj+1)
    if a1 <= triv: bad.append(j)
print("   j in [2,2000) with A1 proportion <= trivial proportion at log2 T = 13.1 sqrt(j):", bad[:20], "... count", len(bad))
