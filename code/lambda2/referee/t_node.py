# independent re-derivation of the node bound (exact rationals + mpmath) on the REAL certificates, at nodes around the cut points
import sys, os, math, random, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, mpmath as mp
from fractions import Fraction as Fr
import core2
from core import Problem, split128
from verify import load_mu
mp.mp.prec = 160
random.seed(11)
# (0) table
err = 0
for k in range(len(core2.CT)):
    t = 2 * mp.pi * k / 4096
    err = max(err, abs(mp.cos(t) - mp.mpf(float(core2.CT[k]))), abs(mp.sin(t) - mp.mpf(float(core2.ST[k]))))
print("table entries", len(core2.CT), "max abs err", float(err))
TWO = mp.mpf(2)
def my_lb(hs, ws, n, d, d0, eps0, cmid):
    """independent exact-ish version of the bound claimed in REPORT 2.2 for node [n/2^d,(n+1)/2^d] reached from depth d0.
    returns (lb, true rigorous?) computed in 160-bit arithmetic"""
    # which ancestor absorbs each term: first depth dd>=d0 with h*2^-dd <= eps0
    V = mp.mpf(0); Gs = mp.mpf(0); C = mp.mpf(0); hi = mp.mpf(0)
    W = Fr(1, 1 << d); m = Fr(2 * n + 1, 1 << (d + 1))
    for h, w in zip(hs, ws):
        w = mp.mpf(w)
        l = h * W
        if l >= Fr(999, 1000): continue
        if l <= cmid:
            if l <= eps0:
                dd = d0
                while Fr(h, 1 << dd) > eps0: dd += 1
                dd = min(dd, d)
                # the first depth on path with arc<=eps0 (dd>=d0)
                na = n >> (d - dd)
                c = Fr(2 * na + 1, 1 << (dd + 1))
            else:
                c = m
            x = (h * c) % 1
            ang = 2 * mp.pi * mp.mpf(x.numerator) / mp.mpf(x.denominator)
            v = w * (2 - 2 * mp.cos(ang)); g = w * 4 * mp.pi * h * mp.sin(ang); cc = w * 8 * mp.pi ** 2 * h * h
            dl = mp.mpf((m - c).numerator) / mp.mpf((m - c).denominator)
            V += v + g * dl - cc * dl * dl / 2; Gs += g - cc * dl; C += cc
        else:
            y = (h * Fr(n, 1 << d)) % 1
            if y + l < 1 - Fr(1, 10 ** 9):
                f0 = 4 * mp.sin(mp.pi * mp.mpf(y.numerator) / mp.mpf(y.denominator)) ** 2
                y1 = y + l
                f1 = 4 * mp.sin(mp.pi * mp.mpf(y1.numerator) / mp.mpf(y1.denominator)) ** 2
                hi += w * min(f0, f1)
    Wm = mp.mpf(1) / (1 << d)
    return V - abs(Gs) * Wm / 2 - C * Wm * Wm / 8 + hi
def Fex(hs, ws, th):
    s = mp.mpf(0)
    for h, w in zip(hs, ws):
        x = (h * th) % 1
        s += mp.mpf(w) * 4 * mp.sin(mp.pi * mp.mpf(x.numerator) / mp.mpf(x.denominator)) ** 2
    return s
for f in sys.argv[1:]:
    cert = json.load(open(f)); K = cert['K']; L = cert['L']
    P = Problem(K, 0); mu = load_mu(P, cert['mu_cert'])
    eps0 = Fr(1, 256); cmid = Fr(1, 8)
    idx, Hhi, Hlo, hf, w = core2.weights(P, mu)
    hs = [P.hs[i] for i in idx]; ws = [float(x) for x in w]
    # exact F at all cut points
    cuts = [Fr(int(p), int(q)) for p, q, j in cert['cuts']]
    lo = Fr(1, 1 << K)
    vals = []
    for th in cuts:
        if lo <= th <= Fr(1, 2): vals.append((Fex(hs, ws, th), th))
    vals.sort()
    print(os.path.basename(f), "L", L, "cuts in domain", len(vals), "min exact F over cuts", float(vals[0][0]), "min-L", float(vals[0][0]) - L, "theta", float(vals[0][1]))
    maxdiff = mp.mpf(0); worst_slack = mp.mpf(9); cnt = 0; nclosed = 0
    pts = [th for _, th in vals[:150]] + random.sample(cuts, 100)
    for th in pts:
        if not (lo <= th < Fr(1, 2)): continue
        j = 0
        while Fr(1, 1 << (j + 1)) > th: j += 1          # th in [2^-(j+1), 2^-j)
        if j < 1: continue
        for s in (9, 11):
            d0 = j + 1 + s
            for d in sorted(set([d0, d0 + 3] + random.sample(range(d0, min(K + 14, 124) + 1), min(6, min(K + 14, 124) + 1 - d0)))):
                n = (th.numerator << d) // th.denominator
                N = n << (128 - d)
                lbk = core2.path_lb(N, d, d0, Hhi, Hlo, hf, w)
                lbm = my_lb(hs, ws, n, d, d0, eps0, cmid)
                diff = abs(mp.mpf(lbk) - lbm); maxdiff = max(maxdiff, diff)
                if diff > 1e-10: print("  MISMATCH", float(th), d, d0, lbk, float(lbm))
                # true values in the node: th itself, endpoints, random points
                tv = [Fex(hs, ws, th), Fex(hs, ws, Fr(n, 1 << d)), Fex(hs, ws, Fr(n + 1, 1 << d))]
                for _ in range(3):
                    tv.append(Fex(hs, ws, Fr(n, 1 << d) + Fr(random.randrange(1 << 40), 1 << (d + 40))))
                slack = min(tv) - mp.mpf(lbk)
                worst_slack = min(worst_slack, slack); cnt += 1
                if lbk >= L + 2e-9: nclosed += 1
                if slack < 0: print("  !!! BOUND ABOVE TRUE VALUE", float(th), d, d0, lbk, float(min(tv)))
    print(f"  nodes tested {cnt} (closed {nclosed}); max |kernel LB - independent LB| = {float(maxdiff):.3e}; min(true F at sampled pts - kernel LB) = {float(worst_slack):.3e}", flush=True)
