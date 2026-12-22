"""Referee tests for notes/k2_conditional.md (exact arithmetic; own code)."""
import math, random, itertools
from fractions import Fraction as F
from math import gcd
rnd = random.Random(11)
def sres(x, Q):          # signed residue in (-Q/2, Q/2]
    x %= Q
    return x - Q if 2*x > Q else x
def rad(n):
    n = abs(n); r = 1; p = 2
    while p*p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0: n //= p
        p += 1
    return r*n if n > 1 else r
def nd(x):
    f = x - math.floor(x); return min(f, 1-f)
def clog(p, fr):   # ceil(log_p fr), fr positive Fraction
    n = 0
    if fr > 1:
        while F(p)**n < fr: n += 1
        return n
    while F(p)**(n-1) >= fr: n -= 1
    return n

# ---- Q1, Q2, and the arithmetic skeleton of Q4
cnt = 0; cnt4 = 0; edge = set()
for (p, q, taus, jmax) in [(3, 2, [F(1,4), F(1,8), F(1,9), F(1,27), F(1,5)], 13), (2, 3, [F(1,3), F(1,4), F(1,9), F(1,27)], 8)]:
    for j in range(1, jmax+1):
        Q = q**j
        for tau in taus:
            rho = clog(p, tau*Q)
            assert rho <= j*math.log(q)/math.log(p) + 1e-9
            if rho + 1 <= 0: edge.add((p, q, str(tau), j, rho))
            for _ in range(60):
                k = rnd.randrange(1, Q)
                if k % q == 0: continue
                W = 6*j + 7
                e = [sres(k*p**t, Q) for t in range(W)]
                good = [abs(x) < tau*Q for x in e]
                for t in range(W-1):
                    if good[t] and good[t+1]: assert e[t+1] == p*e[t]
                runs = []; t = 0
                while t < W:
                    if good[t]:
                        s = t
                        while t < W and good[t]: t += 1
                        runs.append((s, t-s))
                    else: t += 1
                for s, r in runs:
                    assert p**(r-1)*abs(e[s]) < tau*Q and r <= rho
                if rho + 1 > 0:
                    for T in (W, W//2, rho+1):
                        assert sum(1 for t in range(T) if not good[t]) >= T//(rho+1)
                # Q1(3) and Q4 skeleton for all pairs of good times with a bad one between
                gi = [t for t in range(W) if good[t]]
                for a in range(len(gi)):
                    for b in range(a+1, min(len(gi), a+6)):
                        s, s2 = gi[a], gi[b]
                        if all(good[s:s2+1]): continue
                        d = s2 - s
                        m, rem = divmod(p**d*e[s] - e[s2], Q)
                        assert rem == 0 and m != 0 and abs(m) <= p**d
                        g = gcd(p**d*e[s], e[s2])
                        assert gcd(g, q) == 1 and m % g == 0
                        A, B, C = p**d*abs(e[s])//g, abs(m)*Q//g, abs(e[s2])//g
                        tr = sorted([A, B, C]); assert tr[0] + tr[1] == tr[2]
                        assert gcd(A, B) == gcd(A, C) == gcd(B, C) == 1
                        if max(A, B, C) < 10**12:
                            assert rad(A*B*C) * g <= 6*abs(e[s]*e[s2]*m)
                        cnt4 += 1
                cnt += 1
print("Q1/Q2 passed (%d orbits), Q4 arithmetic skeleton passed (%d pairs)" % (cnt, cnt4))
print("   edge cases with rho_j+1 <= 0 (Lemma Q2 formula undefined/vacuous):", sorted(edge)[:6], "...", len(edge))

# ---- Q3 + Q6 skeleton (base 3, tau = 1/9): representation, minimal zero-sum subfamily
cnt = 0
for j in range(2, 13):
    Q = 2**j
    for _ in range(150):
        k = rnd.randrange(1, Q, 2); T = rnd.randrange(1, 5*j+3)
        b = sum(1 for t in range(T) if nd(F(k*3**t, Q)) >= F(1, 9))
        N, r = divmod(k*3**T, Q)
        assert 0 < r < Q and r % 2 == 1
        digs = [(N // 3**i) % 3 for i in range(T)]
        coef = {}
        i = 0
        while i < T:
            u = i
            while i < T and digs[i] == digs[u]: i += 1
            c = digs[u]
            if c:
                coef[i] = coef.get(i, 0) + c; coef[u] = coef.get(u, 0) - c
        coef = {a: c for a, c in coef.items() if c}
        assert sum(c*3**a for a, c in coef.items()) == 2*N
        assert all(c in (1, -1, 2, -2) for c in coef.values()) and len(coef) <= b+2 and all(0 <= a <= T for a in coef)
        assert 2*k*3**T == Q*sum(c*3**a for a, c in coef.items()) + 2*r
        # Q6: terms {-k3^T, c 2^{j-1} 3^a, r}
        terms = [-k*3**T] + [c*(Q//2)*3**a for a, c in coef.items()] + [r]
        assert sum(terms) == 0
        if T >= j and len(terms) <= 11:
            idx = len(terms)-1
            # all zero-sum subfamilies containing r that are minimal
            for size in range(1, len(terms)+1):
                found = False
                for sub in itertools.combinations(range(len(terms)-1), size-1):
                    if sum(terms[i] for i in sub) + r == 0:
                        Fm = [terms[i] for i in sub] + [r]
                        # minimal?
                        if any(sum(s2) == 0 for rr in range(1, len(Fm)) for s2 in itertools.combinations(Fm, rr)): continue
                        assert 0 in sub and len(Fm) >= 3
                        g = 0
                        for x in Fm: g = gcd(g, x)
                        assert g <= r
                        pr = 1
                        for x in Fm: pr *= x // g
                        assert (6*k*r) % rad(pr) == 0 if abs(pr) < 10**14 else True
                        found = True
                if found: break
        cnt += 1
print("Q3 and the Q6 skeleton passed,", cnt, "cases")

# ---- Q7: K2 => (L2) counting, adversarial data: K odd or 2*odd, |r| < 2^{j+1} any sign/parity, a_i may exceed T
def test_L(p, cset, rbound_num, trials):
    worst = 0; n = 0
    for _ in range(trials):
        j = rnd.randrange(2 if p == 3 else 1, 14); q = 2 if p == 3 else 3; Q = q**j
        m = rnd.randrange(0, 7); T = rnd.randrange(1, 60)
        exps = sorted(rnd.sample(range(0, T+8), m), reverse=True)
        cs = [rnd.choice(cset) for _ in exps]
        Nn = sum(c*p**a for c, a in zip(cs, exps))
        # choose r with |r| < bound such that p^T | Q*N + r and K = (Q N + r)/p^T admissible
        cands = []
        base = (-Q*Nn) % p**T
        for r in (base, base - p**T, base + p**T, base - 2*p**T):
            if abs(r) < rbound_num(Q):
                K = (Q*Nn + r)//p**T
                if K == 0: continue
                if p == 3:
                    kk = abs(K)
                    if kk % 2 == 0: kk //= 2
                    if kk % 2 == 0: continue
                else:
                    if K % 3 == 0: continue
                cands.append((K, r))
        for K, r in cands:
            assert K*p**T == Q*Nn + r
            x = F(K, Q)
            for s in (1, 2, 3, 5):
                bad = sum(1 for t in range(T) if nd(p**t*x) >= F(1, p**s))
                assert bad <= (m+1)*(s+1), (p, j, T, exps, cs, r, s, bad)
                worst = max(worst, bad/((m+1)*(s+1)))
            if m == 0:
                assert T <= j if p == 3 else T < 2*j
            n += 1
    return n, worst
print("Q7 converse count, base 3 (c in {+-1,+-2}, |r|<2^(j+1)): cases=%d worst ratio=%.3f" % test_L(3, [1, -1, 2, -2], lambda Q: 2*Q, 60000))
print("Q7 converse count, base 2 (c = +-1, |r|<3^j):            cases=%d worst ratio=%.3f" % test_L(2, [1, -1], lambda Q: Q, 60000))

# Q7 part 2 forward (base 2 digits of k/3^j, tau=1/4): m <= b+2, coefficients +-1
cnt = 0
for j in range(1, 9):
    Q = 3**j
    for _ in range(200):
        k = rnd.randrange(1, Q)
        if k % 3 == 0: continue
        T = rnd.randrange(1, 6*j+3)
        b = sum(1 for t in range(T) if nd(F(k*2**t, Q)) >= F(1, 4))
        N, r = divmod(k*2**T, Q); assert 0 < r < Q
        coef = {}
        i = 0
        while i < T:
            u = i; c = (N >> i) & 1
            while i < T and ((N >> i) & 1) == c: i += 1
            if c: coef[i] = coef.get(i, 0) + 1; coef[u] = coef.get(u, 0) - 1
        coef = {a: c for a, c in coef.items() if c}
        assert sum(c*2**a for a, c in coef.items()) == N and all(c in (1, -1) for c in coef.values()) and len(coef) <= b+2
        cnt += 1
print("Q7 part 2 forward passed,", cnt, "cases")

# ---- Q10
cnt = 0
for R in (2, 3, 4, 5, 7):
    for u in (2, 3, 4, 6):
        D = [0]*(R+1) + [2]*R + ([0]*R + [2]*R)*(u-1)
        P = len(D); assert P == 2*u*R + 1
        Nn = 0
        for dgt in D: Nn = 3*Nn + dgt
        g = gcd(Nn, 3**P - 1); k = Nn//g; Q = (3**P - 1)//g
        # order of 3 mod Q
        o = 1; x = 3 % Q
        while x != 1: x = x*3 % Q; o += 1
        assert o == P and Q > P
        es = [sres(k*pow(3, t, Q), Q) for t in range(P)]
        assert all(abs(e)*3**(R+2) >= 2*Q for e in es)
        for s in range(1, R+1):
            det = [1 if abs(e)*3**s >= Q else 0 for e in es]
            for T in (1, 2, R, R+1, 2*R+1, P, 3*P+2):
                ext = det*(T//P+2)
                for i in range(P):
                    assert sum(ext[i:i+T]) <= s*(F(T, R)+2)
        cnt += 1
print("Q10 passed,", cnt, "moduli")

# ---- Q8 (+ the identity used in Q9): random real-like theta = fraction, several tau
cnt = 0; links = 0; multi = 0; q9 = 0
for trial in range(6000):
    Mexp = rnd.choice([30, 48, 70])
    M = rnd.randrange(2**Mexp, 2**(Mexp+1))
    tau = rnd.choice([F(1,9), F(1,27), F(1,81), F(1,10), F(1,100)])
    Dt = -clog(3, tau) if F(3)**(-clog(3, tau)) * tau == 1 else None
    # floor(log_3(1/tau)) - 1
    fl = 0
    while F(3)**(fl+1) <= 1/tau: fl += 1
    Dtau = fl - 1; assert Dtau >= 1
    mode = rnd.randrange(3)
    if mode == 0:
        Y = F(rnd.randrange(1, 10**6), rnd.randrange(1, 1000))
        if Y < 1: Y = 1/Y
    elif mode == 1:          # theta close to a fraction w/(2^A 3^B): many good indices
        A = rnd.randrange(0, Mexp//2); B = rnd.randrange(0, Mexp//4); w = rnd.randrange(1, 50)
        th = F(w, 2**A*3**B) + F(rnd.randrange(-100, 101), 100*M*rnd.choice([3, 30, 300]))
        Y = M*th
        if Y < 1: continue
    else:                    # two competing fractions
        A = rnd.randrange(0, Mexp//2); B = rnd.randrange(0, Mexp//4); w = rnd.randrange(1, 9)
        th = F(w, 2**A*3**B) + F(1, 2**rnd.randrange(Mexp-8, Mexp+1))
        Y = M*th
    th = Y/M
    n = 0
    while 3**(n+1) <= M: n += 1
    n += 1
    hs = []; avals = []
    for b in range(n):
        a = (M // 3**b).bit_length() - 1
        h = 2**a*3**b; assert M < 2*h <= 2*M; hs.append(h); avals.append(a)
    good = {}; 
    for b in range(n):
        y = hs[b]*th; mb = math.floor(y + F(1, 2))
        if abs(y - mb) < tau:
            assert mb >= 1; good[b] = mb
    gb = sorted(good)
    xi = {b: F(good[b], hs[b]) for b in gb}
    # linking
    for i in range(len(gb)):
        for i2 in range(i+1, len(gb)):
            b, b2 = gb[i], gb[i2]
            if b2 - b <= Dtau:
                assert 2**(avals[b]-avals[b2])*good[b2] == 3**(b2-b)*good[b]; assert xi[b] == xi[b2]; links += 1
    # clusters do not interleave; span; w bound
    clusters = {}
    for b in gb: clusters.setdefault(xi[b], []).append(b)
    ivs = sorted((min(v), max(v), key) for key, v in clusters.items())
    for (lo, hi, key), (lo2, hi2, key2) in zip(ivs, ivs[1:]):
        assert hi < lo2 and lo2 - hi > Dtau
    for lo, hi, key in ivs:
        assert 3**(hi-lo) <= good[hi] < Y + tau
        assert key.numerator * 3**(hi-lo) < Y + tau
    sigma = math.log(float(Y + tau))/math.log(3)
    bad = n - len(gb)
    assert bad >= Dtau*(n - sigma - 1)/(sigma + 1 + Dtau) - 1e-9
    if len(ivs) >= 2:
        multi += 1
        # Q9 identity: 1 + Lambda = xi_{b'}/xi_b, |Lambda| < 3 tau / m_b, exponents bounded by log2 M
        (lo, hi, k1), (lo2, hi2, k2) = ivs[0], ivs[1]
        for b in clusters[k1]:
            for b2 in clusters[k2]:
                d = b2-b; E = avals[b]-avals[b2]
                Lam = F(2**E*good[b2], 3**d*good[b]) - 1
                assert Lam != 0 and abs(Lam) < 3*tau/good[b] and 1 + Lam == k2/k1
                assert good[b] > Y/2 - tau
                q9 += 1
        for key in (k1, k2):
            den = key.denominator; A = 0
            while den % 2 == 0: den //= 2; A += 1
            Bv = 0
            while den % 3 == 0: den //= 3; Bv += 1
            assert den == 1 and A <= math.log2(M) and Bv <= math.log2(M)
    cnt += 1
print("Q8 passed: %d cases, %d links, %d with >=2 clusters; Q9 identities on %d pairs" % (cnt, links, multi, q9))
