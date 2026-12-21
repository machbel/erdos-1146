import json, sys, time, numpy as np
from core import Problem
import core
def load_mu(P, lst):
    pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
    mu = np.zeros(P.nT)
    for a, b, w in lst: mu[pos[(a, b)]] = w
    return mu
if __name__ == '__main__':
    for K in (24,):
        c = json.load(open(f'certs/cert_K{K}_w0.json'))
        P = Problem(K, 0)
        mu = load_mu(P, c['mu_cert'])
        for fac in (1.0, 0.9, 0.7):
            t = time.time(); r = P.bnb(mu, fac * c['L'])
            print(f"  CLOW={core.CLOW} K={K} L={fac}*Lcert: certified={r['certified']} nodes={r['nodes']} {time.time()-t:.1f}s", flush=True)
