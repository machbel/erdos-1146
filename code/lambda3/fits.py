"""Fits of the decay of lambda(2^K, 1) to the certified intervals [L(K), U(K)] in data.json.   usage: python fits.py

data.json: {"K": [L, U, source], ...}   (L may be null).
(1) Feasibility ("is the model consistent with ALL certified intervals?"): for each two-parameter model, linear
    in suitable coordinates, the set of parameters with L(K) <= model(K) <= U(K) for all K >= KMIN is a polygon;
    scipy.linprog decides whether it is empty and gives the range of the limit a / of the exponent.
(2) The same under the HEURISTIC assumption  lambda(K) >= (1 - delta) U(K)  (delta = 1%, 0.5%).
(3) Least-squares fits to the upper bounds, residuals and extrapolations.
(4) Local exponents d ln U / d ln K.
"""
import json, math, os
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
D = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'data.json'))).items()}
KMIN = 20
Ks = sorted(k for k in D if k >= KMIN)

MODELS = {            # name: (transform of y, regressor g(K), description of the two parameters)
    'a + b/K':        (lambda y: y, lambda K: 1.0 / K, 'a'),
    'a + b/ln K':     (lambda y: y, lambda K: 1.0 / math.log(K), 'a'),
    'a + b/sqrt K':   (lambda y: y, lambda K: 1.0 / math.sqrt(K), 'a'),
    'C K^-g':         (math.log, lambda K: -math.log(K), 'g'),
    'C (ln K)^-beta': (math.log, lambda K: -math.log(math.log(K)), 'beta'),
}


def feasible(name, lo, hi):
    """range of the interesting parameter over all (p0, p1) with lo_K <= T^-1(p0 + p1 g(K)) <= hi_K"""
    tr, g, par = MODELS[name]
    A = []; b = []
    for K in Ks:
        gk = g(K)
        if hi[K] is not None:
            A.append([1.0, gk]); b.append(tr(hi[K]))
        if lo[K] is not None and lo[K] > 0:
            A.append([-1.0, -gk]); b.append(-tr(lo[K]))
    # interesting parameter: a = p0 (linear models), g or beta = p1 (log models)
    c = np.array([1.0, 0.0]) if par == 'a' else np.array([0.0, 1.0])
    out = []
    for sgn in (1, -1):
        r = linprog(sgn * c, A_ub=np.array(A), b_ub=np.array(b), bounds=[(None, None), (None, None)], method='highs')
        if r.status == 2:
            return None
        out.append(None if r.status != 0 else float(sgn * r.fun))
    return par, out[0], out[1]


def show(title, lo, hi):
    print(f"\n{title}")
    print("| model | consistent? | range of the parameter |")
    print("|---|---|---|")
    for name in MODELS:
        r = feasible(name, lo, hi)
        if r is None:
            # which single K breaks it? drop one K at a time
            culprits = []
            for K in Ks:
                lo2 = dict(lo); hi2 = dict(hi); lo2[K] = None; hi2[K] = None
                if feasible(name, lo2, hi2) is not None:
                    culprits.append(K)
            print(f"| {name} | NO | (becomes consistent if one K is dropped: {culprits if culprits else 'no single K'}) |")
        else:
            par, mn, mx = r
            f = lambda v: 'unbounded' if v is None else f"{v:.3f}"
            print(f"| {name} | yes | {par} in [{f(mn)}, {f(mx)}] |")


L = {K: D[K][0] for K in Ks}; U = {K: D[K][1] for K in Ks}
print("data (K: [L, U]): " + "; ".join(f"{K}: [{'-' if L[K] is None else format(L[K], '.4f')}, {U[K]:.4f}]" for K in Ks))
show(f"(1) certified intervals only, K >= {KMIN}  (d)", L, U)
for delta in (0.02, 0.01, 0.005):
    lo = {K: max(L[K] or 0.0, (1 - delta) * U[K]) for K in Ks}
    show(f"(2) assuming lambda >= (1 - {delta}) U for every K (HEURISTIC, (c)), K >= {KMIN}", lo, U)

def wiggle(name, lo, hi, Kset):
    """smallest eps such that some model curve lies in [lo_K (1 - eps), hi_K (1 + eps)] for all K in Kset
    (for the two log-linear models: in [lo_K e^-eps, hi_K e^eps]); returns (eps, p0, p1)"""
    tr, g, par = MODELS[name]
    A = []; b = []
    for K in Kset:
        gk = g(K)
        if par == 'a':
            A.append([1.0, gk, -hi[K]]); b.append(hi[K])
            if lo[K]:
                A.append([-1.0, -gk, -lo[K]]); b.append(-lo[K])
        else:
            A.append([1.0, gk, -1.0]); b.append(math.log(hi[K]))
            if lo[K]:
                A.append([-1.0, -gk, -1.0]); b.append(-math.log(lo[K]))
    r = linprog([0, 0, 1.0], A_ub=np.array(A), b_ub=np.array(b), bounds=[(None, None), (None, None), (0, None)], method='highs')
    return float(r.x[2]), float(r.x[0]), float(r.x[1])


print("\n(2b) smallest relative deviation eps for which a model curve fits inside the widened intervals [L(1-eps), U(1+eps)]")
print("     (eps = 0: consistent).  'certified': L, U as certified;  'lambda = U': heuristic (c), L replaced by U.")
print("| model | certified, K>=20 | certified, K>=40 | lambda = U, K>=20 | lambda = U, K>=40 | lambda = U, K>=64 | limit a (or exponent) in the last column's fit |")
print("|---|---|---|---|---|---|---|")
for name in MODELS:
    cells = []
    for lo_, kmin in ((L, 20), (L, 40), (U, 20), (U, 40), (U, 64)):
        e, p0, p1 = wiggle(name, lo_, U, [K for K in Ks if K >= kmin])
        cells.append(f"{100*e:.2f} %")
    par = MODELS[name][2]
    cells.append(f"a = {p0:.3f}" if par == 'a' else f"{par} = {p1:.3f}")
    print(f"| {name} | " + " | ".join(cells) + " |")

print("\n(3) least-squares fits to the upper bounds U(K)")
x = np.array(Ks, float); y = np.array([U[K] for K in Ks])
for sel, lab in ((x >= 20, 'K >= 20'), (x >= 40, 'K >= 40'), (x >= 64, 'K >= 64')):
    print(f"  fitted on {lab} ({int(sel.sum())} points)")
    print("  | model | parameters | rms | max abs residual | value at K=256 | K=1024 | limit |")
    print("  |---|---|---|---|---|---|---|")
    xs = x[sel]; ys = y[sel]
    for name, (tr, g, par) in MODELS.items():
        G = np.array([[1.0, g(K)] for K in xs]); t = np.array([tr(v) for v in ys])
        coef, *_ = np.linalg.lstsq(G, t, rcond=None)
        inv = (lambda v: v) if par == 'a' else math.exp
        pred = np.array([inv(coef[0] + coef[1] * g(K)) for K in xs])
        res = pred - ys
        p = lambda K: inv(coef[0] + coef[1] * g(K))
        if par == 'a':
            ptxt = f"a={coef[0]:.4f}, b={coef[1]:.4f}"; lim = f"{coef[0]:.3f}"
        else:
            ptxt = f"C={math.exp(coef[0]):.4f}, {par}={coef[1]:.4f}"; lim = "0"
        print(f"  | {name} | {ptxt} | {np.sqrt(np.mean(res**2)):.5f} | {np.max(np.abs(res)):.5f} | {p(256):.4f} | {p(1024):.4f} | {lim} |")
    # three parameters: a + b K^-g, scan g
    best = None
    for gq in np.arange(0.05, 3.001, 0.05):
        G = np.array([[1.0, K ** -gq] for K in xs]); coef, *_ = np.linalg.lstsq(G, ys, rcond=None)
        rms = float(np.sqrt(np.mean((G @ coef - ys) ** 2)))
        if best is None or rms < best[0]:
            best = (rms, gq, coef)
    rms, gq, coef = best
    print(f"  | a + b K^-g (3 parameters) | a={coef[0]:.4f}, b={coef[1]:.4f}, g={gq:.2f} | {rms:.5f} | | {coef[0]+coef[1]*256**-gq:.4f} | {coef[0]+coef[1]*1024**-gq:.4f} | {coef[0]:.3f} |")
    prof = []
    for gq in (0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
        G = np.array([[1.0, K ** -gq] for K in xs]); coef, *_ = np.linalg.lstsq(G, ys, rcond=None)
        prof.append(f"g={gq}: a={coef[0]:.3f}, rms={float(np.sqrt(np.mean((G @ coef - ys) ** 2))):.5f}")
    print("    profile of the 3-parameter fit: " + "; ".join(prof))

print("\n(4) local exponents d ln U / d ln K between consecutive K, and K (U - a) for a = 2/3, 0.64, 0.60")
print("| K1 -> K2 | exponent |")
print("|---|---|")
for k1, k2 in zip(Ks[:-1], Ks[1:]):
    print(f"| {k1} -> {k2} | {math.log(U[k2] / U[k1]) / math.log(k2 / k1):+.4f} |")
print("| K | U | K(U-2/3) | K(U-0.64) | K(U-0.60) | U ln K | U K^0.2 | U sqrt(ln K) |")
print("|---|---|---|---|---|---|---|---|")
for K in Ks:
    print(f"| {K} | {U[K]:.4f} | {K*(U[K]-2/3):.2f} | {K*(U[K]-0.64):.2f} | {K*(U[K]-0.60):.2f} | {U[K]*math.log(K):.3f} | {U[K]*K**0.2:.3f} | {U[K]*math.sqrt(math.log(K)):.3f} |")

# ---------------------------------------------------------------------------------------------- structured family
fs = os.path.join(HERE, 'data_struct.json')
if os.path.exists(fs):
    S = {int(k): v for k, v in json.load(open(fs)).items()}
    Kss = sorted(k for k in S if k >= 40)
else:
    Kss = []
if len(Kss) >= 3:
    print("\n(5) structured-family bounds U*(K) (rigorous upper bounds, about 1 % above U where both are known)")
    print("| K | U* | U*/U | K(U*-2/3) | K(U*-0.65) | K(U*-0.64) | local exponent to the next K |")
    print("|---|---|---|---|---|---|---|")
    for i, K in enumerate(Kss):
        e = f"{math.log(S[Kss[i+1]] / S[K]) / math.log(Kss[i+1] / K):+.4f}" if i + 1 < len(Kss) else ''
        r = f"{S[K] / D[K][1]:.4f}" if K in D else ''
        print(f"| {K} | {S[K]:.4f} | {r} | {K*(S[K]-2/3):.2f} | {K*(S[K]-0.65):.2f} | {K*(S[K]-0.64):.2f} | {e} |")
    xs = np.array(Kss, float); ys = np.array([S[K] for K in Kss])
    print("  least-squares fits to U*(K), K >= 40")
    print("  | model | parameters | rms | max abs residual | K=1024 | limit |")
    print("  |---|---|---|---|---|---|")
    for name, (tr, g, par) in MODELS.items():
        G = np.array([[1.0, g(K)] for K in xs]); t = np.array([tr(v) for v in ys])
        coef, *_ = np.linalg.lstsq(G, t, rcond=None)
        inv = (lambda v: v) if par == 'a' else math.exp
        pred = np.array([inv(coef[0] + coef[1] * g(K)) for K in xs]); res = pred - ys
        ptxt = f"a={coef[0]:.4f}, b={coef[1]:.4f}" if par == 'a' else f"C={math.exp(coef[0]):.4f}, {par}={coef[1]:.4f}"
        print(f"  | {name} | {ptxt} | {np.sqrt(np.mean(res**2)):.5f} | {np.max(np.abs(res)):.5f} | {inv(coef[0] + coef[1] * g(1024)):.4f} | {coef[0] if par == 'a' else 0:.3f} |")

# ------------------------------------------------------------------------------ model exponents against the data
print("\n(6) local exponents: measured (from U) against the models fitted on K >= 40 (least squares)")
sel = [K for K in Ks if K >= 40]
xs = np.array(sel, float); ys = np.array([U[K] for K in sel])
fitm = {}
for name, (tr, g, par) in MODELS.items():
    G = np.array([[1.0, g(K)] for K in xs]); t = np.array([tr(v) for v in ys])
    coef, *_ = np.linalg.lstsq(G, t, rcond=None)
    inv = (lambda v: v) if par == 'a' else math.exp
    fitm[name] = (lambda K, coef=coef, g=g, inv=inv: inv(coef[0] + coef[1] * g(K)))
print("| K1 -> K2 | measured | " + " | ".join(fitm) + " | (ln M)^-0.2 |")
print("|---|---|" + "---|" * (len(fitm) + 1))
pairs = [(40, 64), (64, 96), (96, 128), (128, 160)]
for k1, k2 in pairs:
    if k1 in U and k2 in U:
        row = [f"{math.log(U[k2] / U[k1]) / math.log(k2 / k1):+.3f}"] + [f"{math.log(f(k2) / f(k1)) / math.log(k2 / k1):+.3f}" for f in fitm.values()] + ["-0.200"]
        print(f"| {k1} -> {k2} | " + " | ".join(row) + " |")
