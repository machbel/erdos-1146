import sys, json, time
import numpy as np
from core import Problem
import core2
from verify import load_mu
K = int(sys.argv[1]); c = float(sys.argv[2]); key = sys.argv[3] if len(sys.argv) > 3 else 'mu_cert'
cert = json.load(open(f'certs_old/cert_K{K}_w0.json'))
P = Problem(K, 0); mu = load_mu(P, cert[key]); L = c * cert['LP']
t0 = time.time(); tot = 0; out = []
for j in range(1, K):
    r = core2.certify_octave(P, mu, j, L, max_nodes=3e9, budget=10**8)
    tot += r['nodes']; out.append((j, r['nodes'], r['certified']))
print(f"K={K} c={c} L={L:.5f}: nodes={tot:.3e} time={time.time()-t0:.0f}s")
print(' '.join(f"{j}:{n:.1e}{'' if ok else '!'}" for j, n, ok in out))
