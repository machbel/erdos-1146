"""Checks for the lemmas of Theorem C (gamma_converse.md, Section 3).  Pure Python.
Run: python -I gammaC_checks.py
"""
import math, cmath, random
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext
random.seed(11463)
e = lambda x: cmath.exp(2j * math.pi * x)
s_ = lambda k: 2 ** (k + 2) - 4
l_ = lambda k: 2 ** (k + 2)
r_ = lambda k: math.ceil(math.sqrt(k / math.log(k + 2)))

print("== C1 Lemma 3.1 (existence, size)")
eta = 0.009
print("  16/eta^2 = %.1f (< 2e5: %s)" % (16 / eta ** 2, 16 / eta ** 2 < 2e5))
bad = 0; worst = 1e9
for k in range(1, 200):
    L = math.ceil(2e5 * (2 ** (k + 3) + r_(k) * math.log(k + 1) + math.log(l_(k)) + k + 20))
    lnH = (s_(k + 1) + 1) * math.log(2)
    lnfail = math.log(4) + math.log(8 * math.pi / eta) + lnH + math.log1p(eta / (8 * math.pi) * math.exp(-lnH)) - L * eta ** 2 / 16
    target = -10 - k - math.log(l_(k)) - r_(k) * math.log(k + 1)
    if lnfail > target: bad += 1
    worst = min(worst, target - lnfail)
    if lnH > 2 ** (k + 3): bad += 1
    # number of types with given k*: (l_k - 2) * #{S subset of k elements, |S|<=r} <= l_k (k+1)^r
    if k <= 60:
        nS = sum(math.comb(k, j) for j in range(0, min(k, r_(k)) + 1))
        if (l_(k) - 2) * nS > l_(k) * (k + 1) ** r_(k): bad += 1
print("  k*=1..199: ln(failure) <= -10-k*-ln(l)-r ln(k*+1): violations = %d (min slack %.1f nats); sum_k e^{-10-k} = %.2e < 1" % (bad, worst, sum(math.exp(-10 - k) for k in range(1, 100))))
mx = 0; tot = 0
for K in range(1, 120):
    tot += l_(K) * (K + 1) ** r_(K) * math.ceil(2e5 * (2 ** (K + 3) + r_(K) * math.log(K + 1) + math.log(l_(K)) + K + 20))
    mx = max(mx, tot / 2 ** (3 * K))
print("  size: max_{K<120} [sum_{k*<=K} l (k*+1)^r L] / 2^{3K} = %.3e (a finite constant C); 2^K <= (log2 M+4)/4" % mx)
print("  r(k) non-decreasing for k<10^5:", all(r_(k) <= r_(k + 1) for k in range(1, 10 ** 5)))

print("== C2 supports under carries (real radix l_k = 4,8,16,32), and binomial bound")
def digits(h, nb):
    return [(h >> s_(k)) % (1 << l_(k)) for k in range(nb)]
bad = 0; n = 0
nb = 4
import itertools
cands = [lambda q: 0, lambda q: 1, lambda q: q // 2, lambda q: q - 1, lambda q: q, lambda q: q - 2, lambda q: q // 2 - 1]
for combo in itertools.product(range(len(cands)), repeat=nb):
    es = [cands[c](1 << l_(k)) for k, c in enumerate(combo)]
    h = sum(ev << s_(k) for k, ev in enumerate(es))
    d = digits(h, nb + 1)
    n += 1
    if sum(1 for x in d if x) > sum(1 for x in es if x): bad += 1
for _ in range(20000):
    es = [random.choice([0, 0, 0, random.randrange(1, (1 << l_(k)) + 1), (1 << l_(k)), (1 << l_(k)) - 1]) for k in range(nb)]
    h = sum(ev << s_(k) for k, ev in enumerate(es)); d = digits(h, nb + 1); n += 1
    if sum(1 for x in d if x) > sum(1 for x in es if x): bad += 1
print("  #nonzero block digits <= #nonzero coefficients e_k (0<=e_k<=q_{k+1}): cases %d, violations %d" % (n, bad))
ok = True; c = 1
for m in range(1, 3001):
    if not Fr(math.comb(m, m // 2), 2 ** m) ** 2 * m * Fr(355, 113) <= 2: ok = False   # 355/113 > pi, so this is stronger
print("  C(m,[m/2]) 2^-m <= sqrt(2/(pi m)) for 1<=m<=3000 (exact, with 355/113>pi):", ok)

print("== C3 the claim |F(n+h)-F(n)| <= 2|supp(h) cap W| for n not in E (true addition, real radix, blocks 0..4)")
nbk = 5; W = [1, 2, 3]
def phi(k, n): return 1 if ((n >> s_(k)) % (1 << l_(k))) < (1 << (l_(k) - 1)) else -1
def F(n): return sum(phi(k, n) for k in W)
def inE(n):
    for k in W:
        u = (n >> s_(k)) % (1 << l_(k)); q = 1 << l_(k)
        if u in (q // 2 - 1, q - 1): return True
    return False
bad = 0; cnt = 0; maxjump = 0
for _ in range(60000):
    # n: random with adversarial blocks near the thresholds
    n = 0
    for k in range(nbk):
        q = 1 << l_(k)
        n |= random.choice([random.randrange(q), q // 2 - 2, q // 2, q - 2, 0, q // 2 + 1]) << s_(k)
    if inE(n): continue
    kst = random.randrange(1, nbk); S = [k for k in range(kst) if random.random() < 0.4]
    h = random.choice([1, random.randrange(1, 1 << l_(kst)), 1 << l_(kst)]) << s_(kst)
    for k in S:
        q = 1 << l_(k); h += random.choice([1, q - 1, q, q // 2, random.randrange(1, q + 1)]) << s_(k)
    supp = [k for k in range(nbk + 1) if (h >> s_(k)) % (1 << l_(k))]
    jump = abs(F(n + h) - F(n)); cnt += 1; maxjump = max(maxjump, jump)
    if jump > 2 * len([k for k in supp if k in W]): bad += 1
    if len(supp) > len(S) + 1: bad += 1
print("  cases %d, violations %d (max jump seen %d)" % (cnt, bad, maxjump))

print("== C4 Lemma 3.2 (kernel)")
print("  1/(8 sin(pi/16)) = %.5f (<=0.641); n sin(pi/2n) increasing for 8<=n<5000: %s" % (1 / (8 * math.sin(math.pi / 16)), all(n * math.sin(math.pi / (2 * n)) < (n + 1) * math.sin(math.pi / (2 * n + 2)) for n in range(8, 5000))))
mx = 0
for n in range(8, 130):
    for i in range(0, 2001):
        y = 1 / (2 * n) + (0.5 - 1 / (2 * n)) * i / 2000
        mx = max(mx, abs(math.sin(math.pi * n * y)) / (n * math.sin(math.pi * y)))
print("  max |D_n(y)| over 8<=n<130, ||y||>=1/(2n) (grid): %.5f" % mx)

print("== C5 Lemma 3.3 (visibility), exact rational theta, block structure s_k=2^(k+2)-4")
def absD(n, y):                 # y Fraction; |D_n(y)| = |sin(pi n y)|/(n |sin(pi y)|)
    y = y - (y.numerator // y.denominator)
    if y == 0: return 1.0
    ny = n * y; ny = ny - (ny.numerator // ny.denominator)
    getcontext().prec = 60
    yf = float(min(y, 1 - y)); nyf = float(min(ny, 1 - ny))
    sy = math.sin(math.pi * yf) if yf > 1e-12 else math.pi * yf
    sn = math.sin(math.pi * nyf) if nyf > 1e-12 else math.pi * nyf
    if n * sy == 0: return 1.0
    return sn / (n * sy)
bad = 0; cnt = 0; worst = 0.0
for _ in range(6000):
    LN = random.choice([8, 9, 12, 20, 28, 30, 40, 60, 61, 64, 70, 100, 124, 130])
    N = random.choice([random.randrange(max(240, 1 << (LN - 1)), 1 << LN), 15 << s_(random.randrange(1, 5)), (15 << s_(random.randrange(1, 5))) + random.randrange(100), 1 << s_(random.randrange(2, 6)), (16 << s_(random.randrange(1, 5))) - 1])
    if N < 240: continue
    nk = lambda k: N >> s_(k)
    kst = max(k for k in range(0, 8) if nk(k) >= 15)
    ist = min(l_(kst), max(i for i in range(1, 600) if 2 ** i + 2 <= nk(kst)))
    if ist < 3 or kst < 1 or (2 ** ist + 2) * 2 ** s_(kst) > N: bad += 1
    kind = random.randrange(6)
    if kind == 0: th = Fr(8, N)
    elif kind == 1: th = Fr(8, N) * Fr(random.randrange(1000, 1500), 1000)
    elif kind == 2: k = random.randrange(0, kst + 1); th = Fr(random.randrange(1, 2 ** s_(k + 1)), 2 ** s_(k + 1)) + Fr(random.randrange(0, 50), N)
    elif kind == 3: th = Fr(random.randrange(1, 10 ** 9), 10 ** 9 + random.randrange(10 ** 6))
    elif kind == 4: k = random.randrange(0, kst + 1); th = Fr(1, 2 ** s_(k)) * Fr(random.randrange(1, 64), 64) + Fr(8, N)
    else: th = Fr(1, 2) - Fr(random.randrange(0, 3), N)
    fr = th - (th.numerator // th.denominator); nrm = min(fr, 1 - fr)
    if nrm < Fr(8, N): continue
    vals = [absD(2 ** l_(k), th * 2 ** s_(k)) for k in range(kst)] + [absD(2 ** ist, th * 2 ** s_(kst))]
    cnt += 1; mn = min(vals); worst = max(worst, mn)
    if mn > 0.641: bad += 1
print("  cases %d, violations %d, largest min_k |D| found %.4f (bound 0.641)" % (cnt, bad, worst))

print("== C6 Lemma 3.4 (two discs)")
print("  arcsin 0.65 = %.3f deg, arcsin 0.641 = %.3f deg, cos(80.5 deg) = %.5f, 0.165*0.35/1.641 = %.5f" % (math.degrees(math.asin(0.65)), math.degrees(math.asin(0.641)), math.cos(math.radians(80.5)), 0.165 * 0.35 / 1.641))
mn = 9
for i in range(0, 721):
    for j in range(0, 721):
        for (rz, rD) in ((0.65, 0.641), (0.65, 0.3), (0.3, 0.641)):
            z = rz * e(i / 720); D = rD * e(j / 720)
            mn = min(mn, ((1 - z) * (1 - D).conjugate()).real / abs(1 - D) ** 2)
print("  min Re((1-z)conj(1-D))/|1-D|^2 on boundary grids: %.4f (claimed >= 0.0351; note says true min about 0.141)" % mn)

print("== C7 constants of Steps 0-6")
print("  sqrt(1e-10/(2 pi)) = %.4e (>= 3.9e-6)" % math.sqrt(1e-10 / (2 * math.pi)))
print("  1/0.35^2 = %.4f (8.17 used);  8.2e-10 * 1e9 = %.2f < 1 so m' >= 1/8.2e-10 - 1 = %.4e >= 1e9" % (1 / 0.35 ** 2, 8.2e-10 * 1e9, 1 / 8.2e-10 - 1))
print("  sqrt(8.2e-10) = %.3e (<= 3e-5 < phi(0) = %.4f)" % (math.sqrt(8.2e-10), 1 / math.sqrt(2 * math.pi)))
print("  2*1.641^2/0.359^2 = %.3f (<= 41.8);  41.8*1e-5 = %.2e (<= 4.2e-4)" % (2 * 1.641 ** 2 / 0.359 ** 2, 41.8e-5))
print("  0.0351*0.1795*(1-1e-9) - 4.2e-4 = %.6f (>= 0.0058)" % (0.0351 * 0.1795 * (1 - 1e-9) - 4.2e-4))
def kt(k): return min(1.0, r_(k) / 2 * math.sqrt(math.log(k / (2 * math.pi)) / k))
ks = [10 ** 9, 10 ** 9 + 1, 2 * 10 ** 9, 10 ** 10, 10 ** 12, 10 ** 15, 10 ** 30, 10 ** 100, 10 ** 300]
print("  kappa~(k*) at k* = 1e9, 1e9+1, 2e9, 1e10, 1e12, 1e15, 1e30, 1e100, 1e300:", ["%.4f" % kt(k) for k in ks])
print("  lower bound for kappa~ without the ceiling: (1/2)sqrt(ln(k/2pi)/ln(k+2)) at 1e9 = %.4f, increasing in k; 0.0058*0.47 = %.6f (>= 0.0027)" % (0.5 * math.sqrt(math.log(1e9 / (2 * math.pi)) / math.log(1e9 + 2)), 0.0058 * 0.47))
# Mills and concavity of F(p) = sqrt(p)/sqrt(ln(1/(A p))), high precision
getcontext().prec = 80
def Fd(p, A): return p.sqrt() / (-(A * p).ln()).sqrt()
bad = 0
for A in (Dc("6.283185307179586"), Dc("1"), Dc("0.001")):
    for ex in range(9, 60):
        for mant in (Dc("1"), Dc("0.5"), Dc("0.13")):
            p = mant * Dc(10) ** (-ex)
            hh = p / Dc(10 ** 6)
            f2 = (Fd(p + hh, A) - 2 * Fd(p, A) + Fd(p - hh, A)) / (hh * hh)
            Lam = -(A * p).ln()
            formula = Lam ** Dc("-0.5") * (3 / (Lam * Lam) - 1) / (4 * p ** Dc("1.5"))
            if f2 >= 0 or abs(f2 / formula - 1) > Dc("1e-6") or not (Fd(p + hh, A) > Fd(p, A)): bad += 1
print("  F''(p) formula vs finite differences (80 digits), F''<0 and F increasing on p<=1e-9, A in {2pi,1,1e-3}: violations =", bad)
print("  Lambda = ln(1/(A p)) at A=2pi, p=1e-9: %.3f (> sqrt3 = %.3f)" % (math.log(1 / (2 * math.pi * 1e-9)), math.sqrt(3)))
def Phibar(t): return 0.5 * math.erfc(t / math.sqrt(2))
def phi_(t): return math.exp(-t * t / 2) / math.sqrt(2 * math.pi)
print("  Mills Phibar(t) <= phi(t)/t for t in (0,12]:", all(Phibar(t / 100) <= phi_(t / 100) / (t / 100) for t in range(1, 1201)))
# truncated-normal means used in Step 5 (numerical integration)
def trunc_mean_upper(t, n=200000, top=14.0):
    hh = (top - t) / n; return sum((t + (i + 0.5) * hh) * phi_(t + (i + 0.5) * hh) for i in range(n)) * hh / Phibar(t)
print("  E[Z | Z>t] = phi(t)/Phibar(t): t=1: %.6f vs %.6f ; t=3: %.6f vs %.6f" % (trunc_mean_upper(1.0), phi_(1.0) / Phibar(1.0), trunc_mean_upper(3.0), phi_(3.0) / Phibar(3.0)))
print("  x -> sqrt(x)/sqrt(ln(x/2pi)) increasing for x >= 2 pi e = %.2f: %s" % (2 * math.pi * math.e, all(math.sqrt(x) / math.sqrt(math.log(x / (2 * math.pi))) < math.sqrt(x + 1) / math.sqrt(math.log((x + 1) / (2 * math.pi))) for x in range(18, 10 ** 5))))

print("== C8 rate of the bounded rounding (part 1): (r+1)/sqrt(m), m = K/2-2")
for K in (10 ** 2, 10 ** 4, 10 ** 8, 10 ** 16, 10 ** 32, 10 ** 64):
    print("  K = 1e%d: r = %.3e, (r+1)/sqrt(m) = %.4f, sqrt(2/ln K) = %.4f" % (round(math.log10(K)), r_(K), (r_(K) + 1) / math.sqrt(K / 2 - 2), math.sqrt(2 / math.log(K))))
