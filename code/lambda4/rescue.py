"""Finish a collect-mode pass of bb.py: the root intervals that were flagged (violator or unresolved) are re-run in
collect mode at lower thresholds L' = c' * LP, c' = c - step, c - 2 step, ..., until none is flagged.
usage: python rescue.py certs/bb_....json [step=0.01] [cmin=0.5]
If all octaves 1..K-1 are in the file, the result is a certificate  F_mu >= L' on [2^-K, 1/2], i.e. lambda(2^K,1) >= L':
written to certs/lb_K{K}_{tag}.json (format of exp1146g: K, D=None, L, mu_cert) with the list of re-run roots."""
import sys, json, os, time
import numpy as np
from core import Problem
import core2m

fn = sys.argv[1]
kw = dict(a.split('=', 1) for a in sys.argv[2:])
step = float(kw.get('step', 0.01)); cmin = float(kw.get('cmin', 0.5))
o = json.load(open(fn)); K = o['K']; LP = o['LP']; c0 = o['c']
P = Problem(K, 0)
pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
mu = np.zeros(P.nT)
for a, b, w in o['mu_cert']:
    mu[pos[(a, b)]] = w
todo = {int(j): [x[0] for x in oc['flagged']] for j, oc in o['octaves'].items() if oc['flagged']}
d0s = {int(j): oc['d0'] for j, oc in o['octaves'].items()}
done = sorted(int(j) for j in o['octaves'])
full = done == list(range(1, K))
nfl = sum(len(v) for v in todo.values())
print(f"K={K} LP={LP:.9f} pass at c={c0}: octaves {done[0]}..{done[-1]}, flagged roots {nfl} in octaves {sorted(todo)}", flush=True)
t0 = time.time(); c = c0; nodes = 0; hist = []; minv = 9.0
while nfl and c - step >= cmin:
    c = round(c - step, 6); L = c * LP
    nxt = {}
    for j, roots in todo.items():
        r = core2m.run_roots(P, mu, j, L, np.array(roots, dtype=np.uint64), d0s[j], budget=10 ** 12)
        nodes += r['nodes']
        if r['flagged']:
            nxt[j] = [x[0] for x in r['flagged']]
            minv = min([minv] + [x[4] for x in r['flagged'] if x[1] == 1])
    hist.append([c, {j: len(v) for j, v in todo.items()}, {j: len(v) for j, v in nxt.items()}])
    print(f"  c'={c}: re-ran {sum(len(v) for v in todo.values())} roots, still flagged {sum(len(v) for v in nxt.values())} [{time.time()-t0:.0f}s]", flush=True)
    todo = nxt; nfl = sum(len(v) for v in todo.values())
ok = (nfl == 0)
Lc = c * LP
tag = os.path.basename(fn)[3:-5]
out = dict(K=K, D=None, lw=0, kernel='core2 (node_step) + core2m.dfs2c', source=o['source'], pass_file=os.path.basename(fn),
           c_pass=c0, c=c, L=Lc if (ok and full) else None, L_partial=Lc if ok else None, LP=LP, full=bool(ok and full),
           octaves=[done[0], done[-1]], cert_nodes=o.get('total_nodes', sum(oc['nodes'] for oc in o['octaves'].values())) + nodes,
           rescue=hist, rescue_roots={str(j): [x[0] for x in oc['flagged']] for j, oc in o['octaves'].items() if oc['flagged']},
           mu_cert=o['mu_cert'])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(fn)), f'lb_{tag}.json'), 'w'))
print(f"RESULT K={K}: F_mu >= {Lc:.6f} = {c} * LP on [2^-{done[-1]+1}, 2^-{done[0]}]: {'CERTIFIED' if ok else 'NOT certified'}; {'ALL of Theta: lambda(2^%d,1) >= %.6f' % (K, Lc) if (ok and full) else 'partial range'}; rescue nodes {nodes:.3e}", flush=True)
