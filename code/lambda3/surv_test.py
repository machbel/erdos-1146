import sys, json, numpy as np, time
import ub3, mpk
K = int(sys.argv[1]); fn = sys.argv[2]; c0 = float(sys.argv[3]); B = 1 << int(sys.argv[4])
c = json.load(open(fn)); pr = ub3.Prob(K)
mu = np.zeros(len(pr.cols))
for a, b, w in c['mu']:
    mu[pr.index[(b, a)]] = w
t = c['LP']; sup = pr.support(mu); sb, sa, sw = sup
Wcol = []
for a in range(K + 1):
    m = sa == a; o = np.argsort(sb[m]); Wcol.append((sb[m][o].astype(np.int64), sw[m][o].copy()))
thr = c0 * t
for i in [int(x) for x in sys.argv[5].split(',')]:
    # instrumented copy of beam2 (pure dyadic): record survivors per level
    nlim = (i + 31) // 32
    R = np.zeros((1, nlim), dtype=np.uint64); R[0, 0] = 1
    part = np.array([4.0 * Wcol[i - 1][1].sum()]) if i - 1 <= K else np.zeros(1)
    mx = 1; comp = True; t0 = time.time(); prof = []
    for l in range(2, i + 1):
        wb, wv = Wcol[i - l]
        R, part = mpk.level2(R, part, l, wb, wv, np.zeros(len(wb)), pr.P3)
        m = part < thr
        R = R[m]; part = part[m]
        prof.append(len(part))
        if len(part) > B:
            sel = np.argpartition(part, B)[:B]; R = R[sel]; part = part[sel]; comp = False
            break
        if len(part) == 0: break
    print(f"i={i}: complete={comp} max survivors={max(prof)} final={len(part) if comp else '?'} min={part.min()/t if len(part) and comp else float('nan'):.4f} t={time.time()-t0:.0f}s  profile(log2)={[round(float(np.log2(max(p,1))),1) for p in prof[::4]]}", flush=True)
