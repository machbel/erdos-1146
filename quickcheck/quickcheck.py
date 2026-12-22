#!/usr/bin/env python3
"""quickcheck.py - small self-contained verifier for lambda(2^K, 1) (Erdos problem #1146).

Pure Python, standard library only (json, fractions, time, sys, os).  No floating point is used in
any step of a proof: every bound is computed with Python integers (exact, arbitrary precision) and
every rounding is directed to the safe side.  Floats appear only when numbers are printed.

    T_M = {2^a 3^b <= M},  M = 2^K,   f_h(theta) = 4 sin^2(pi h theta),
    lambda(M,1) = max_mu min_{1/M <= theta <= 1/2} sum_h mu(h) f_h(theta)
                = min_nu max_{h in T_M} int f_h dnu .

What is checked (see README.md for the error analysis):
  [UB]  upper bound: for the stored measure nu (atoms p/q with weights),
            lambda(2^K,1) <= max_{h in T_M} sum_j nu_j f_h(p_j/q_j) / sum_j nu_j   <=  U_claim.
  [LB]  lower bound: for the stored measure mu on T_M and the stored number L,
            sum_h mu_h f_h(theta) >= L * sum_h mu_h   for EVERY real theta in [2^-K, 1/2],
        by a complete branch and bound over dyadic intervals.

usage:  python quickcheck.py                 all default checks; exit code 0 iff every check passes
        python quickcheck.py --list          list the checks
        python quickcheck.py --only ub40,lb40fast
        python quickcheck.py --jobs 2        branch and bound in 2 processes (octaves are independent)
        python quickcheck.py --ub FILE K CLAIM     check the upper bound CLAIM with the measure 'nu' of FILE
        python quickcheck.py --lb FILE [L]         check a lower-bound certificate file (L: override)
"""
import sys, os, json, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------------------------------
# 1.  Rigorous enclosures of pi, cos, and f(r) = 4 sin^2(pi r) at rational r   (integers only)
# ----------------------------------------------------------------------------------------------
Q = 128                       # working precision of the enclosures: integers scaled by 2^Q
ONE = 1 << Q
NT = 26                       # number of Taylor terms of cos (even)


def _atan_inv(x, n):
    """(lo, hi), exact Fractions, with lo <= arctan(1/x) <= hi  (x >= 2 integer).
    arctan(1/x) = sum_k (-1)^k / ((2k+1) x^(2k+1)) is alternating with decreasing terms, so consecutive
    partial sums bracket it."""
    s = Fraction(0)
    for k in range(2 * n):                     # an even number of terms: s is a lower bound
        s += Fraction((-1) ** k, (2 * k + 1) * x ** (2 * k + 1))
    return s, s + Fraction(1, (4 * n + 1) * x ** (4 * n + 1))


def _pi_bounds():
    """integers PI_LO <= 2^Q pi <= PI_HI  (Machin: pi = 16 arctan(1/5) - 4 arctan(1/239))"""
    a_lo, a_hi = _atan_inv(5, 60)
    b_lo, b_hi = _atan_inv(239, 20)
    lo = 16 * a_lo - 4 * b_hi
    hi = 16 * a_hi - 4 * b_lo
    plo = (lo.numerator << Q) // lo.denominator
    phi = -((-hi.numerator << Q) // hi.denominator)
    assert Fraction(314159265358979, 10 ** 14) < lo <= hi < Fraction(314159265358980, 10 ** 14)
    assert 0 <= phi - plo <= 4                 # the enclosure is tight to a few units of 2^-Q
    return plo, phi


PI_LO, PI_HI = _pi_bounds()


def cos_series(X):
    """X integer, x = X / 2^Q with 0 <= x <= 1.6.  Returns integers (lo, hi) with lo <= 2^Q cos(x) <= hi.
    u_k = x^(2k)/(2k)! satisfies u_(k+1)/u_k = x^2/((2k+1)(2k+2)) < 1 for k >= 1, so the Taylor series is
    alternating with decreasing terms from k = 1 on: a partial sum that ends with a positive (negative)
    term is an upper (lower) bound.  tl <= 2^Q u_k <= th is kept by induction (floor / ceiling)."""
    assert 0 <= X <= (8 * ONE) // 5
    X2 = X * X
    tl = th = ONE
    slo = shi = ONE
    for k in range(1, NT + 1):
        den = ((2 * k - 1) * (2 * k)) << (2 * Q)
        tl = (tl * X2) // den
        th = -((-th * X2) // den)
        if k & 1:
            shi -= tl
            slo -= th
        else:
            shi += th
            slo += tl
    k = NT + 1                                  # one more (negative) term for the lower bound
    th = -((-th * X2) // (((2 * k - 1) * (2 * k)) << (2 * Q)))
    return slo - th, shi


def cos2pi_bounds(a, b):
    """integers (lo, hi) with lo <= 2^Q cos(2 pi a/b) <= hi, for integers 0 <= a/b <= 1/4."""
    assert b > 0 and 0 <= 4 * a <= b
    t_lo = (2 * PI_LO * a) // b                 # t_lo <= 2^Q * 2 pi a/b <= t_hi
    t_hi = -((-2 * PI_HI * a) // b)
    # cos is decreasing on [0, pi] and t_hi/2^Q <= pi/2 + 2^-100 < 1.6
    return cos_series(t_hi)[0], cos_series(t_lo)[1]


_fcache = {}


def f_bounds(n, q):
    """integers (lo, hi) with lo <= 2^Q * 4 sin^2(pi n/q) <= hi, for any integers n, q > 0.
    4 sin^2(pi r) = 2 - 2 cos(2 pi r);  r -> r mod 1;  r -> 1 - r;  cos(2 pi r) = -cos(2 pi (1/2 - r))."""
    n %= q
    if 2 * n > q:
        n = q - n                               # now 0 <= n/q <= 1/2
    key = (n, q)
    r = _fcache.get(key)
    if r is None:
        if 4 * n <= q:
            cl, ch = cos2pi_bounds(n, q)
        else:
            l, h = cos2pi_bounds(q - 2 * n, 2 * q)
            cl, ch = -h, -l
        r = (2 * ONE - 2 * ch, 2 * ONE - 2 * cl)
        _fcache[key] = r
    return r


def smooth_numbers(K):
    """T_M = {(h, a, b): h = 2^a 3^b <= 2^K}, sorted by h"""
    M = 1 << K
    out = []
    p3 = 1
    b = 0
    while p3 <= M:
        h = p3
        a = 0
        while h <= M:
            out.append((h, a, b))
            h *= 2
            a += 1
        p3 *= 3
        b += 1
    return sorted(out)


def to_fraction(x):
    """exact value of a JSON number: int -> itself, float -> the binary float exactly, str -> decimal/ratio"""
    if isinstance(x, bool):
        raise ValueError('boolean weight')
    if isinstance(x, (int, float, str, Fraction)):
        return Fraction(x)
    raise ValueError(f'bad number {x!r}')


def int_weights(ws):
    """exact rationals -> non-negative integers with the same ratios (common denominator)"""
    den = 1
    for w in ws:
        den = den * w.denominator // _gcd(den, w.denominator)
    return [w.numerator * (den // w.denominator) for w in ws]


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def dec(fr, digits=9, up=False):
    """decimal string of a Fraction rounded DOWN (or up)"""
    s = 10 ** digits
    v = -((-fr.numerator * s) // fr.denominator) if up else (fr.numerator * s) // fr.denominator
    return f"{v // s}.{v % s:0{digits}d}"


# ----------------------------------------------------------------------------------------------
# 2.  Upper bound
# ----------------------------------------------------------------------------------------------
def check_upper(K, atoms, claim, log=print):
    """atoms: list of (p, q, weight).  Proves  max_{h in T_M} sum_j w_j f_h(p_j/q_j) <= claim * sum_j w_j
    (which implies lambda(2^K, 1) <= claim).  Returns (ok, lower and upper enclosure of U as Fractions)."""
    M = 1 << K
    ps = []
    ws = []
    for p, q, w in atoms:
        p = int(p); q = int(q); w = to_fraction(w)
        if w < 0 or q <= 0:
            log('   FAIL: negative weight or bad denominator'); return False, None, None
        if w == 0:
            continue
        if not (p * M >= q and 2 * p <= q):                  # 2^-K <= p/q <= 1/2
            log(f'   FAIL: atom {p}/{q} outside [2^-K, 1/2]'); return False, None, None
        ps.append((p, q)); ws.append(w)
    if not ws:
        log('   FAIL: empty measure'); return False, None, None
    W = int_weights(ws)
    tot = sum(W)
    T = smooth_numbers(K)
    best_hi = -1; best_lo = -1; arg = None
    for h, a, b in T:
        shi = 0; slo = 0
        for (p, q), w in zip(ps, W):
            lo, hi = f_bounds(h * p, q)                     # exact residue h p mod q inside f_bounds
            shi += w * hi; slo += w * lo
        if shi > best_hi:
            best_hi = shi; arg = (a, b)
        if slo > best_lo:
            best_lo = slo
    U_hi = Fraction(best_hi, tot << Q)
    U_lo = Fraction(best_lo, tot << Q)
    ok = U_hi <= claim
    log(f"   |T_M| = {len(T)}, atoms = {len(ps)}, distinct sine arguments = {len(_fcache)}")
    log(f"   U(nu) in [{dec(U_lo, 12)}, {dec(U_hi, 12, up=True)}]   (maximum at h = 2^{arg[0]} 3^{arg[1]})")
    log(f"   claim  lambda(2^{K},1) <= {dec(claim, 6, up=True)} : {'PROVED' if ok else 'NOT PROVED'}")
    return ok, U_lo, U_hi


# ----------------------------------------------------------------------------------------------
# 3.  Lower bound: branch and bound with integer arithmetic
# ----------------------------------------------------------------------------------------------
P = 40                        # values of f are integers scaled by 2^P, rounded to the safe side
B = 16                        # table of f and f' at the points k / 2^B
NB = 1 << B
_tables = None


def tables():
    """Integer tables for f(x) = 4 sin^2(pi x) = 2 - 2 cos(2 pi x),  f'(x) = 4 pi sin(2 pi x),  k = 0 .. 2^B:
         FL[k] <= 2^P f(k/2^B)
         |GA[k] - 2^P f'(k/2^B)| <= 2
         FM[k] <= 2^P min{f(x): k/2^B <= x <= (k+1)/2^B}        (f is monotone on each cell)
         FQ[k] = FL[k] - ceil(|GA[k]| / 2^(B+1)) - QD - 1       (constant term of the quadratic minorant)
         A >= 2^P * 4 pi^2,   QD >= A / 2^(2B+2)."""
    global _tables
    if _tables is not None:
        return _tables
    q4 = NB // 4
    c = [cos2pi_bounds(k, NB) for k in range(q4 + 1)]           # first quadrant, enclosures at scale 2^Q

    def cosb(k):                                                # enclosure of cos(2 pi k / 2^B), any integer k
        k %= NB
        if k > NB // 2:
            k = NB - k
        if k <= q4:
            return c[k]
        l, h = c[NB // 2 - k]
        return -h, -l
    FL = []; GA = []
    sh = 2 * Q - P
    for k in range(NB + 1):
        cl, ch = cosb(k)
        FL.append((2 * ONE - 2 * ch) >> (Q - P))                # floor of a lower bound
        sl, su = cosb(k - q4)                                   # sin(2 pi x) = cos(2 pi (x - 1/4))
        if sl >= 0:
            glo = 4 * PI_LO * sl; ghi = 4 * PI_HI * su
        elif su <= 0:
            glo = 4 * PI_HI * sl; ghi = 4 * PI_LO * su
        else:
            glo = 4 * PI_HI * sl; ghi = 4 * PI_HI * su
        glo >>= sh
        ghi = -((-ghi) >> sh)
        assert 0 <= ghi - glo <= 2
        GA.append(glo)                                          # true value in [glo, glo + 2]
    A = -((-4 * PI_HI * PI_HI) >> sh)
    QD = (A >> (2 * B + 2)) + 1
    assert FL[0] == 0 and FL[NB] == 0 and abs(FL[NB // 2] - (4 << P)) <= 1 and min(FL) >= 0
    FM = [min(FL[k], FL[k + 1]) for k in range(NB)] + [0]
    FQ = [FL[k] - ((abs(GA[k]) >> (B + 1)) + 1) - QD - 1 for k in range(NB + 1)]
    _tables = (FL, GA, A, FM, FQ)
    return _tables


def check_lower(K, mu, L, s=4, eps_bits=8, mid_bits=3, log=print, max_nodes=None, octaves=None):
    """mu: list of (a, b, weight) (weight: exact rational), L: Fraction.
    Proves   G(theta) := sum_h w_h f_h(theta) >= L * sum_h w_h   for all real theta in [2^-K, 1/2]
    (h = 2^a 3^b <= 2^K), hence lambda(2^K, 1) >= L.  Returns (ok, nodes).
    octaves: None = all of j = 1 .. K-1 (the complete proof); a list of j = only these octaves (used by
    --jobs, where the parent process checks that every octave was done, and by the tests).

    Cover: [2^-K, 1/2] is the union of the octaves O_j = [2^-(j+1), 2^-j], j = 1 .. K-1; O_j is the union of
    the 2^s root intervals [n/2^d0, (n+1)/2^d0], 2^s <= n < 2^(s+1), d0 = j+1+s.  A node I = [n/2^d,(n+1)/2^d]
    is closed if a rigorous lower bound of min_I G is >= L sum w; otherwise it is split into its two halves.
    The run fails if a node of depth K+24 is still open.

    Bound on a node.  W = 2^-d, m = midpoint of I, theta = m + W t with |t| <= 1/2.  For a term h: arc length
    l = h W = h/2^d, and h theta = (integer) + y + l t with y = (h (2n+1) mod 2^(d+1)) / 2^(d+1) (exact).
      (i)   l >= 1:  f_h >= 0.
      (ii)  2^-mid_bits < l < 1:  y0 = (h n mod 2^d)/2^d;  if y0 + l <= 1 the arc [y0, y0 + l] lies in [0, 1],
            where f is unimodal, so min_I f_h = min(f(y0), f(y0 + l)) >= min(FM[cell of y0], FM[cell of y0+l]);
            otherwise 0.
      (iii) l <= 2^-mid_bits:  for every real x and c:  f(x) >= f(c) + f'(c)(x-c) - 4 pi^2 (x-c)^2  (|f''| <= 8 pi^2).
            Take c = k/2^B the table point nearest to y, delta = y - c (|delta| <= 2^-(B+1)), x - c = delta + l t:
              2^P f_h >= FL[k] + GA[k](delta + l t) - 2|x-c| - A (delta + l t)^2
                      >= FQ[k] - A l / 2^(B+1)  +  GA[k] l t  -  A l^2 t^2 ,
            using |x-c| <= 1/2, |GA[k] delta| <= |GA[k]|/2^(B+1), A delta^2 <= QD, 2 A |delta| l |t| <= A l/2^(B+1).
            The weighted sum over such terms is a concave quadratic V + G t - C t^2 (integers, V and G rounded
            down, C rounded up; rounding G down by < 1 costs < 1/2, charged to V).
            Terms with l <= 2^-eps_bits are expanded once and for all; their sum (V, G, C) is handed to the two
            children, re-centred by t = +-1/4 + t'/2 (a polynomial identity) and rounded to the safe side.
      min over |t| <= 1/2 of V + G t - C t^2 is V - |G|/2 - C/4 (concave: minimum at an end point).
    """
    FL, GA, A, FM, FQ = tables()
    assert 1 <= mid_bits <= eps_bits and s >= 1
    M = 1 << K
    terms = []
    for a, b, w in mu:
        w = to_fraction(w)
        h = (1 << int(a)) * 3 ** int(b)
        if w < 0 or int(a) < 0 or int(b) < 0 or h > M:
            log('   FAIL: bad term in mu'); return False, 0
        if w > 0:
            terms.append((h, w))
    terms.sort()
    if not terms or len({h for h, w in terms}) != len(terms):
        log('   FAIL: empty measure or repeated h'); return False, 0
    H = [h for h, w in terms]
    Wt = int_weights([w for h, w in terms])
    WH = [w * h for w, h in zip(Wt, H)]
    tot = sum(Wt)
    nt = len(H)
    S1 = [0]; S2 = [0]                        # prefix sums of  w A h  and  w A h^2
    for w, h in zip(Wt, H):
        S1.append(S1[-1] + w * A * h)
        S2.append(S2[-1] + w * A * h * h)
    Lt4 = 4 * (-((-L.numerator * tot << P) // L.denominator))          # 4 * ceil(2^P L tot)
    dmax = K + 24
    B1 = B + 1

    def quad(i, lim, n2, d):
        """sum over the terms i, i+1, ... with h <= lim of  w FQ[k]  and of  w h GA[k]   (k: see (iii))"""
        v = g = 0
        mask = (2 << d) - 1
        if d + 1 >= B:
            sh = d + 1 - B
            half = (1 << sh) >> 1
            while i < nt:
                h = H[i]
                if h > lim:
                    break
                k = (((h * n2) & mask) + half) >> sh
                v += Wt[i] * FQ[k]
                g += WH[i] * GA[k]
                i += 1
        else:                                  # shallow node: y is a table point
            up = B - d - 1
            while i < nt:
                h = H[i]
                if h > lim:
                    break
                k = ((h * n2) & mask) << up
                v += Wt[i] * FQ[k]
                g += WH[i] * GA[k]
                i += 1
        return i, v, g

    nodes = 0
    deepest = 0
    t0 = time.time()
    full = octaves is None
    if full:
        octaves = range(K - 1, 0, -1)
    for j in octaves:
        assert 1 <= j <= K - 1
        d0 = j + 1 + s
        for root in range(1 << s, 2 << s):
            stack = [(root, d0, 0, 0, 0, 0)]
            while stack:
                n, d, i0, V, G, C = stack.pop()
                nodes += 1
                two_d = 1 << d
                n2 = 2 * n + 1
                dd = 2 * d
                dB = d + B1
                # ---- (iii) terms with arc <= 2^-eps_bits: added for good to the inherited quadratic
                i1, v, g = quad(i0, two_d >> eps_bits, n2, d)
                if i1 > i0:
                    V += v - ((S1[i1] - S1[i0]) >> dB) - 2
                    G += g >> d
                    C -= (S2[i0] - S2[i1]) >> dd                     # + ceil((S2[i1] - S2[i0]) / 4^d)
                    i0 = i1
                # ---- (iii) terms with 2^-eps_bits < arc <= 2^-mid_bits
                i, v, g = quad(i0, two_d >> mid_bits, n2, d)
                Vt = V + v - ((S1[i] - S1[i0]) >> dB) - 2
                Gt = G + (g >> d)
                Ct = C - ((S2[i0] - S2[i]) >> dd)
                # ---- (ii) and (i)
                mask = two_d - 1
                Ep = 0
                if d >= B:
                    sh = d - B
                    while i < nt:
                        h = H[i]
                        if h >= two_d:
                            break
                        y0 = (h * n) & mask
                        y1 = y0 + h
                        if y1 <= two_d:                 # the arc does not wrap: endpoint bound
                            v0 = FM[y0 >> sh]
                            v1 = FM[y1 >> sh]
                            Ep += Wt[i] * (v0 if v0 < v1 else v1)
                        i += 1
                else:
                    up = B - d
                    while i < nt:
                        h = H[i]
                        if h >= two_d:
                            break
                        y0 = (h * n) & mask
                        y1 = y0 + h
                        if y1 <= two_d:
                            v0 = FL[y0 << up]           # table points: exact arguments
                            v1 = FL[y1 << up]
                            Ep += Wt[i] * (v0 if v0 < v1 else v1)
                        i += 1
                if 4 * (Vt + Ep) - 2 * (Gt if Gt >= 0 else -Gt) - Ct >= Lt4:
                    continue                            # closed
                if d >= dmax:
                    log(f"   FAIL: open node at depth {d}: theta in [{n}/2^{d}, {n + 1}/2^{d}] "
                        f"(about {n / two_d:.6e}); bound "
                        f"{(4 * (Vt + Ep) - 2 * abs(Gt) - Ct) / (4.0 * tot * 2 ** P):.6f} < L = {float(L):.6f}")
                    return False, nodes
                if max_nodes is not None and nodes > max_nodes:
                    log(f"   FAIL: node budget {max_nodes} exhausted"); return False, nodes
                if d > deepest:
                    deepest = d
                # ---- children: t = +-1/4 + t'/2;  V' rounded down (and -1 for the rounding of G'), C' rounded up
                C4 = -((-C) >> 2)
                stack.append((2 * n + 1, d + 1, i0, ((16 * V + 4 * G - C) >> 4) - 1, (2 * G - C) >> 2, C4))
                stack.append((2 * n, d + 1, i0, ((16 * V - 4 * G - C) >> 4) - 1, (2 * G + C) >> 2, C4))
        if full and (j % 8 == 0 or j == 1):
            log(f"      octaves {j}..{K - 1} done: {nodes} nodes, {time.time() - t0:.0f} s")
    if full:
        log(f"   support of mu = {nt} terms, {nodes} nodes, deepest split at depth {deepest}")
        log(f"   claim  lambda(2^{K},1) >= {dec(L, 6)} : PROVED")
    return True, nodes


# ----------------------------------------------------------------------------------------------
# 4.  The checks
# ----------------------------------------------------------------------------------------------
def load(name):
    with open(name if os.path.isabs(name) or os.path.exists(name) else os.path.join(HERE, name)) as fh:
        return json.load(fh)


def _octave_job(args):
    """worker of --jobs: one octave of the branch and bound"""
    K, mu, L, s, eps_bits, j = args
    msgs = []
    ok, nodes = check_lower(K, mu, L, s=s, eps_bits=eps_bits, log=msgs.append, octaves=[j])
    return j, ok, nodes, msgs


def lower(K, mu, L, s=4, eps_bits=8, jobs=1, log=print):
    """check_lower on all octaves, in one process (jobs = 1) or octave by octave in `jobs` processes"""
    if jobs <= 1:
        return check_lower(K, mu, L, s=s, eps_bits=eps_bits, log=log)[0]
    import multiprocessing
    done = {}
    with multiprocessing.Pool(jobs) as pool:
        for j, ok, nodes, msgs in pool.imap_unordered(_octave_job, [(K, mu, L, s, eps_bits, j) for j in range(1, K)]):
            for m in msgs:
                log(m)
            if not ok:
                pool.terminate()
                return False
            done[j] = nodes
    if sorted(done) != list(range(1, K)):               # every octave j = 1 .. K-1 exactly once
        log('   FAIL: missing octaves'); return False
    log(f"   {sum(done.values())} nodes in {jobs} processes; all octaves j = 1 .. {K - 1} closed")
    log(f"   claim  lambda(2^{K},1) >= {dec(L, 6)} : PROVED")
    return True


def run_ub(name, K, claim, log=print):
    c = load(name)
    if c['K'] != K:
        log('   FAIL: wrong K'); return False
    return check_upper(K, c['nu'], Fraction(claim), log)[0]


def run_lb(name, K=None, L=None, jobs=1, log=print):
    """the certificate file gives K, the measure ('mu' or 'mu_cert': [a, b, weight] for h = 2^a 3^b) and L;
    optional fields: 's' (2^s roots per octave) and 'eps_bits' change the amount of work, not the claim."""
    c = load(name)
    if K is not None and c['K'] != K:
        log('   FAIL: wrong K'); return False
    mu = c['mu'] if 'mu' in c else c['mu_cert']
    L = to_fraction(c['L']) if L is None else Fraction(L)
    return lower(c['K'], mu, L, s=int(c.get('s', 4)), eps_bits=int(c.get('eps_bits', 8)), jobs=jobs, log=log)


CHECKS = [
    # name, run by default, description, function(log, jobs)
    ('ub40', True, 'lambda(2^40,1) <= 0.8252   [nu_K40.json: the dual measure nu of the published K = 40 certificate]',
     lambda log, jobs: run_ub('nu_K40.json', 40, '0.8252', log)),
    ('lb40', True, 'lambda(2^40,1) >= 0.6781   [lb_K40_L6781.json: a measure with a small tree, NOT the published 0.8088]',
     lambda log, jobs: run_lb('lb_K40_L6781.json', 40, None, jobs, log)),
    ('lb40fast', False, 'lambda(2^40,1) >= 0.6469   [lb_K40_L6469.json: a smaller tree, about half the time of lb40]',
     lambda log, jobs: run_lb('lb_K40_L6469.json', 40, None, jobs, log)),
    ('ub12', True, 'lambda(2^12,1) <= 1.1528   [cert_K12.json]',
     lambda log, jobs: run_ub('cert_K12.json', 12, '1.1528', log)),
    ('lb12', True, 'lambda(2^12,1) >= 1.1493   [cert_K12.json]',
     lambda log, jobs: run_lb('cert_K12.json', 12, '1.1493', jobs, log)),
    ('ub16', True, 'lambda(2^16,1) <= 1.0511   [cert_K16.json]',
     lambda log, jobs: run_ub('cert_K16.json', 16, '1.0511', log)),
    ('lb16', True, 'lambda(2^16,1) >= 1.0478   [cert_K16.json]',
     lambda log, jobs: run_lb('cert_K16.json', 16, '1.0478', jobs, log)),
    ('ub24', True, 'lambda(2^24,1) <= 0.9262   [cert_K24.json]',
     lambda log, jobs: run_ub('cert_K24.json', 24, '0.9262', log)),
    ('lb24', True, 'lambda(2^24,1) >= 0.9233   [cert_K24.json]',
     lambda log, jobs: run_lb('cert_K24.json', 24, '0.9233', jobs, log)),
]


def main(argv):
    def log(s):
        print(s, flush=True)
    argv = list(argv)
    jobs = 1
    if '--jobs' in argv:
        i = argv.index('--jobs')
        jobs = int(argv[i + 1])
        del argv[i:i + 2]
    if '--list' in argv:
        for n, dflt, d, _ in CHECKS:
            print(f"{n:9s} {'default ' if dflt else 'optional'}  {d}")
        return 0
    if '--ub' in argv or '--lb' in argv:
        t0 = time.time()
        try:
            if '--ub' in argv:
                i = argv.index('--ub')
                ok = run_ub(argv[i + 1], int(argv[i + 2]), argv[i + 3], log)
            else:
                i = argv.index('--lb')
                ok = run_lb(argv[i + 1], None, argv[i + 2] if len(argv) > i + 2 else None, jobs, log)
        except Exception as e:
            print(f"   FAIL: {type(e).__name__}: {e}")
            ok = False
        print(f"{'PASS' if ok else 'FAIL'}  ({time.time() - t0:.1f} s)")
        return 0 if ok else 1
    names = [n for n, dflt, _, _ in CHECKS if dflt]
    if '--only' in argv:
        names = argv[argv.index('--only') + 1].split(',')
        unknown = set(names) - {c[0] for c in CHECKS}
        if unknown:
            print('unknown check(s):', ', '.join(sorted(unknown))); return 2
    elif argv:
        print(__doc__); return 2
    t00 = time.time()
    print(f"quickcheck for lambda(2^K,1), Erdos problem #1146 - Python {sys.version.split()[0]}, integer arithmetic only")
    t0 = time.time()
    tables()
    print(f"tables of f, f' at k/2^{B} from rigorous enclosures (pi, Taylor series): {time.time() - t0:.1f} s")
    res = []
    for name, dflt, desc, fn in CHECKS:
        if name not in names:
            continue
        print(f"\n[{name}] {desc}")
        t0 = time.time()
        try:
            ok = bool(fn(log, jobs))
        except Exception as e:                         # a malformed certificate is a failure, not a crash
            print(f"   FAIL: {type(e).__name__}: {e}")
            ok = False
        dt = time.time() - t0
        print(f"   -> {'PASS' if ok else 'FAIL'}  ({dt:.1f} s)")
        res.append((name, desc, ok, dt))
    print("\n================ summary ================")
    for name, desc, ok, dt in res:
        print(f"{'PASS' if ok else 'FAIL'}  {name:8s} {dt:7.1f} s   {desc}")
    allok = len(res) == len(names) and all(r[2] for r in res)
    print(f"total time {time.time() - t00:.1f} s")
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
