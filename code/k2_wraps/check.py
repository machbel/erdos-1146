"""Exact-integer checks of the lemmas of REPORT.md (pure Python).

1. Lemma 1.1: E_{t+1} = 3E_t - w_t 2^j with w_t in {-1,0,1}; w_t != 0 iff ||k3^t/2^j|| > 1/6.
2. Lemma 1.2: E_{t+d} = 3^d E_t - 2^j W, W = sum w_{t+i} 3^{d-1-i}; |W| <= (3^d-1)/2;
   W is the residue of -E_{t+d} 2^{-j} mod 3^d of least absolute value (3-adic dual);
   and E_t/2^j = sum_i w_{t+i} 3^{-(i+1)} + 3^{-d} E_{t+d}/2^j (real balanced ternary).
3. Lemma 3.1: Phi(X) with v_2(Phi(3)) = j-2, ||Phi||_1 <= 2^{e+2}, <= 2(e+1) terms,
   degree <= (e+1) 2^v; for every t some node n has |E_{t+n}| >= 2^{j-e-4}.
4. Theorem A: wraps in every window of length T >= 2(e+1)2^v are >=
   (T/(4(e+1)) - l0)/(l0+1), l0 = floor((e+3) log_3 2); also the trivial bound.
5. Lemma 2.2: no vanishing subsum, and gcd = 1, for the tuples used in Theorem B (sampled).
"""
import random, math, itertools
from math import gcd, comb

def signed(x, j):
    m = 1 << j
    x %= m
    return x - m if x > m // 2 else x

def orbit(j, k, n):
    """E_0..E_n and w_0..w_{n-1}."""
    E = [signed(k, j)]
    w = []
    for _ in range(n):
        e3 = 3 * E[-1]
        nx = signed(e3, j)
        wt = (e3 - nx) >> j
        assert e3 - nx == wt << j and wt in (-1, 0, 1)
        w.append(wt); E.append(nx)
    return E, w

def v2(n):
    n = abs(n); c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

def phi(j, v):
    """coefficient dict of Phi for level j and step 2^v (v>=1)."""
    e, r = divmod(j - 2, v + 2)
    h = 1 << v
    c = {0: 1}
    def mul(c, s):   # multiply by (X^s - 1)
        d = {}
        for n, a in c.items():
            d[n + s] = d.get(n + s, 0) + a
            d[n] = d.get(n, 0) - a
        return {n: a for n, a in d.items() if a}
    for _ in range(e): c = mul(c, h)
    if r <= 2:
        c = {n: a << r for n, a in c.items()}
    else:
        c = mul(c, 1 << (r - 2))
    return e, r, c

random.seed(1)
L32 = math.log(2) / math.log(3)
# 1, 2
for trial in range(400):
    j = random.randint(2, 60); k = random.randrange(1, 1 << 62, 2); n = random.randint(1, 200)
    E, w = orbit(j, k, n)
    for t in range(n):
        assert (E[t] - k * pow(3, t, 1 << j)) % (1 << j) == 0
        assert (w[t] != 0) == (6 * abs(E[t]) > (1 << j))
        assert abs(E[t]) < (1 << (j - 1)) and E[t] % 2 == 1
    t = random.randint(0, n - 1); d = random.randint(1, n - t)
    W = sum(w[t + i] * 3 ** (d - 1 - i) for i in range(d))
    assert E[t + d] == 3 ** d * E[t] - (W << j)
    assert 2 * abs(W) <= 3 ** d - 1
    assert (W * (1 << j) + E[t + d]) % 3 ** d == 0
    # real expansion, exact rational identity times 2^j 3^d
    assert E[t] * 3 ** d == sum(w[t + i] * 3 ** (d - 1 - i) for i in range(d)) * (1 << j) + E[t + d]
print("checks 1-2 passed")

# 3
cnt = 0
for j in range(2, 80):
    for v in range(1, 9):
        e, r, c = phi(j, v)
        val = sum(a * 3 ** n for n, a in c.items())
        assert v2(val) == j - 2, (j, v)
        assert sum(abs(a) for a in c.values()) <= 2 ** (e + 2)
        assert len(c) <= 2 * (e + 1) and max(c) <= (e + 1) * (1 << v)
        if (e + 1) * (1 << v) > 3000: continue
        k = random.randrange(1, 1 << 62, 2)
        E, w = orbit(j, k, max(c) + 40)
        for t in range(40):
            s = sum(a * E[t + n] for n, a in c.items())
            assert s % (1 << j) in ((1 << (j - 2)), 3 * (1 << (j - 2)))
            # |E| >= 2^{j-e-4}  <=>  |E| 2^{e+4} >= 2^j
            assert max(abs(E[t + n]) for n in c) << (e + 4) >= (1 << j)
            cnt += 1
print("check 3 passed,", cnt, "cases")

# 4: all windows over the full period, k = 1 (covers all odd k), small j
def full_wraps(j):
    per = 1 << (j - 2)
    E, w = orbit(j, 1, per)
    assert E[per] == E[0]
    return [1 if x else 0 for x in w]
rows = []
for j in range(6, 21):
    w = full_wraps(j); per = len(w)
    pre = [0]
    for x in w + w: pre.append(pre[-1] + x)
    for v in range(1, 12):
        e, r, c = phi(j, v)
        T = 2 * (e + 1) * (1 << v)
        if T > per: continue
        mn = min(pre[i + T] - pre[i] for i in range(per))
        l0 = math.floor((e + 3) * L32 + 1e-12)
        bound = (T / (4 * (e + 1)) - l0) / (l0 + 1)
        triv = T / (j * L32 + 1) - 1
        assert mn >= bound - 1e-9, (j, v, mn, bound)
        rows.append((j, v, e, T, mn, bound, triv))
print("check 4 passed; sample rows (j, v, e, T, min wraps, Theorem A bound, trivial bound):")
for row in rows:
    if row[0] in (12, 16, 20): print("  %d %d %d %d %d %.1f %.1f" % row)

# 5
cnt = 0
for trial in range(3000):
    j = random.randint(3, 40); k = random.randrange(1, 1 << 42, 2); n = random.randint(2, 60)
    E, w = orbit(j, k, n)
    ends = [i for i in range(n) if w[i]]
    if not ends: continue
    d = ends[-1] + 1                    # window [0,d) ends right after a wrap
    terms = [3 ** d * E[0]] + [-w[i] * (1 << j) * 3 ** (d - 1 - i) for i in range(d) if w[i]] + [-E[d]]
    assert sum(terms) == 0
    g = 0
    for x in terms: g = gcd(g, x)
    assert g == 1
    if len(terms) <= 12:
        for m in range(1, len(terms)):
            for sub in itertools.combinations(terms, m):
                assert sum(sub) != 0
    cnt += 1
print("check 5 passed,", cnt, "tuples")
