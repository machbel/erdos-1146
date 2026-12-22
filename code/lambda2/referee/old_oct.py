import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import verify2
from core import Problem
from verify import load_mu
fn, jmin = sys.argv[1], int(sys.argv[2])
cert = json.load(open(fn)); K = cert['K']; L = cert['L']
P = Problem(K, 0); mu = load_mu(P, cert['mu_cert'])
t0 = time.time(); allok = True; tn = 0
for j in range(K - 1, jmin - 1, -1):
    ok, n = verify2.old_octave(P, mu, j, L, None)
    allok &= ok; tn += n
    print(j, ok, n, f"{time.time()-t0:.0f}s", flush=True)
print("OLD KERNEL", os.path.basename(fn), "octaves", jmin, "..", K - 1, "certified", allok, "nodes", tn)
