"""K2, one full period of 3^n mod 2^j.  (d)
For each j:
 (A) pi_j(C) = min over pairs of DISTINCT runs (tau=1/8) whose starts are at cyclic
     distance d <= C*j of log2(|e1|*|e2|)/j, e = signed residue at the run start.
     The abc conjecture (Prop. Q4) predicts liminf >= 1 - o(1).
 (B) the window of length ceil(C*j) with fewest detected terms: its run lengths, the
     depths log2|e_start|/j, and the two longest runs (sum compared with j*log_3 2).
usage: python depth_pairs.py jmin jmax [C]"""
import sys, math
import numpy as np

def period_seq(j):
    L = 1 << (j-2)
    mask = np.uint64((1 << j) - 1)
    a = np.empty(L, dtype=np.uint64); a[0] = 1
    n = 1; mult = 3
    while n < L:
        a[n:2*n] = (a[:n] * np.uint64(mult % (1 << j))) & mask
        mult = (mult*mult) % (1 << j); n *= 2
    return a

def main(jmin, jmax, C):
    tau_shift = 3   # tau = 1/8
    for j in range(jmin, jmax+1):
        a = period_seq(j); L = len(a)
        half = np.uint64(1 << (j-1)); Q = 1 << j
        e = a.astype(np.int64); e[a >= half] -= Q
        ae = np.abs(e)
        good = ae < (Q >> tau_shift)
        start = good & ~np.roll(good, 1)
        W = math.ceil(C*j)
        # (A)
        idx = np.nonzero(start)[0]
        le = np.log2(ae[idx].astype(np.float64))
        thr = 0.8*j
        sel = le < thr
        ti = idx[sel]; tl = le[sel]; n = len(ti)
        best = (9e9, None)
        if n > 1:
            for s in range(1, min(n, 400)):
                d = (np.roll(ti, -s) - ti) % L
                ok = d <= W
                if not ok.any(): break
                v = np.where(ok, tl + np.roll(tl, -s), 9e9)
                m = int(np.argmin(v))
                if v[m] < best[0]:
                    best = (float(v[m]), (int(ti[m]), int(d[m])))
        piA = best[0]/j
        info = ""
        if best[1]:
            t1, d = best[1]
            e1 = int(e[t1]); e2 = int(e[(t1+d) % L])
            m = (e1*3**d - e2) // Q
            assert e1*3**d - m*Q == e2 and m != 0
            # merit: 2^j <= K |e1 e2|^(1+eps) |m|^eps ; print bits
            info = f"d={d} e1={e1} e2={e2} log2|m|={math.log2(abs(m)):.1f}"
        # (B) worst window
        cs = np.concatenate(([0], np.cumsum(~good)))
        ext = np.concatenate((cs, cs[1:W+1] + cs[-1]))
        cnt = ext[W:W+L] - ext[:L]
        w0 = int(np.argmin(cnt)); bad = int(cnt[w0])
        g = [bool(good[(w0+i) % L]) for i in range(W)]
        runs = []; i = 0
        while i < W:
            if g[i]:
                s = i
                while i < W and g[i]: i += 1
                runs.append((i-s, math.log2(abs(int(e[(w0+s) % L])))/j))
            else: i += 1
        rl = sorted((r for r, _ in runs), reverse=True)
        two = rl[0] + (rl[1] if len(rl) > 1 else 0)
        deep = sum(1 for r, dp in runs if dp < 0.5)
        print(f"j={j} C={C} | (A) pi={piA:.3f} [{info}] | (B) W={W} bad={bad} prop={bad/W:.3f} "
              f"runs={len(runs)} lengths={rl[:8]} two_longest={two} j*log3(2)={j*math.log(2)/math.log(3):.1f} "
              f"runs_with_depth<j/2: {deep}", flush=True)

if __name__ == "__main__":
    jmin = int(sys.argv[1]); jmax = int(sys.argv[2])
    C = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    main(jmin, jmax, C)
