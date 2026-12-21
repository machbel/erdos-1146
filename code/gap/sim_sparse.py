"""Sparse-digit generators on Z/2^K, large K, Monte Carlo.  (d)

T' = d random integers below 2^K with independent Bernoulli(eps/2) bits.
Test set X = {x : binary digit sum of x >= K/2}  (density about 1/2), and
Y = {x : digit sum <= K/2 - t*sqrt(K)/2}.
For random x we test whether x is covered, i.e. x - h in X for some h in T' (true subtraction
mod 2^K, with borrows).  Reported:
  lam_ub   = max_h (1/|J|) sum_{j in J} |e(h/2^j)-1|^2,  J=(K/2, K-4]  (an upper bound for the
             max-min quantity lambda restricted to T', exact arithmetic on the digits of h)
  unc      = fraction of x outside X that are NOT covered by X + T'.
The theorem (Lemma S / Theorem A) concerns ALL sets; this only illustrates the transition at
eps*log d ~ 1 on the majority set, which is the natural candidate for a non-expanding set.
usage: python sim_sparse.py [K] [d] [samples]
"""
import sys, math, random
random.seed(5)
K = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
d = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
NS = int(sys.argv[3]) if len(sys.argv) > 3 else 400
Q = 1 << K
MASK = Q - 1

def sparse(beta):
    h = 0
    for i in range(K):
        if random.random() < beta:
            h |= 1 << i
    return h

def lam_ub(h):
    tot = 0.0
    lo, hi = K // 2 + 1, K - 4
    for j in range(lo, hi + 1):
        r = h & ((1 << j) - 1)
        # fractional part r/2^j, computed from the top 53 bits below position j
        sh = max(0, j - 60)
        fr = (r >> sh) / float(1 << (j - sh))
        tot += 4 * math.sin(math.pi * fr) ** 2
    return tot / (hi - lo + 1)

print(f"K={K}, d={d}, log d={math.log(d):.2f}, samples={NS}")
print(" eps    eps*logd  lam_ub   uncovered fraction of the complement of X")
for c in [1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1, 2, 4]:
    eps = c / math.log(d)
    T = [sparse(eps / 2) for _ in range(d)]
    lam = max(lam_ub(h) for h in T[:300])
    unc = 0; tot = 0
    while tot < NS:
        x = random.getrandbits(K)
        if 2 * bin(x).count("1") >= K:
            continue
        tot += 1
        cov = False
        for h in T:
            if 2 * bin((x - h) & MASK).count("1") >= K:
                cov = True; break
        unc += (not cov)
    print(f" {eps:.4f}  {c:5.2f}    {lam:.3f}    {unc/tot:.3f}")
