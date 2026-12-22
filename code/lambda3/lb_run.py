"""Branch and bound (kernel core2.py of exp1146g, copied unchanged) on the LP-optimal measure mu of an upper-bound
certificate of ub3.py:  tries to certify  F_mu(theta) >= L = c * LP  on the octaves O_j = [2^-(j+1), 2^-j],
j = K-1, K-2, ..., JMIN  (JMIN = 1: all of [2^-K, 1/2], a certified lower bound lambda(2^K,1) >= L).
A run restricted to j >= JMIN certifies the inequality for theta in [2^-K, 2^-JMIN] only: this is NOT a bound for
lambda; it is a complete search for violators in that range (a test of the heuristic oracles of ub3.py).
usage: python lb_run.py CERT c JMIN [S=11] [MAXNODES=3e9] [TAG]
Requires K <= 110 (128-bit kernel).  Output: certs/lb_K{K}_c{c}_j{JMIN}{TAG}.json (format of exp1146g: K, D=None, L, mu_cert)."""
import sys, json, os, time, math
import numpy as np
from fractions import Fraction
from core import Problem
import core2

HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]; c = float(sys.argv[2]); jmin = int(sys.argv[3])
s = int(sys.argv[4]) if len(sys.argv) > 4 else 11
maxnodes = float(sys.argv[5]) if len(sys.argv) > 5 else 3e9
tag = sys.argv[6] if len(sys.argv) > 6 else ''
cert = json.load(open(fn)); K = cert['K']
P = Problem(K, 0)
pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
mu = np.zeros(P.nT)
for a, b, w in cert['mu']:
    mu[pos[(a, b)]] = w
L = c * cert['LP']
t0 = time.time(); nodes = 0; per = []; ok = True; viols = []; jdone = K
print(f"K={K} LP={cert['LP']:.6f} L={L:.6f} (c={c}) octaves {K-1}..{jmin}, s={s}", flush=True)
for j in range(K - 1, jmin - 1, -1):
    r = core2.certify_octave(P, mu, j, L, D=None, s=s, chunk=256, seed=7, collect=True,
                             max_nodes=max(maxnodes - nodes, 1), budget=int(max(maxnodes / 4, 10 ** 6)))
    nodes += r['nodes']; per.append([j, r['nodes']])
    if r['violators']:
        viols += [(f, str(n), d, j) for f, n, d in r['violators']]
    print(f"  octave {j}: certified={r['certified']} nodes={r['nodes']:.3e} violators={len(r['violators'])} unresolved={r['unresolved']} bad={r['bad']} roots {r['roots_done']}/{r['roots']} [{time.time()-t0:.0f}s]", flush=True)
    if not r['certified']:
        ok = False
        break
    jdone = j
out = dict(K=K, D=None, lw=0, kernel='core2', eps0=core2.EPS0, cmid=core2.CMID, source=os.path.basename(fn), c=c,
           L=L if jdone < K else None, LP=cert['LP'], jmin_certified=jdone, full=(ok and jdone == 1), cert_nodes=nodes,
           per_octave=per, violators=viols[:200], time=time.time() - t0,
           mu_cert=[[a, b, w] for a, b, w in cert['mu']])
ofn = os.path.join(HERE, 'certs', f'lb_K{K}_c{c}_j{jmin}{tag}.json')
json.dump(out, open(ofn, 'w'))
if viols:
    f, n, d, j = min(viols)
    print(f"  lowest violator: F={f:.6f} = {f/cert['LP']:.4f} LP at theta = {n}/2^{d} (octave {j})")
print(f"RESULT K={K}: F_mu >= {L:.6f} certified on [2^-{K}, 2^-{jdone}]: {'ALL of Theta: lambda >= L' if out['full'] else 'partial range'}; nodes={nodes:.3e} time={time.time()-t0:.0f}s -> {os.path.basename(ofn)}", flush=True)
