"""(d) Monte Carlo, NO certificate.  Gamma_nu(M) = E sup_{h in T_M} (g(-h) - g(0))_+  for the stationary Gaussian
sequence g with spectral measure nu = sum_j nu_j delta_{theta_j} (symmetrised):
     g(n) = sum_j sqrt(nu_j) (X_j cos(2 pi n theta_j) + Y_j sin(2 pi n theta_j)),   X_j, Y_j iid N(0,1),
so that  Var(g(-h) - g(0)) = sum_j nu_j |e(h theta_j) - 1|^2 = int f_h dnu.
nu = the dual LP measure stored in a certificate (near-optimal for lambda, NOT optimised for Gamma), hence
Gamma(M, 1) <= Gamma_nu.  Proposition E(1) of gap_examples.md:  sqrt(lambda/2pi) <= Gamma <= sqrt(2 lambda ln(|T|+1)).
usage: gamma_mc.py NSAMPLES FILE [FILE ...]"""
import sys, json, math
import numpy as np
from core import make_T
NS = int(sys.argv[1]); rng = np.random.default_rng(12345)
print("| K | |T| | U=max_h var | Gamma_nu (MC) | +-se | sqrt(U/2pi) | sqrt(2 U ln(|T|+1)) | Gamma_nu/sqrt(U) | E max of |T| indep. N(0,U)_+ |")
print("|---|---|---|---|---|---|---|---|---|")
for fn in sys.argv[2:]:
    c = json.load(open(fn)); K = c['K']
    if not c.get('nu'):
        continue
    hs = [t[0] for t in make_T(K)]
    w = np.array([x[2] for x in c['nu']]); w = w / w.sum()
    ph = np.array([[((h * int(p)) % int(q)) / int(q) for p, q, _ in c['nu']] for h in hs])    # {h theta_j}, exact residues
    Cm = (np.cos(2 * math.pi * ph) - 1.0) * np.sqrt(w)
    Sm = -np.sin(2 * math.pi * ph) * np.sqrt(w)
    var = (Cm ** 2 + Sm ** 2).sum(axis=1); U = float(var.max())
    tot = 0.0; tot2 = 0.0; n = 0; ind = 0.0
    B = 2000
    for _ in range(NS // B):
        X = rng.standard_normal((len(w), B)); Y = rng.standard_normal((len(w), B))
        V = Cm @ X + Sm @ Y
        s = np.maximum(V.max(axis=0), 0.0)
        tot += s.sum(); tot2 += (s ** 2).sum(); n += B
        Z = rng.standard_normal((len(hs), B)) * math.sqrt(U)
        ind += np.maximum(Z.max(axis=0), 0.0).sum()
    g = tot / n; se = math.sqrt(max(tot2 / n - g * g, 0) / n)
    print(f"| {K} | {len(hs)} | {U:.4f} | {g:.4f} | {se:.4f} | {math.sqrt(U/(2*math.pi)):.4f} | {math.sqrt(2*U*math.log(len(hs)+1)):.4f} | {g/math.sqrt(U):.3f} | {ind/n:.4f} |", flush=True)
