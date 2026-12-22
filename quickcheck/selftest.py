#!/usr/bin/env python3
"""selftest.py - tests OF the verifier quickcheck.py (not part of any proof; floats are used here).

  1. enclosures of 4 sin^2(pi n/q) against math.sin; width of the enclosures;
  2. tables FL, GA against math.sin / math.cos;
  3. soundness and tightness of the branch and bound on random measures (K = 8, 10, 12): the minimum m* of
     F_mu on [2^-K, 1/2] is located by dense sampling and local refinement (floats); the verifier must
     REJECT L = m* + 1e-6 (a certificate there would be a false theorem) and should ACCEPT L = m* - 2e-3;
  4. negative tests on the shipped certificates: each perturbed certificate must be REJECTED
       - lb12 with L raised by 0.004 (above the upper bound 1.1528);
       - lb12 with the weight of one h moved to another h;
       - lb40fast with L raised by 0.05 and by 0.01; without its heaviest term; without the terms 2^a, a >= 30;
       - ub40 with the claim lowered to 0.8251;  ub40 with one heavy atom of nu removed;
       - ub12 with an atom moved outside [2^-K, 1/2].

  5. point values of F_mu for the two K = 40 lower-bound measures at about 2.4e4 points (must be >= L).

usage: python selftest.py [--quick]      (--quick skips the K = 40 negative tests of the lower bound)
exit code 0 iff every test behaves as expected."""
import sys, math, random, json, copy, time
from fractions import Fraction
import quickcheck as qc

quiet = lambda s: None
fails = []


def expect(name, cond, info=''):
    print(f"{'ok  ' if cond else 'BAD '} {name} {info}", flush=True)
    if not cond:
        fails.append(name)


def F(terms, th):
    return sum(w * 4.0 * math.sin(math.pi * ((h * th) % 1.0)) ** 2 for h, w in terms)


def sampled_min(K, terms):
    """approximate minimiser of F on [2^-K, 1/2]: grid of step 2^-(K+6), then ternary search around the best"""
    lo = 2.0 ** -K
    n = 1 << (K + 5)
    step = (0.5 - lo) / n
    vals = [(F(terms, lo + i * step), i) for i in range(n + 1)]
    vals.sort()
    best = (9.0, 0.0)
    for v, i in vals[:40]:
        a = max(lo, lo + (i - 1) * step); b = min(0.5, lo + (i + 1) * step)
        for _ in range(60):
            m1 = a + (b - a) / 3; m2 = b - (b - a) / 3
            if F(terms, m1) < F(terms, m2):
                b = m2
            else:
                a = m1
        x = (a + b) / 2
        for y in (x, a, b, lo, 0.5):
            if lo <= y <= 0.5:
                best = min(best, (F(terms, y), y))
    return best


def main():
    t00 = time.time()
    rng = random.Random(12345)
    # ---- 1. enclosures
    worst = 0.0; width = 0
    for _ in range(3000):
        q = rng.choice([2 ** rng.randrange(1, 50), 3 ** rng.randrange(1, 30), rng.randrange(1, 10 ** 12)])
        n = rng.randrange(0, 4 * q)
        lo, hi = qc.f_bounds(n, q)
        width = max(width, hi - lo)
        x = 4.0 * math.sin(math.pi * ((n % q) / q)) ** 2
        worst = max(worst, abs(lo / qc.ONE - x), abs(hi / qc.ONE - x))
        if lo > hi:
            worst = 9.0
    expect('enclosure of 4 sin^2(pi n/q) agrees with math.sin', worst < 1e-13, f'(max difference {worst:.1e})')
    expect('enclosure width', width < 2 ** (qc.Q - 100), f'(max width 2^{math.log2(max(width, 1)) - qc.Q:.0f})')
    for n, q, v in ((0, 1, 0), (1, 2, 4), (1, 6, 1), (1, 4, 2), (1, 3, 3), (5, 6, 1), (7, 2, 4)):
        lo, hi = qc.f_bounds(n, q)
        expect(f'exact value 4 sin^2(pi {n}/{q}) = {v} inside the enclosure', lo <= v * qc.ONE <= hi)
    # ---- 2. tables
    FL, GA, A, FM, FQ = qc.tables()
    e1 = max(abs(FL[k] / 2 ** qc.P - 4 * math.sin(math.pi * k / qc.NB) ** 2) for k in range(qc.NB + 1))
    e2 = max(abs(GA[k] / 2 ** qc.P - 4 * math.pi * math.sin(2 * math.pi * k / qc.NB)) for k in range(qc.NB + 1))
    expect('tables FL, GA agree with math.sin', e1 < 1e-11 and e2 < 1e-10, f'({e1:.1e}, {e2:.1e})')
    expect('A >= 4 pi^2 2^P', 0 <= A / 2 ** qc.P - 4 * math.pi ** 2 < 1e-10)
    # ---- 3. random measures
    for K in (8, 10, 12):
        T = qc.smooth_numbers(K)
        for rep in range(3):
            sub = [t for t in T if rng.random() < 0.7] or T
            mu = [(a, b, rng.randrange(1, 1000)) for h, a, b in sub]
            if rep == 2:                      # a measure close to the optimal one: shipped K = 12 certificate
                if K != 12:
                    continue
                mu = [(a, b, Fraction(w)) for a, b, w in qc.load('cert_K12.json')['mu_cert']]
            tot = sum(w for a, b, w in mu)
            terms = [(2 ** a * 3 ** b, float(w / tot) if isinstance(w, Fraction) else w / tot) for a, b, w in mu]
            m, th = sampled_min(K, terms)
            bad = qc.check_lower(K, mu, Fraction(m + 1e-6).limit_denominator(10 ** 9), log=quiet, max_nodes=10 ** 6)[0]
            good = qc.check_lower(K, mu, Fraction(m - 2e-3).limit_denominator(10 ** 9), log=quiet, max_nodes=10 ** 6)[0]
            expect(f'K={K} measure {rep}: min F = {m:.6f} at theta = {th:.8f}; L = min + 1e-6 rejected', not bad)
            expect(f'K={K} measure {rep}: L = min - 2e-3 accepted', good)
    # ---- 4. negative tests on the shipped certificates
    c12 = qc.load('cert_K12.json')
    expect('lb12 at 1.1493 accepted', qc.check_lower(12, c12['mu_cert'], Fraction('1.1493'), log=quiet)[0])
    expect('lb12 with L = 1.1533 (> U) rejected', not qc.check_lower(12, c12['mu_cert'], Fraction('1.1533'), log=quiet)[0])
    mu = copy.deepcopy(c12['mu_cert'])
    i = max(range(len(mu)), key=lambda i: mu[i][2])
    k = min(range(len(mu)), key=lambda i: mu[i][2])
    mu[k][2] += mu[i][2]; mu[i][2] = 0.0
    expect(f'lb12 with the mass of h = 2^{mu[i][0]} 3^{mu[i][1]} moved to 2^{mu[k][0]} 3^{mu[k][1]} rejected',
           not qc.check_lower(12, mu, Fraction('1.1493'), log=quiet)[0])
    nu = copy.deepcopy(c12['nu']); nu[0][0] = '1'; nu[0][1] = '8192'
    expect('ub12 with an atom at 1/8192 < 2^-12 rejected', not qc.check_upper(12, nu, Fraction('1.1528'), quiet)[0])
    nu = copy.deepcopy(c12['nu']); nu[0][0] = str(int(nu[0][1]) // 2 + 1)
    expect('ub12 with an atom > 1/2 rejected', not qc.check_upper(12, nu, Fraction('1.1528'), quiet)[0])
    n40 = qc.load('nu_K40.json')
    expect('ub40 at 0.8252 accepted', qc.check_upper(40, n40['nu'], Fraction('0.8252'), quiet)[0])
    expect('ub40 with the claim lowered to 0.8251 rejected', not qc.check_upper(40, n40['nu'], Fraction('0.8251'), quiet)[0])
    nu = sorted(n40['nu'], key=lambda t: -t[2])
    for drop in (0, 1, 2):
        nu2 = nu[:drop] + nu[drop + 1:]
        ok, lo, hi = qc.check_upper(40, nu2, Fraction('0.8252'), quiet)
        expect(f'ub40 without the atom {nu[drop][0]}/{nu[drop][1]} (weight {nu[drop][2]:.4f}) rejected', not ok,
               f'(U becomes {float(hi):.6f})')
    # ---- 5. the K = 40 lower-bound certificates: point values (floats, exact residues) and negative tests
    for name in ('lb_K40_L6781.json', 'lb_K40_L6469.json'):
        c40 = qc.load(name)
        L = Fraction(c40['L'])
        tot = sum(w for a, b, w in c40['mu'])
        tm = [(2 ** a * 3 ** b, w / tot) for a, b, w in c40['mu']]
        pts = [(1, 2 ** 40), (1, 2), (1, 3), (1, 4), (1, 6)]
        pts += [(k, 2 ** i) for i in range(2, 13) for k in range(1, 2 ** (i - 1), 2)]
        pts += [(k, 3 ** j) for j in range(1, 8) for k in range(1, (3 ** j + 1) // 2)]
        for _ in range(20000):
            sc = rng.randrange(1, 40)
            pts.append((rng.randrange(2 ** 30, 2 ** 31), 2 ** (31 + sc)))
        mn = min((sum(w * 4.0 * math.sin(math.pi * ((h * p) % q) / q) ** 2 for h, w in tm), p, q) for p, q in pts)
        expect(f'{name}: min of F_mu over {len(pts)} points = {mn[0]:.6f} (at {mn[1]}/{mn[2]}) >= L = {float(L):.4f}',
               mn[0] >= float(L))
    if '--quick' not in sys.argv:
        c40 = qc.load('lb_K40_L6469.json')
        L = Fraction(c40['L'])
        kw = dict(s=c40['s'], eps_bits=c40['eps_bits'], log=quiet)
        t0 = time.time()
        ok = qc.check_lower(40, c40['mu'], L + Fraction(5, 100), **kw)[0]
        expect(f'lb40fast with L raised by 0.05 (to {float(L) + 0.05:.4f}) rejected', not ok, f'({time.time() - t0:.0f} s)')
        t0 = time.time()
        ok = qc.check_lower(40, c40['mu'], L + Fraction(1, 100), **kw)[0]
        expect(f'lb40fast with L raised by 0.01 (to {float(L) + 0.01:.4f}, above the LP value 0.6535) rejected', not ok, f'({time.time() - t0:.0f} s)')
        i = max(range(len(c40['mu'])), key=lambda i: c40['mu'][i][2])
        mu = [t for k, t in enumerate(c40['mu']) if k != i]
        t0 = time.time()
        ok = qc.check_lower(40, mu, L, **kw)[0]
        expect(f"lb40fast without its heaviest term h = 2^{c40['mu'][i][0]} 3^{c40['mu'][i][1]} rejected", not ok, f'({time.time() - t0:.0f} s)')
        mu = [t for t in c40['mu'] if not (t[1] == 0 and t[0] >= 30)]
        t0 = time.time()
        ok = qc.check_lower(40, mu, L, **kw)[0]
        expect('lb40fast without the terms h = 2^a, a >= 30 rejected', not ok, f'({time.time() - t0:.0f} s)')
    print(f"\n{'ALL SELF-TESTS OK' if not fails else 'SELF-TEST FAILURES: ' + '; '.join(fails)}   ({time.time() - t00:.0f} s)")
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
