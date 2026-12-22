"""(d) exploratory: first value of the profile LP (initial cuts + warm cuts + truncated rows) for several (D, Qmax).
usage: prof_grid.py K WARM.json D1,D2,.. Q1,Q2,.. [m]"""
import sys, json, time
from fractions import Fraction
import numpy as np
import lam2
from lam2 import State, make_profile, load_warm, octave_of
from lam import initial_thetas, solve_lp
K = int(sys.argv[1]); warm = load_warm([sys.argv[2]])
Ds = [int(x) for x in sys.argv[3].split(',')]; Qs = [int(x) for x in sys.argv[4].split(',')]
mtot = int(sys.argv[5]) if len(sys.argv) > 5 else 4000
S0 = State(K, None)
cl = [(th, 0) for th in sorted(initial_thetas(K, K))] + [(th, 0) for th, j in warm if Fraction(1, 1 << K) <= th <= Fraction(1, 2)]
S0.add(cl)
t, mu, nu = solve_lp(S0.A)
print(f"K={K} plain LP on {S0.A.shape[0]} cuts: {t:.5f}", flush=True)
for Qm in Qs:
    for D in Ds:
        t0 = time.time()
        nQ = len(lam2.centres(Qm))
        m = max(2, mtot // (nQ * K * 2))
        make_profile(S0, D, Qm, m=m, log=lambda s: None)
        t, mu, nu = solve_lp(S0.full())
        print(f"K={K} D={D} Qmax={Qm} ({nQ} centres, m={m}, {S0.extra.shape[0]} rows): LP={t:.5f}  [{time.time()-t0:.0f}s]", flush=True)
