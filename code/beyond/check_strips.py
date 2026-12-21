"""Exact check (d) of the lattice claims in the proof of Proposition 12 (Steps 1-4), for the periodicity width
W(T) = max(1, floor(log_3(3T/4)))  (for which hypothesis K(W) holds with constant 1/8 by 2-adic / 3-adic periodicity).

For theta rational and M = 2^K:
  * components of U = {||h theta|| < 1/12} by flood fill; apex m_i = minimum, g_i = h(m_i), E_i = signed residue / g_i (Lemma 5);
  * Step 1: k_i odd if a_i >= 1, 3 !| k_i if b_i >= 1; lower neighbours of apices are detected; #components <= 2D+1;
  * sizes s_i = log(H_i/g_i), H_i = min(M, rho/|E_i|); large means s_i >= S = 3 W(L) + 3;
  * Step 2: every column j <= w of Left_i (resp. Below_i) contains >= T/8 detected points, and detection there is
            exactly ||3^t k_i / 2^j|| >= 1/8  =>  detected (resp. ||2^t k_i/3^j|| >= 1/9 => detected);
  * Step 3: Left strips of distinct large components are disjoint; same for Below strips;
  * Step 4: at most one large component has its apex in the box {a <= Q0, b <= Q0}, Q0 = W(sqrt(L)/3).
Membership and residues are exact (Fractions); s_i uses floating logarithms only to compare with thresholds.
"""
import math, random, sys
from fractions import Fraction as F
RHO = F(1, 12)
def W(T): return max(1, int(math.floor(math.log(max(3 * T / 4, 1.0), 3) + 1e-12)))
def sres(x):
    m = (2 * x.numerator + x.denominator) // (2 * x.denominator); return x - m
def analyse(theta, K):
    M = 1 << K; L = K * math.log(2)
    pts = {}
    b = 0
    while 3**b <= M:
        a = 0
        while 2**a * 3**b <= M:
            pts[(a, b)] = sres(2**a * 3**b * theta); a += 1
        b += 1
    U = {p for p, e in pts.items() if abs(e) < RHO}; D = len(pts) - len(U)
    seen = set(); comps = []
    for p in sorted(U):
        if p in seen: continue
        stack = [p]; seen.add(p); comp = [p]
        while stack:
            a, b = stack.pop()
            for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if q in U and q not in seen: seen.add(q); stack.append(q); comp.append(q)
        comps.append(comp)
    assert len(comps) <= 2 * D + 1
    S = 3 * W(L) + 3; Q0 = W(math.sqrt(L) / 3)
    large = []
    for comp in comps:
        a0 = min(a for a, b in comp); b0 = min(b for a, b in comp)
        assert (a0, b0) in comp                                  # the minimum is in the component
        g = 2**a0 * 3**b0; E = pts[(a0, b0)] / g; k = g * theta - g * E
        assert k.denominator == 1; k = int(k)
        if a0 >= 1:
            assert k % 2 == 1 and abs(pts[(a0 - 1, b0)]) >= RHO
        if b0 >= 1:
            assert k % 3 != 0 and abs(pts[(a0, b0 - 1)]) >= RHO
        Hi = M if E == 0 else min(F(M), RHO / abs(E)); s = math.log(Hi / g)
        # item 2 of Lemma 5: the component is exactly the triangle
        tri = {(a, b) for (a, b) in pts if a >= a0 and b >= b0 and 2**a * 3**b * abs(E) < RHO}
        assert tri == set(comp)
        if s >= S: large.append((a0, b0, k, s, E))
    inbox = [c for c in large if c[0] <= Q0 and c[1] <= Q0]
    assert len(inbox) <= 1
    left_owner = {}; below_owner = {}; stats = 0
    for idx, (a0, b0, k, s, E) in enumerate(large):
        T = int(s / (2 * math.log(3))); T2 = int(s / (2 * math.log(2)))
        w2 = min(a0, W(T)); w3 = min(b0, W(T2))
        for j in range(1, w2 + 1):
            cnt = 0
            for t in range(T):
                q = (a0 - j, b0 + t); assert q in pts
                assert q not in left_owner or left_owner[q] == idx; left_owner[q] = idx
                good = abs(sres(F(3**t * k, 2**j))) >= F(1, 8)
                if good: assert abs(pts[q]) >= RHO
                cnt += abs(pts[q]) >= RHO
            assert 8 * cnt >= T, ("left", a0, b0, j, cnt, T); stats += 1
        for j in range(1, w3 + 1):
            cnt = 0
            for t in range(T2):
                q = (a0 + t, b0 - j); assert q in pts
                assert q not in below_owner or below_owner[q] == idx; below_owner[q] = idx
                good = abs(sres(F(2**t * k, 3**j))) >= F(1, 9)
                if good: assert abs(pts[q]) >= RHO
                cnt += abs(pts[q]) >= RHO
            assert 6 * cnt >= T2, ("below", a0, b0, j, cnt, T2); stats += 1
    return len(comps), len(large), stats, D

if __name__ == '__main__':
    rnd = random.Random(2); tot = [0, 0, 0]; n = 0
    for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 120):
        K = rnd.choice([80, 120, 160])
        kind = rnd.randrange(5)
        a = rnd.randrange(0, K // 2); b = rnd.randrange(0, int(K / 3.2)); g = 2**a * 3**b
        base = F(rnd.randrange(1, g + 1), g)
        if kind == 0:   theta = base
        elif kind == 1: theta = base + F(1, 2**rnd.randrange(K // 2, K + 4))
        elif kind == 2: theta = base + F(rnd.choice([1, -1]), 3**rnd.randrange(K // 4, int(K / 1.5)))
        elif kind == 3: theta = F(rnd.randrange(1, 2**20), 2**K) + F(1, 2**rnd.randrange(4, K // 2)) + F(1, 3**rnd.randrange(3, K // 3))
        else:           theta = F(1, 2**rnd.randrange(1, K)) + F(1, 2**rnd.randrange(1, K)) * rnd.randrange(0, 2)
        theta = theta % 1
        if theta > F(1, 2): theta = 1 - theta
        if theta < F(1, 2**K): continue
        c, l, s, D = analyse(theta, K); n += 1
        tot[0] += c; tot[1] += l; tot[2] += s
    print(f"{n} frequencies: {tot[0]} components (all triangles, apex arithmetic ok), {tot[1]} large components, "
          f"{tot[2]} strip columns checked (>= T/8 detected, strips disjoint, at most one large apex in the box): no failure")
