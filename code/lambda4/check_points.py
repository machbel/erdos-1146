"""Independent evaluation of F_mu at the points listed in 'violators' of FILE (theta = N/2^d), for the measure mu of
CERT: exact integer residues (h N mod 2^d), mpmath 60 digits.  Does not use mpk/numba.
usage: python check_points.py CERT FILE [NMAX=10]"""
import sys, json
from mpmath import mp, mpf, sin, pi
mp.dps = 60
c = json.load(open(sys.argv[1])); o = json.load(open(sys.argv[2])); nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10
mu = c.get('mu', c.get('mu_cert')); K = c['K']; LP = c['LP']
tot = sum(mpf(w) for a, b, w in mu)
worst = 0
for v in sorted(o['violators'])[:nmax]:
    f, N, d = float(v[0]), int(v[1]), int(v[2])
    assert (1 << (d - K)) <= N <= (1 << (d - 1))
    F = sum(mpf(w) * 4 * sin(pi * mpf(((1 << a) * 3 ** b * N) % (1 << d)) / mpf(1 << d)) ** 2 for a, b, w in mu) / tot
    worst = max(worst, abs(float(F) - f))
    print(f"  theta = {N}/2^{d}: F = {float(F):.12f} = {float(F)/LP:.6f} LP   (search value {f:.12f})")
print(f"{sys.argv[2]}: max |difference| = {worst:.2e}")
