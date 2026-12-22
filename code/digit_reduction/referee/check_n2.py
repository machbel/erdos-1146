"""Referee check of the unconditional lattice claims in Theorem N2 part 1
(Steps 0, 2, 3, 4 of REPORT.md Section 2.3).  Exact integer arithmetic for
residues; floats only for logs."""
import sys, math, random
from fractions import Fraction
from collections import defaultdict
LOG2, LOG3 = math.log(2), math.log(3); BETA = LOG3/LOG2

def flog(fr):  # log of positive Fraction
    return math.log(fr.numerator) - math.log(fr.denominator)

def analyse(p, q, K, rho, C0, stats, tag=""):
    M = 1 << K; L = K*LOG2
    und = {}; D = 0
    b = 0; p3 = 1
    while p3 <= M:
        x = (p3*p) % q; h = p3; a = 0
        while h <= M:
            r = x if 2*x <= q else x - q       # signed residue numerator
            if abs(r)*rho.denominator < rho.numerator*q: und[(a, b)] = r
            else: D += 1
            x = (2*x) % q; h *= 2; a += 1
        p3 *= 3; b += 1
    seen = set(); comps = []
    for P in und:
        if P in seen: continue
        st = [P]; seen.add(P); pts = []
        while st:
            (a, b) = st.pop(); pts.append((a, b))
            for Q in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if Q in und and Q not in seen: seen.add(Q); st.append(Q)
        comps.append(pts)
    fails = []
    def chk(c, msg):
        if not c: fails.append(msg)
    info = []
    chk(len(comps) <= 2*D+1, "ncomp>2D+1")
    for pts in comps:
        a0 = min(a for a, _ in pts); b0 = min(b for _, b in pts)
        chk((a0, b0) in und and (a0, b0) in set(pts), "apex not min")
        g = (1 << a0)*3**b0
        E = Fraction(und[(a0, b0)], q)/g
        k = Fraction(p, q)*g - E*g
        chk(k.denominator == 1, "k not integer"); k = int(k)
        if a0 >= 1: chk(k % 2 == 1, "k even")
        if b0 >= 1: chk(k % 3 != 0, "3|k")
        if E == 0: s = math.log(M) - math.log(g)
        else:
            Hi = min(Fraction(M), rho/abs(E)); s = flog(Hi/g)
        chk(len(pts) <= 3*(s+1)**2, "size bound")
        S = set(pts)
        # triangle structure
        cnt_in = 0
        for (a, b) in pts:
            chk((a-a0)*LOG2+(b-b0)*LOG3 <= s+1e-9, "outside triangle")
        y = 0
        while y*LOG3 < s - 1e-9:
            x = 0
            while x*LOG2 + y*LOG3 < s - 1e-9:
                chk((a0+x, b0+y) in S, "missing interior pt"); x += 1
            y += 1
        info.append(dict(a=a0, b=b0, s=s, S=S, n=len(pts), g=g))
    S0 = 4.4*C0
    large = [c for c in info if c['s'] >= S0]
    for c in large:
        s = c['s']
        c['T'] = int(s/(2*LOG3)); c['Tp'] = int(s/(2*LOG2))
        c['W'] = c['T']//C0; c['Wp'] = c['Tp']//C0
        chk(c['T'] >= 2*C0 and c['W'] >= 2, "T,W lower bounds")
        chk(c['T'] >= s/(3*LOG3) and 3*(s+1)**2 <= 3.3*s*s, "Step0 numeric")
        c['lf'] = c['a'] >= c['W']; c['bf'] = c['b'] >= c['Wp']
        c['corner'] = not c['lf'] and not c['bf']
        if c['lf']:
            c['Left'] = set((c['a']-j, c['b']+t) for j in range(1, c['W']+1) for t in range(c['T']))
            chk(c['n'] <= 3.3*s*s <= 73*C0*c['W']*c['T'], "eq (1) left")
        if c['bf']:
            c['Below'] = set((c['a']+t, c['b']-j) for j in range(1, c['Wp']+1) for t in range(c['Tp']))
            chk(c['n'] <= 73*C0*c['Wp']*c['Tp'], "eq (1) below")
    stats['large'] += len(large)
    # Step 2 + Step 3, left
    for side in ('lf', 'bf'):
        key = 'Left' if side == 'lf' else 'Below'
        fr = sorted([c for c in large if c[side]], key=lambda c: -c['s'])
        stats[side] += len(fr)
        for i in range(len(fr)):
            for j in range(i+1, len(fr)):
                pp, qq = fr[i], fr[j]
                if pp[key] & qq[key]:
                    stats['overlap_'+side] += 1
                    if side == 'lf':
                        chk(pp['a'] != qq['a'], "same column")
                        lo, hi = (pp, qq) if pp['a'] < qq['a'] else (qq, pp)
                        chk(hi['W'] >= lo['Tp']+2, "Step2 W_q>=T_p'+2")
                        chk(hi['s'] > C0*BETA*lo['s'], "Step2 s ratio")
                        chk(hi['a']-hi['W']+1 <= lo['a'] <= hi['a']-1, "Step2 a range")
                    else:
                        chk(pp['b'] != qq['b'], "same row")
                        lo, hi = (pp, qq) if pp['b'] < qq['b'] else (qq, pp)
                        chk(hi['Wp'] >= lo['T']+2, "Step2' W'_q>=T_p+2")
                        chk(hi['s'] > C0/BETA*lo['s'], "Step2' s ratio")
                        chk(hi['b']-hi['Wp']+1 <= lo['b'] <= hi['b']-1, "Step2' b range")
        sel = []; assigned = defaultdict(int)
        for c in fr:
            hit = [k for k, c2 in enumerate(sel) if c[key] & c2[key]]
            if not hit: sel.append(c); continue
            stats['nonsel_'+side] += 1
            for k in hit:   # claim holds for every selected strip it meets
                c2 = sel[k]
                chk(c2['s'] >= c['s'], "selected smaller")
                if side == 'lf':
                    W, T = c2['W'], c2['T']
                    for (a, b) in c['S']:
                        chk(c2['a']-W+1 <= a <= c2['a']+2*W-3, "Step3 col box")
                        chk(c2['b']-0.64*W < b < c2['b']+T+1.27*W, "Step3 row box")
                else:
                    W, T = c2['Wp'], c2['Tp']
                    for (a, b) in c['S']:
                        chk(c2['b']-W+1 <= b <= c2['b']+2*W-3, "Step3' row box")
                        chk(c2['a']-1.59*W < a < c2['a']+T+3.17*W, "Step3' col box")
            assigned[hit[0]] += c['n']
        for k, tot in assigned.items():
            W, T = (sel[k]['W'], sel[k]['T']) if side == 'lf' else (sel[k]['Wp'], sel[k]['Tp'])
            chk(tot <= 9*W*T, "Step3 9WT")
    # Step 4
    cor = sorted([c for c in large if c['corner']], key=lambda c: c['s'])
    stats['corner'] += len(cor)
    if len(cor) >= 2: stats['multi_corner'] += 1
    for c in cor: chk(math.log(c['g']) < 1.108*c['s']/C0, "corner log g")
    for i in range(len(cor)-1):
        chk(cor[i+1]['s'] >= 4.4*cor[i]['s'], "Step4 ratio")
        stats['min_corner_ratio'] = min(stats.get('min_corner_ratio', 1e9), cor[i+1]['s']/cor[i]['s'])
    if len(cor) >= 2:
        s0 = cor[-1]['s']
        chk(sum(c['n'] for c in cor[:-1]) < 0.2*s0*s0, "Step4 sum")
    stats['thetas'] += 1
    if fails:
        stats['FAIL'] += 1
        print("FAIL", tag, sorted(set(fails)))
    return info, D

def rand_theta(K, rng, mode):
    """returns p,q"""
    if mode == 0:      # chain sum  sum eps_r / h_r
        R = rng.randint(2, 6); a = rng.randint(0, K//6); b = rng.randint(0, K//10)
        th = Fraction(0)
        for r in range(R):
            th += Fraction(rng.choice([1, -1])*rng.choice([1, 1, 1, 5, 7]), (1 << a)*3**b)
            a += rng.choice([0, 0, rng.randint(1, 8), rng.randint(20, K//4)])
            b += rng.choice([0, 0, rng.randint(1, 5), rng.randint(10, K//8)])
            if a + b*BETA > K: break
        return th.numerator, th.denominator
    if mode == 1:      # designed overlap: (2^d+1)/2^(a+d)3^b + tiny
        d = rng.randint(41, 60); a = rng.randint(0, 60); b = rng.randint(0, 40)
        th = Fraction((1 << d)+1, (1 << (a+d))*3**b)
        if rng.random() < .7: th += Fraction(rng.choice([1, -1]), 1 << rng.randint(K-40, K+30))
        return th.numerator, th.denominator
    if mode == 2:      # designed below overlap: (3^d+1)/2^a3^(b+d) + tiny
        d = rng.randint(26, 40); a = rng.randint(0, 60); b = rng.randint(0, 40)
        th = Fraction(3**d+rng.choice([1, 2]), (1 << a)*3**(b+d))
        if rng.random() < .7: th += Fraction(rng.choice([1, -1]), 1 << rng.randint(K-40, K+30))
        return th.numerator, th.denominator
    if mode == 3:      # small corner apex with multi-scale: two corner comps
        a1, b1 = rng.randint(0, 3), rng.randint(0, 2)
        th = Fraction(rng.choice([1, 5, 7]), (1 << a1)*3**b1)
        a2 = rng.randint(30, K//3); b2 = rng.randint(0, K//6)
        th += Fraction(rng.choice([1, -1]), (1 << a2)*3**b2)
        th += Fraction(rng.choice([0, 1, -1]), 1 << rng.randint(K//2, K+20))
        th = th % 1
        return th.numerator, th.denominator
    # random k / 2^a 3^b
    a = rng.randint(1, K//2); b = rng.randint(0, K//4)
    k = rng.getrandbits(rng.randint(1, 64)) | 1
    return k, (1 << a)*3**b

if __name__ == "__main__":
    K = int(sys.argv[1]); n = int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed); stats = defaultdict(int)
    for it in range(n):
        mode = it % 5
        p, q = rand_theta(K, rng, mode)
        if p % q == 0: continue
        for rho in (Fraction(1, 4), Fraction(1, 12)):
            for C0 in (6,):
                analyse(p % q, q, K, rho, C0, stats, tag=f"K={K} it={it} mode={mode} rho={rho}")
    print(dict(stats))
