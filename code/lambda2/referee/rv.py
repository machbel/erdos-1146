import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import core2
from core import Problem
from verify import load_mu
fn, s, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
js = None
if len(sys.argv) > 4: js = [int(x) for x in sys.argv[4].split(',')]
cert = json.load(open(fn)); K = cert['K']; L = cert['L']
P = Problem(K, 0); mu = load_mu(P, cert['mu_cert'])
ok = True; nodes = 0; t0 = time.time()
for j in (js or range(1, K)):
    r = core2.certify_octave(P, mu, j, L, D=None, s=s, seed=seed)
    ok &= r['certified']; nodes += r['nodes']
    print(j, r['certified'], r['nodes'], r['unresolved'], r['bad'], r['violator'], f"{time.time()-t0:.0f}s", flush=True)
print("RESULT", os.path.basename(fn), "L", L, "certified", ok, "nodes", nodes, flush=True)
sys.exit(0 if ok else 1)
