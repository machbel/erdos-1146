# end-to-end: largest L certified by the kernel vs true min found independently (dense grid + mpmath refinement)
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, mpmath as mp
import core2
from core import Problem
mp.mp.prec = 120
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
fails = 0
for K, nterm, kind in ((14, 30, 'rand'), (16, 40, 'top'), (18, 40, 'rand'), (18, 60, 'top'), (20, 30, 'top')):
    P = Problem(K, 0)
    mu = np.zeros(P.nT)
    cand = list(range(P.nT)) if kind == 'rand' else list(range(P.nT // 2, P.nT))
    for i in random.sample(cand, min(nterm, len(cand))):
        mu[i] = random.random() ** 2
    mu[P.nT - 1] += 0.3   # heavy top scale
    mu[0] += 0.2
    tot = math.fsum(mu)
    hs = np.array([float(P.hs[i]) for i in np.nonzero(mu)[0]]); ws = mu[np.nonzero(mu)[0]] / tot
    # dense grid on [2^-K, 1/2], spacing 2^-(K+6)
    G = K + 6
    best = []
    step = 1 << 20
    lo = 1 << 6; hi = 1 << (G - 1)
    gmin = 9.0
    for a in range(lo, hi + 1, step):
        n = np.arange(a, min(a + step, hi + 1), dtype=np.float64)
        th = n / 2.0 ** G
        F = np.zeros(len(n))
        for h, w in zip(hs, ws):
            x = (h * n) % 2.0 ** G / 2.0 ** G      # exact: h*n < 2^53
            F += w * 4 * np.sin(np.pi * x) ** 2
        k = np.argsort(F)[:5]
        for kk in k: best.append((F[kk], int(n[kk])))
        gmin = min(gmin, F.min())
    best.sort(); 
    # refine with mpmath local minimisation around best grid points
    hsI = [P.hs[i] for i in np.nonzero(mu)[0]]; wsM = [mp.mpf(float(mu[i])) for i in np.nonzero(mu)[0]]; totM = mp.fsum(wsM)
    def Fm(t): return mp.fsum(w * 4 * mp.sin(mp.pi * h * t) ** 2 for h, w in zip(hsI, wsM)) / totM
    tmin = mp.mpf(9); arg = None
    for f, n in best[:12]:
        a = mp.mpf(max(n - 1, lo)) / 2 ** G; b = mp.mpf(min(n + 1, hi)) / 2 ** G
        # golden section on [a,b]
        gr = (mp.sqrt(5) - 1) / 2
        c = b - gr * (b - a); d = a + gr * (b - a)
        for _ in range(80):
            if Fm(c) < Fm(d): b = d
            else: a = c
            c = b - gr * (b - a); d = a + gr * (b - a)
        v = min(Fm(a), Fm(b), Fm((a + b) / 2))
        if v < tmin: tmin = v; arg = (a + b) / 2
    tm = float(tmin)
    def cert(L):
        return all(core2.certify_octave(P, mu, j, L, D=None, s=9, seed=7)['certified'] for j in range(1, K))
    def cert2(L):
        return all(core2.certify_octave(P, mu, j, L, D=None, s=3, seed=8, eps0=1/128)['certified'] for j in range(1, K))
    out = []
    for dl in (-1e-3, -1e-6, -1e-8, +1e-9, +1e-8, +1e-6, +1e-3):
        a = cert(tm + dl); b = cert2(tm + dl)
        out.append((dl, a, b))
        if dl > 0 and (a or b):
            fails += 1; print("!!! CERTIFIED ABOVE TRUE MIN", K, dl)
    print(f"K={K} {kind}: grid min {gmin:.12f} refined true min {tm:.12f} at theta={float(arg):.3e}; (delta, cert s=9, cert s=3/eps 1/128): {out}", flush=True)
print("tight fails", fails)
