"""Test of the band hypothesis (B) (REPORT.md, section 3).  (d): floating point.

Band of M: h_b = 2^{a_b} 3^b in (M/2, M], x_b = h_b/M = 2^{-frac(log2 M - b*beta)}.
For Y = M*theta in [1, Ymax] count detected b (|| Y x_b || >= tau) and print,
for every octave [2^e, 2^(e+1)) of Y, the exact minimum of the detected
proportion (sweep over all breakpoints Y = (m +- tau)/x_b).
usage: python band.py K log2Ymax [v]     (M = 2^(K+v), tau = 1/12)
"""
import sys, math
import numpy as np
K = int(sys.argv[1]); E = int(sys.argv[2]); v = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
tau = 1.0 / 12
beta = math.log2(3)
L2 = K + v
n = int(math.floor(L2 / beta)) + 1
u = np.array([(L2 - b * beta) % 1.0 for b in range(n)])
x = 2.0 ** (-u)
Ymax = 2.0 ** E
ys = []; ds = []
for b in range(n):
    mmax = int(Ymax * x[b]) + 2
    m = np.arange(0, mmax + 1, dtype=np.float64)
    # detected iff frac in [tau, 1-tau]: becomes detected at (m+tau)/x, undetected after (m+1-tau)/x
    ys.append((m + tau) / x[b]); ds.append(np.ones(len(m), dtype=np.int8))
    ys.append((m + 1 - tau) / x[b]); ds.append(-np.ones(len(m), dtype=np.int8))
ys = np.concatenate(ys); ds = np.concatenate(ds)
o = np.argsort(ys, kind="stable"); ys = ys[o]; ds = ds[o]
cnt = np.cumsum(ds.astype(np.int64))          # count just after each event (count at Y=0 is 0)
print("# K=%d v=%.3f n=%d tau=1/12  events=%d" % (K, v, n, len(ys)))
for e in range(0, E):
    lo = np.searchsorted(ys, 2.0 ** e, side="left"); hi = np.searchsorted(ys, 2.0 ** (e + 1), side="left")
    seg = cnt[max(lo - 1, 0):hi]
    i = int(np.argmin(seg)); mn = int(seg[i])
    print("Y in [2^%d,2^%d): min detected %d/%d = %.3f  at Y~%.6f   (log2 Y / n = %.3f)"
          % (e, e + 1, mn, n, mn / n, ys[max(lo - 1, 0) + i], (e + 1) / n))
