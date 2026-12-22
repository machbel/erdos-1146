"""Collect-mode branch and bound on the measure mu of a certificate (ub3.py format 'mu' or 'mu_cert').
usage: python bb.py CERT c JHI JLO [S=11] [TAG] [BUDGET_PER_ROOT=1e12] [SMAX_NODES=0]
For each octave j = JHI, JHI-1, ..., JLO: complete search for theta in [2^-(j+1), 2^-j] with F_mu(theta) < L = c*LP
(LP = the value stored in CERT).  Octaves are NOT abandoned at the first violator: every root interval containing a
violating node is listed with its lowest value.  Output: certs/bb_K{K}_c{c}{TAG}.json, updated after every octave
(resumable: octaves already in the file are skipped).  'violators' is in the format read by ub3.load_warm."""
import sys, json, os, time, math
import numpy as np
from core import Problem
import core2m

HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]; c = float(sys.argv[2]); jhi = int(sys.argv[3]); jlo = int(sys.argv[4])
s = int(sys.argv[5]) if len(sys.argv) > 5 else 11
tag = sys.argv[6] if len(sys.argv) > 6 else ''
budget = int(float(sys.argv[7])) if len(sys.argv) > 7 else 10 ** 12
cert = json.load(open(fn)); K = cert['K']
P = Problem(K, 0)
pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
mu = np.zeros(P.nT)
for a, b, w in cert.get('mu', cert.get('mu_cert')):
    mu[pos[(a, b)]] = w
LP = cert['LP']; L = c * LP
ofn = os.path.join(HERE, 'certs', f'bb_K{K}_c{c}{tag}.json')
if os.path.exists(ofn):
    out = json.load(open(ofn))
    assert out['source'] == os.path.basename(fn) and abs(out['L'] - L) < 1e-15
else:
    out = dict(K=K, kernel='core2 (node_step) + core2m.dfs2c', source=os.path.basename(fn), c=c, L=L, LP=LP, s=s,
               octaves={}, violators=[], mu_cert=[[a, b, w] for a, b, w in cert.get('mu', cert.get('mu_cert'))])
t0 = time.time()
print(f"K={K} LP={LP:.9f} L={L:.9f} (c={c}) octaves {jhi}..{jlo} s={s} threads={os.environ.get('NUMBA_NUM_THREADS')}", flush=True)
for j in range(jhi, jlo - 1, -1):
    if str(j) in out['octaves']:
        continue
    t1 = time.time()
    sj = s + (3 if j <= 12 else 0)
    sj, d0, roots = core2m.octave_roots(K, j, sj)
    rng = np.random.default_rng(7 + j); rng.shuffle(roots)
    last = [time.time()]
    def prog(done, tot, nodes, nfl):
        if time.time() - last[0] > 600:
            last[0] = time.time()
            print(f"      octave {j}: roots {done}/{tot} nodes={nodes:.3e} flagged={nfl} [{time.time()-t0:.0f}s]", flush=True)
    r = core2m.run_roots(P, mu, j, L, roots, d0, budget=budget, chunk=max(256, len(roots) // 64), progress=prog)
    fl = r['flagged']
    nv = [x for x in fl if x[1] == 1]; nu_ = [x for x in fl if x[1] == 2]
    out['octaves'][str(j)] = dict(nodes=r['nodes'], roots=r['roots'], d0=d0, certified=r['certified'], time=time.time() - t1,
                                  flagged=fl)
    for n, st, nn, nvv, f, N, d in nv:
        out['violators'].append([f, N, d, j])
    mn = min([x[4] for x in nv], default=float('nan'))
    print(f"  octave {j}: certified={r['certified']} nodes={r['nodes']:.3e} roots={r['roots']} viol_roots={len(nv)} unresolved_roots={len(nu_)} minF/LP={mn/LP:.5f} rate={r['nodes']/(time.time()-t1+1e-9):.3e}/s [{time.time()-t0:.0f}s]", flush=True)
    json.dump(out, open(ofn + '.tmp', 'w')); os.replace(ofn + '.tmp', ofn)
done = sorted(int(j) for j in out['octaves'])
allc = all(out['octaves'][str(j)]['certified'] for j in done)
tot = sum(out['octaves'][str(j)]['nodes'] for j in done)
full = allc and done == list(range(1, K))
out['full'] = full; out['total_nodes'] = tot
json.dump(out, open(ofn + '.tmp', 'w')); os.replace(ofn + '.tmp', ofn)
print(f"RESULT K={K}: octaves done {done[0]}..{done[-1]} ({len(done)}), all certified={allc}, FULL={full}, nodes={tot:.3e}, violator roots={len(out['violators'])}, min violator/LP={min([v[0] for v in out['violators']], default=float('nan'))/LP:.5f}", flush=True)
