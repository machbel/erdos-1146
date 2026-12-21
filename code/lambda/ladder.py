"""Certified lower bounds from a stored measure: for the LP measure mu stored in certs/cert_K{K}_w{lw}.json, try to
certify F_mu >= c * LP for each factor c (increasing), within a node budget.  A success is a certified lower bound
for lambda(2^K, 2^lw); it is appended to results_ladder.jsonl and stored in certs/ladder_K{K}_w{lw}.json.
usage: python ladder.py K lw c1,c2,... MAXNODES"""
import sys, os, json, time
import numpy as np
from core import Problem

HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    K = int(sys.argv[1]); lw = int(sys.argv[2])
    factors = [float(x) for x in sys.argv[3].split(',')]
    max_nodes = float(sys.argv[4])
    cert = json.load(open(os.path.join(HERE, 'certs', f'cert_K{K}_w{lw}.json')))
    P = Problem(K, lw)
    pos = {(a, b): i for i, (h, a, b) in enumerate(P.T)}
    mu = np.zeros(P.nT)
    for a, b, w in cert['mu_lp']:
        mu[pos[(a, b)]] = w
    best = None
    for c in factors:
        L = c * cert['LP']; t0 = time.time()
        r = P.bnb(mu, L, max_nodes=max_nodes, max_viol=1)
        print(f"K={K} w=2^{lw} c={c} L={L:.6f} roots {r['roots_done']}/{r['roots']} nodes={r['nodes']} "
              f"viol={len(r['violators'])} certified={r['certified']} [{time.time()-t0:.0f}s]", flush=True)
        if not r['certified']:
            break
        best = dict(K=K, lw=lw, L=L, c=c, U=cert['U'], LP=cert['LP'], cert_nodes=r['nodes'], d0=r['d0'], dmax=r['dmax'])
    if best:
        with open(os.path.join(HERE, 'results_ladder.jsonl'), 'a') as f:
            f.write(json.dumps(best) + '\n')
        out = dict(best); out['mu_cert'] = cert['mu_lp']; out['nu'] = cert['nu']; out['nT'] = cert['nT']
        with open(os.path.join(HERE, 'certs', f'ladder_K{K}_w{lw}.json'), 'w') as f:
            json.dump(out, f)
