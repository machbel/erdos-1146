"""tree size and speed: core.py (old) against core2.py (new) on a stored certificate.  usage: cmp_kernels.py K [cmid] [eps0] [old]"""
import sys, json, time, math
import numpy as np
from core import Problem
import core2
from verify import load_mu
K = int(sys.argv[1]); cmid = float(sys.argv[2]) if len(sys.argv) > 2 else core2.CMID
eps0 = float(sys.argv[3]) if len(sys.argv) > 3 else core2.EPS0
cert = json.load(open(f'certs_old/cert_K{K}_w0.json'))
P = Problem(K, 0); mu = load_mu(P, cert['mu_cert']); L = cert['L']
core2.certify_octave(Problem(12, 0), np.ones(Problem(12, 0).nT), 3, 0.1)   # compile
t0 = time.time(); tot = 0; ok = True
for j in range(1, K):
    r = core2.certify_octave(P, mu, j, L, cmid=cmid, eps0=eps0)
    tot += r['nodes']; ok &= r['certified']
    if not r['certified']: print('   fail', r)
t1 = time.time() - t0
print(f"K={K} L={L:.6f} new kernel cmid={cmid} eps0={eps0}: certified={ok} nodes={tot} time={t1:.1f}s  {tot/t1:.3g} nodes/s", flush=True)
if len(sys.argv) > 4:
    t0 = time.time(); r = P.bnb(mu, L); t1 = time.time() - t0
    print(f"   old kernel: certified={r['certified']} nodes={r['nodes']} time={t1:.1f}s  {r['nodes']/t1:.3g} nodes/s")
