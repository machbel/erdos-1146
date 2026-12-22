"""Checks for the lemmas of Theorem B (gap_examples.md, Section 5).  Pure Python.
Run: python -I gapB_checks.py
"""
import math, cmath, random
from fractions import Fraction as Fr
random.seed(11462)
e = lambda x: cmath.exp(2j * math.pi * x)
c1 = math.sin(math.pi / 16) ** 2
print("c1 = sin^2(pi/16) = %.6f, c2 = c1/2 = %.6f" % (c1, c1 / 2))

print("== B1 Lemma D: #good c >= n/4 and E_n(y) >= c1 for ||y|| >= 1/(4(n+1))")
def dist(x):
    x = x - math.floor(x); return min(x, 1 - x)
minE = (9, 0, 0); mingood = (9, 0, 0); viol = 0
for n in list(range(1, 161)) + [257, 1000]:
    lo = Fr(1, 4 * (n + 1))
    ys = set(y for y in [lo, Fr(1, 8), Fr(1, 2), Fr(1, 3), Fr(1, 16), Fr(3, 16)] if y >= lo)
    grid = 600 if n <= 160 else 300
    for i in range(grid + 1):
        ys.add(lo + (Fr(1, 2) - lo) * Fr(i, grid))
    for j in range(1, n + 1):                      # points where a bad window opens: y = (j +- 1/16)/c
        for c in (n, max(1, n - 1), max(1, n // 2)):
            for s in (-1, 1):
                y = (Fr(j) + Fr(s, 16)) / c
                y = y - (y.numerator // y.denominator)
                if y > Fr(1, 2): y = 1 - y
                if y >= lo: ys.add(y)
    for y in ys:
        # exact goodness test with rationals: ||c y|| >= 1/16
        good = 0
        for c in range(1, n + 1):
            z = c * y; z = z - (z.numerator // z.denominator)
            if min(z, 1 - z) >= Fr(1, 16): good += 1
        yf = float(y)
        # E_n via closed form  2 - (2/n) Re sum e(cy)
        E = sum(4 * math.sin(math.pi * c * yf) ** 2 for c in range(1, n + 1)) / n if n <= 160 else None
        if 4 * good < n: viol += 1
        if good / n < mingood[0]: mingood = (good / n, n, y)
        if E is not None and E < minE[0]: minE = (E, n, y)
        if E is not None and E < c1 - 1e-12: viol += 1
print("  violations = %d ; min good/n = %.4f at n=%d, y=%s ; min E_n = %.4f at n=%d, y=%s" % (viol, mingood[0], mingood[1], mingood[2], minE[0], minE[1], minE[2]))
print("  hand bound (7n-5)/16 >= n/4 for n>=2:", all((7 * n - 5) * 4 >= 16 * n for n in range(2, 10 ** 4)))

print("== B2 Lemma P: constants")
C0 = 2e7
# solve c = C0 ln(c+2) by iteration (monotone), then scan locally
c = 1e8
for _ in range(100): c = C0 * math.log(c + 2)
n1 = int(c) - 3
while not (n1 > C0 * math.log(n1 + 2)): n1 += 1
print("  n1 (least c with p_c<1) =", n1)
expo = c1 ** 2 * C0 / (128 * (4 + c1 / 12))
print("  Bernstein: t^2/(2(4nb+bt/3)) >= ln(n+2) * c1^2 C0 /(128(4+c1/12)) = ln(n+2) * %.3f  (note uses /514 -> %.3f, claims >= 56)" % (expo, c1 ** 2 * C0 / 514))
print("  128*(4+c1/12) = %.3f <= 514: %s" % (128 * (4 + c1 / 12), 128 * (4 + c1 / 12) <= 514))
# failure sum: sum_{n>=n1} (40 pi n/c1 + 4) * 2 (n+2)^-56 + W-term  <= integral bound
logtail = math.log10((40 * math.pi / c1 + 4) * 2 / 54 * 2) - 54 * math.log10(n1)
print("  sum_{n>=n1}(40 pi n/c1+4) 2 (n+2)^-56 <= 10^(%.1f) (<1/8)" % logtail)
print("  Lipschitz/net: 5 pi n^2 * c1/(40 pi n) = c1 n/8: ", abs(5 * math.pi * 7 ** 2 * c1 / (40 * math.pi * 7) - c1 * 7 / 8) < 1e-12,
      "; (1 - 1/4 - 1/8)/(5/4) =", (1 - 0.25 - 0.125) / 1.25, "(= 1/2)")
# size: sum_{c<=x} ln(c+2)/c <= 2 ln^2(x+2)
ok = True; s = 0.0
for x in range(1, 200001):
    s += math.log(x + 2) / x
    if s > 2 * math.log(x + 2) ** 2: ok = False
print("  sum_{c<=x} ln(c+2)/c <= 2 ln^2(x+2) for x<=2e5:", ok, "; ln(2x+2) <= 2 ln(x+2):", all(math.log(2 * x + 2) <= 2 * math.log(x + 2) for x in range(1, 10 ** 5)))
# the union over dyadic x=2^i >= n1 of Chernoff failures e^{-E_i/3}: needs growth of E_i (the note only says E >= n1-1)
i1 = math.ceil(math.log2(n1))
print("  Chernoff at x=2^i: first term exp(-(n1-1)/3) = exp(-%.3e); the series over i has infinitely many terms," % ((n1 - 1) / 3))
print("    so E_i >= n1-1 alone is NOT enough; with E_{i+1}-E_i >= C0*ln(2^i+2)/2 >= %.3e the series is geometric and tiny." % (C0 * math.log(2 ** i1 + 2) / 2))

print("== B3 Proposition B1 (logic), exact rationals, s_k = k^2 and s_k = 2^(k^2)-1 (first blocks), rho_n uniform, c_* = c1")
def blockenergy(theta, s, n):
    y = theta * (1 << s); y = y - (y.numerator // y.denominator); yf = float(y)
    if n <= 4096:
        return sum(4 * math.sin(math.pi * c * yf) ** 2 for c in range(1, n + 1)) / n
    # closed form 2 - (2/n) * sin(pi n y) cos(pi (n+1) y)/sin(pi y), with n*y reduced exactly
    ny = n * y; ny = float(ny - (ny.numerator // ny.denominator)); n1y = (n + 1) * y; n1y = float(n1y - (n1y.numerator // n1y.denominator))
    if yf == 0.0: return 0.0
    sy = math.sin(math.pi * float(y)) if float(y) > 1e-300 else 0.0
    if sy == 0.0: return 0.0
    return 2 - (2 / n) * math.sin(math.pi * ny) * math.cos(math.pi * n1y) / sy
def test_B1(svals, trials, maxlog):
    worst = 9.0; viol = 0
    for _ in range(trials):
        LM = random.randrange(1, maxlog); M = random.randrange(1 << LM, 1 << (LM + 1))
        K = max(k for k in range(len(svals)) if (1 << svals[k]) <= M)
        # adversarial theta: near 1/M, near j/2^{s_k}, near j/(c 2^{s_k}), random
        kind = random.randrange(5)
        if kind == 0: th = Fr(1, M) * Fr(random.randrange(1000, 1200), 1000)
        elif kind == 1:
            k = random.randrange(0, K + 1); th = Fr(random.randrange(1, (1 << svals[k]) + 1), 1 << svals[k]) + Fr(random.randrange(1000, 3000), 1000 * M)
        elif kind == 2:
            k = random.randrange(0, K + 1); th = Fr(random.randrange(1, 1 << (svals[k] + 3)), 1 << (svals[k] + 3)) + Fr(1, M)
        elif kind == 3: th = Fr(random.randrange(1, 10 ** 6), 10 ** 6 + random.randrange(10 ** 6))
        else: th = Fr(1, M)
        fr = th - (th.numerator // th.denominator); nrm = min(fr, 1 - fr)
        if nrm < Fr(1, M): continue
        en = []
        for k in range(K + 1):
            n = (1 << (svals[k + 1] - svals[k])) - 1 if k < K else M // (1 << svals[K])
            en.append(blockenergy(th, svals[k], n))
        mx = max(en); worst = min(worst, mx)
        if mx < c1 - 1e-9: viol += 1
    return worst, viol
sq = [k * k for k in range(0, 9)]
w, v = test_B1(sq, 6000, 60); print("  s_k=k^2, M<2^60: tests 6000, min over tests of max_k block energy = %.4f (>= c1=%.4f), violations %d" % (w, c1, v))
ex = [2 ** (k * k) - 1 for k in range(0, 5)]      # 0,1,15,511,65535
w, v = test_B1(ex, 3000, 600); print("  s_k=2^(k^2)-1, M<2^600: tests 3000, min = %.4f, violations %d" % (w, v))

print("== B4 Proposition B2: the two sums over j, and constants")
print("  4 + 4 pi^2/3 = %.4f (<18);  sqrt2*(2+2pi) = %.4f (<=12);  24/sqrt(2pi) = %.4f (<=10)" % (4 + 4 * math.pi ** 2 / 3, math.sqrt(2) * (2 + 2 * math.pi), 24 / math.sqrt(2 * math.pi)))
def sums(svals, K, h):
    J = range(math.ceil(K / 2), K)
    a2 = 0.0; a1 = 0.0
    for j in J:
        z = Fr(h, 1 << svals[j]); z = float(z - (z.numerator // z.denominator))
        d = abs(e(z) - 1); a2 += d * d; a1 += d
    return a2, a1
m2 = m1 = 0.0
for svals in ([k * k for k in range(0, 16)], [k ** 3 for k in range(0, 12)], [2 * k for k in range(0, 30)], list(range(0, 40))):
    K = len(svals) - 1
    for k in range(0, K):
        q = 1 << (svals[k + 1] - svals[k])
        cs = set([1, q - 1, q // 2, max(1, q // 2 - 1), max(1, q // 3)] + [random.randrange(1, q) for _ in range(40)])
        for c in cs:
            a2, a1 = sums(svals, K, c << svals[k]); m2 = max(m2, a2); m1 = max(m1, a1)
    a2, a1 = sums(svals, K, 1 << svals[K]); m2 = max(m2, a2); m1 = max(m1, a1)
print("  max over tested h of sum_j |e(h 2^-s_j)-1|^2 = %.4f (<18), sum_j |.| = %.4f (<= 2+2pi = %.4f)" % (m2, m1, 2 + 2 * math.pi))
print("  (the last two sequences have ell_k bounded: the bounds 18 and 2+2pi still hold; ell_k -> infinity is only needed for the support condition)")

print("== B5 Theorem 3 of near_converse (Steps 5-6 algebra used by B2)")
bad = 0
for _ in range(200000):
    g = random.uniform(0.01, 0.99); kap = random.uniform(1e-4, min(0.25, (1 - g) / 2 - 1e-6)); c0 = random.uniform(1e-4, 0.5); p = random.uniform(0, 0.2)
    ap = g / (1 - 2 * kap)
    val = (ap * (1 + kap) + kap / 2 + 4 * p) / (1 - c0) - g
    if val > 2 * (6 * kap + c0 + 4 * p) + 1e-12: bad += 1
    if not ((1 - kap) / (1 + kap) > 1 - 2 * kap): bad += 1
    G = math.ceil(math.log(1 / c0) / math.log(1 + kap)) + 1
    if c0 * (1 + kap) ** (G - 1) < 1 - 1e-12: bad += 1
    Lam2 = 2 * G / (kap ** 2 * ap); epsmax = kap ** 2 * ap / (32 * G)
    if (4 * epsmax + 1 / (4 * Lam2)) / (kap ** 2 * ap) > 1 / (4 * G) + 1e-15: bad += 1
print("  random parameter tests 2e5: violations =", bad, "; 1-8pi/51 = %.4f (>=1/2); 1/sqrt(2pi)+1 = %.4f <= sqrt2 (Prop E(2))" % (1 - 8 * math.pi / 51, 1 / math.sqrt(2 * math.pi) + 1))

print("== B6 Theorem B: K(M) and the stated lower bound")
bad = 0
for x in [i / 50 for i in range(0, 5000)] + [10.0 ** j for j in range(2, 300, 7)]:
    # M = 2^x, x = log2 M >= 0
    lhs = math.sqrt(math.log2(x + 1))                   # >= K(M) since 2^{K^2}-1 <= log2 M
    lm2 = x if x > 60 else math.log2(2 ** x + 2)
    rhs = math.sqrt(math.log2(lm2)) + 1
    if lhs > rhs + 1e-12: bad += 1
print("  sqrt(log2(log2 M+1)) + 1 <= sqrt(log2 log2(M+2)) + 2 on the grid: violations =", bad)
for LM in (1, 2, 16, 512, 65536):
    K = max(k for k in range(0, 6) if 2 ** (k * k) - 1 <= LM)
    print("    log2 M = %6d: K(M) = %d, c2/(K+1) = %.5f, stated bound c2/(sqrt(log2 log2(M+2))+2) = %.5f" % (LM, K, c1 / 2 / (K + 1), c1 / 2 / (math.sqrt(math.log2(LM)) + 2) if LM > 1 else c1 / 2 / (math.sqrt(math.log2(math.log2(4))) + 2)))
print("== Corollary AB: (lnln M)^(-3/4) < c2/(2 sqrt(lnln M)) needs lnln M > (2/c2)^4 = %.3e ; and sqrt(log2 log2 M)+2 <= 2 sqrt(lnln M) needs lnln M >= about 6.5" % ((2 / (c1 / 2)) ** 4))
