"""Local complete searches: collect-mode branch and bound (core2m) on dyadic windows.
usage: python winbb.py CERT c R [centres=FILE,FILE] [rootsfile=FILE] [nocen=1] [rand=N] [jmax=J] [tag=] [seed=0] [ncent=100000] [nb=1]
  rootsfile: windows listed by adv.py sumbeam dumpR=R (around all sparse S-unit sums with raw F below thr*LP)
  windows = the dyadic intervals [n/2^d0, (n+1)/2^d0], d0 = K - R (width 2^R / M), that contain a centre, and their nb
            neighbours on each side; centres = atoms of nu and cuts of CERT (+ 'violators'/'nu'/'cuts' of the FILEs);
            only centres theta >= 2^-jmax are used (the octaves below are assumed to be covered by bb.py);
  rand=N  : in addition N windows with left end n/2^d0, n uniform on a log scale of theta in [2^-jmax, 1/2].
Inside every window the search for theta with F_mu(theta) < c*LP is COMPLETE (same proof as core2.dfs2): a window
that is not flagged satisfies F_mu >= c*LP on it.  Output certs/win_K{K}_c{c}_R{R}{tag}.json."""
import sys, json, os, time, math
import numpy as np
from core import Problem
import core2m

HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]; c = float(sys.argv[2]); R = int(sys.argv[3])
kw = dict(a.split('=', 1) for a in sys.argv[4:])
tag = kw.get('tag', ''); seed = int(kw.get('seed', 0)); nb = int(kw.get('nb', 1))
cert = json.load(open(fn)); K = cert['K']
jmax = int(kw.get('jmax', K - 1))
P = Problem(K, 0)
pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
mu = np.zeros(P.nT)
for a, b, w in cert.get('mu', cert.get('mu_cert')):
    mu[pos[(a, b)]] = w
LP = cert['LP']; L = c * LP
d0 = K - R


def centres_of(cc):
    out = []
    Pc = cc.get('P')
    for key in ('nu', 'cuts'):
        for it in cc.get(key, []):
            if Pc:
                out.append((int(it[0], 16), Pc))
    for v in cc.get('violators', []):
        out.append((int(v[1]), int(v[2])))
    return out

cen = centres_of(cert)[:int(kw.get('ncent', 100000))] if not int(kw.get('nocen', 0)) else []
for f in [x for x in kw.get('centres', '').split(',') if x]:
    cen += centres_of(json.load(open(f)))
roots = set(); ncen = 0
for N, Pn in cen:
    if N.bit_length() <= Pn - jmax:
        continue                                   # theta < 2^-jmax
    n = N >> (Pn - d0) if Pn >= d0 else N << (d0 - Pn)
    ncen += 1
    for dn in range(-nb, nb + 1):
        if 0 <= n + dn < (1 << (d0 - 1)):
            roots.add(n + dn)
for f in [x for x in kw.get('rootsfile', '').split(',') if x]:
    rf = json.load(open(f)); assert rf['K'] == K and rf['d0'] == d0
    roots.update(int(x) for x in rf['roots'] if 0 < int(x) < (1 << (d0 - 1)))
if int(kw.get('nocert', 0)):
    pass
nwin = len(roots)
rng = np.random.default_rng(seed)
nr = int(kw.get('rand', 0)); rroots = set()
import random
pyrng = random.Random(seed)
while len(rroots) < nr:
    x = rng.uniform(1.0, jmax)                     # theta = 2^-x
    n = int(2.0 ** (d0 - x))
    n = max(n + pyrng.randrange(-(n // 4) - 1, n // 4 + 2), 1)
    if n < (1 << (d0 - 1)) and n not in roots:
        rroots.add(n)
allr = sorted(roots) + sorted(rroots)
isr = [False] * len(roots) + [True] * len(rroots)
perm = rng.permutation(len(allr))
arr = [allr[i] for i in perm]
print(f"K={K} LP={LP:.9f} L={L:.9f} (c={c}) windows of width 2^{R}/M (d0={d0}): {nwin} around {ncen} centres, {len(rroots)} random; threads={os.environ.get('NUMBA_NUM_THREADS')}", flush=True)
t0 = time.time()
def prog(done, tot, nodes, nfl):
    print(f"   {done}/{tot} windows, nodes={nodes:.3e}, flagged={nfl} [{time.time()-t0:.0f}s]", flush=True)
r = core2m.run_roots(P, mu, 0, L, arr, d0, budget=int(float(kw.get('budget', 2e10))), chunk=max(64, len(arr) // 20), progress=prog)
rset = set(rroots)
fl = r['flagged']
viol = [[f, N, d, K - int(N).bit_length() + (d - K)] for n, st, nn, nv, f, N, d in fl if st == 1]
nvr = sum(1 for x in fl if x[1] == 1 and x[0] in rset); nvc = sum(1 for x in fl if x[1] == 1 and x[0] not in rset)
nun = sum(1 for x in fl if x[1] == 2)
mn = min([v[0] for v in viol], default=float('nan'))
out = dict(K=K, kernel='core2 (node_step) + core2m.dfs2c', source=os.path.basename(fn), c=c, L=L, LP=LP, R=R, d0=d0,
           windows_centres=nwin, windows_random=len(rroots), nodes=r['nodes'], certified_windows=r['certified_roots'],
           flagged=fl, violators=viol, viol_windows_centres=nvc, viol_windows_random=nvr, unresolved=nun,
           roots=[str(x) for x in allr] if len(allr) < 50000 else len(allr), random_roots=[str(x) for x in sorted(rroots)], time=time.time() - t0)
json.dump(out, open(os.path.join(HERE, 'certs', f'win_K{K}_c{c}_R{R}{tag}.json'), 'w'))
print(f"RESULT K={K} c={c} R={R}: {r['certified_roots']}/{len(allr)} windows certified; windows with a violator: {nvc} (centres) + {nvr} (random); unresolved {nun}; min F/LP={mn/LP:.5f}; nodes={r['nodes']:.3e}; time {time.time()-t0:.0f}s", flush=True)
