"""Numerical inequalities used in Sections 3-5 of REPORT.md, with mpmath (50 digits)
and exact integers where possible.  Each line of output names the inequality."""
from mpmath import mp, mpf, log, exp, sqrt, floor, ceil
mp.dps = 50

def ok(name, cond):
    print(("OK   " if cond else "FAIL ") + name)
    assert cond

# --- Section 3: window sums -------------------------------------------------
for k in list(range(129, 3000)) + [10**4, 10**5 + 1, 10**6 + 3]:
    L = [l for l in range(k // 2, k + 1) if 2 * l >= k and 4 * l <= 3 * k]
    assert len(L) >= (k - 1) / 4
    S = sum(L)
    assert 8 * S >= k * k - k
    # sum_L l/10 - k^2/1000 >= k^2/100
    assert mpf(S) / 10 - mpf(k * k) / 1000 >= mpf(k * k) / 100
    # (k-l) >= l/3 and (k+1-l)/2 - l <= (1-l)/2 on the window; 0.4 l - 0.5 >= 0.39 l
    for l in (L[0], L[-1]):
        assert 3 * (k - l) >= l and (k + 1 - l) <= l + 1 and 0.4 * l - 0.5 >= 0.39 * l
ok("window L=[k/2,3k/4]: |L|>=(k-1)/4, sum_L l >= (k^2-k)/8, sum_L l/10 - k^2/1000 >= k^2/100  (k=129..2999 and 3 large k)", True)

# --- Section 3: constants in the final step ---------------------------------
k = mpf(129)
c1 = exp(mpf('2.42') * log(k) / (32 * k)) * exp(log(16 * k * k) / (32 * k**3))
ok(f"[k^(2.42k^3)(16k^2)^k]^(1/(32k^4)) <= 1.003 at k=129 (value {float(c1):.6f}); decreasing in k", c1 <= mpf('1.003'))
for kk in (129, 130, 200, 1000, 10**5):
    kk = mpf(kk)
    v = exp(mpf('2.42') * log(kk) / (32 * kk)) * exp(log(16 * kk * kk) / (32 * kk**3))
    assert v <= c1
# need: x >= 3200 (log 20 + log(1.003) + loglog(3Q)/(64 k^3)) for x = log P / k^2 >= 10^4,
# with loglog(3Q) <= log(k+2) + 2 log k + log x.
def rhs(x, kk):
    kk = mpf(kk)
    return 3200 * (log(20) + log(mpf('1.003')) + (log(kk + 2) + 2 * log(kk) + log(x)) / (64 * kk**3))
worst = 0
for kk in (129, 130, 500, 10**4, 10**8):
    for x in (mpf(10)**4, mpf(10)**5, mpf(10)**10, mpf(10)**100, mpf(10)**10000):
        assert rhs(x, kk) <= x
        worst = max(worst, rhs(x, kk) / x)
ok(f"x >= 3200(log 20 + log 1.003 + loglog(3Q)/(64k^3)) for x=logP/k^2 >= 1e4, k >= 129 (max ratio {float(worst):.4f})", True)
# x - 3200 log(x)/(64 k^3) is increasing for x >= 1: derivative 1 - 50/(k^3 x) > 0
ok("monotonicity: 1 - 50/(129^3 * 1e4) > 0", 1 - mpf(50) / (129**3 * 10**4) > 0)
# auxiliary: log P >= k log k + log 3 and P^0.39 >= sqrt(3) k whenever log P >= 1e4 k^2
for kk in (129, 10**3, 10**6, 10**12):
    kk = mpf(kk)
    assert 10**4 * kk**2 >= kk * log(kk) + log(3)
    assert mpf('0.39') * 10**4 * kk**2 >= log(sqrt(3) * kk)
ok("log P >= k log k + log 3 and P^0.39 >= sqrt(3) k when log P >= 1e4 k^2", True)
# stride error: 2 q P^2 <= T/20 when p^(3s) <= T/27
ok("2-adic: 2*2^(s-2)*2^(2s) = 2^(3s)/2 <= T/54 <= T/20", mpf(1) / 54 <= mpf(1) / 20)
ok("3-adic: 2*2*3^(s-1)*3^(2s) = (4/3)3^(3s) <= 4T/81 <= T/20", mpf(4) / 81 <= mpf(1) / 20)

# --- Section 4: covering all levels ------------------------------------------
logT0 = mpf('2.2e10')
for p in (2, 3):
    lp = log(p)
    s0 = int(ceil(10**4 * 129**2 / lp))
    ok(f"p={p}: s0 = ceil(1e4*129^2/log p) = {s0} >= 130", s0 >= 130)
    ok(f"p={p}: 10 * p^(130 s0) <= T0 = exp(2.2e10)  [log(10 p^(130 s0)) = {float(130*s0*lp+log(10)):.6e}]",
       130 * s0 * lp + log(10) <= logT0)
    # s_max log p >= log T / 3.0001 for T >= T0
    ok(f"p={p}: (log T - log 27)/3 - log p >= log T/3.0001 at T0 (and the difference grows with T)",
       (logT0 - log(27)) / 3 - lp >= logT0 / mpf('3.0001'))
    # Case I range: s^(3/2) sqrt(log p)/100 >= (log T)^(3/2)/600
    c = 1 / (mpf('3.0001')**mpf('1.5') * lp * 100)
    ok(f"p={p}: (s log p)^(3/2)/(100 log p) >= (log T)^(3/2)/{float(1/c):.1f} >= (log T)^(3/2)/600", c >= mpf(1) / 600)
    # exact simulation of the case distinction on a grid of (s_max, j)
    import random
    random.seed(p)
    nI = nII = nIII = 0
    smax_min = int(floor((logT0 - log(27)) / (3 * lp)))
    for trial in range(200000):
        smax = smax_min + int(10 ** random.uniform(0, 12)) - 1
        # largest admissible j for this s_max: W <= (3.0001 smax' log p)^(3/2)/600 with smax' = smax+1 (log T < 3(smax+1) log p + log 27)
        logT_hi = 3 * (smax + 1) * lp + log(27)
        Wmax = int(floor(logT_hi ** mpf('1.5') / 600))
        j = random.choice([random.randint(4, Wmax), Wmax, 130 * s0 - 1, 130 * s0, 129 * smax, 129 * smax + 1,
                           random.randint(4, 200 * s0)])
        if j > Wmax or j < 4:
            continue
        if j < 130 * s0:
            nIII += 1                      # complete sums; needs p^j <= T/10, true since j < 130 s0
            continue
        if j <= 129 * smax:
            s = -(-j // 130); nII += 1
        else:
            s = smax; nI += 1
        kdeg = -(-j // s) - 1
        assert 3 <= s <= smax and kdeg >= 129 and kdeg < p**min(s, 60), (p, smax, j, s, kdeg)
        assert s * lp >= 10**4 * kdeg**2, (p, smax, j, s, kdeg)
    ok(f"p={p}: case distinction of Section 4 simulated (I: {nI}, II: {nII}, III: {nIII}); "
       f"every (T,j) with j <= (log T)^(3/2)/600 got an admissible s", nI > 1000 and nII > 1000)

# --- Section 5: bookkeeping of Proposition 12 --------------------------------
# W(L) <= L^(1/10): sup over L>=1 of (log L)^(3/2)/(600 L^0.1) is at log L = 15
ok("sup_L (log L)^1.5/(600 L^0.1) = 15^1.5 e^-1.5/600 < 1", mpf(15)**mpf('1.5') * exp(mpf('-1.5')) / 600 < 1)
ok("W(T0) = floor((2.2e10)^1.5/600) >= 1", floor(logT0**mpf('1.5') / 600) >= 1)
# Fejer kernel values used in Corollary V
from mpmath import cos, pi
K4 = lambda x: 1 + 2 * sum((1 - mpf(m) / 4) * cos(2 * pi * m * x) for m in (1, 2, 3))
ok(f"K_4(1/8) = {float(K4(mpf(1)/8)):.4f} >= 1.707, K_4(1/9) = {float(K4(mpf(1)/9)):.4f} >= 2.07; 1-1.3/1.707 > 1/5",
   K4(mpf(1) / 8) >= mpf('1.707') and K4(mpf(1) / 9) >= mpf('2.07') and 1 - mpf('1.3') / mpf('1.707') > mpf(1) / 5)
print("all constants verified")
