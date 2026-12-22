# independent point search for a violation F(theta) < L (exact residues, float sin; no project code)
import json, math, sys, random
import numpy as np
random.seed(5)
for f in sys.argv[1:]:
    c = json.load(open(f)); K = c['K']; L = c['L']
    hs = [(1 << a) * 3 ** b for a, b, w in c['mu_cert']]; ws = np.array([w for a, b, w in c['mu_cert']]); ws = ws / ws.sum()
    assert all(h <= 1 << K for h in hs) and (ws > 0).all()
    pts = set()
    for q in range(2, 260):
        for p in range(1, q // 2 + 1):
            if math.gcd(p, q) == 1: pts.add((p, q))
    for i in range(1, K + 1):
        for k in ([1, 3, 5, 7, 9, 11, 13, 15] + [random.randrange(1, 1 << (i - 1)) | 1 for _ in range(40)] if i > 1 else [1]):
            if k < (1 << (i - 1)) + 1 and k <= 1 << (i - 1): pts.add((k, 1 << i))
    for j in range(1, 40):
        for k in [1, 2, 4, 5, 7, 8] + [random.randrange(1, 3 ** j // 2 + 1) for _ in range(40)]:
            if 2 * k <= 3 ** j and k * (1 << K) >= 3 ** j: pts.add((k, 3 ** j))
    # perturbations by multiples of 2^-(K+3)
    base = list(pts); Q = 1 << (K + 3)
    for p, q in random.sample(base, 6000):
        for t in (-16, -8, -4, -2, -1, 1, 2, 4, 8, 16, 3, -3, 5, -5):
            pp = p * Q + t * q; qq = q * Q
            if pp * (1 << K) >= qq and 2 * pp <= qq: pts.add((pp, qq))
    pts = [pq for pq in pts if pq[0] * (1 << K) >= pq[1] and 2 * pq[0] <= pq[1]]
    best = (9, None)
    for p, q in pts:
        x = np.array([((h * p) % q) / q for h in hs])
        F = float((ws * 4 * np.sin(np.pi * x) ** 2).sum())
        if F < best[0]: best = (F, (p, q))
    print(f, "points", len(pts), "min F", best[0], "L", L, "min-L", best[0] - L, "at", best[1][0] / best[1][1], "VIOLATION" if best[0] < L else "ok", flush=True)
