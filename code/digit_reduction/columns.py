"""Exact test of the column hypotheses K2 / K3 (REPORT.md, section 3).

K2 at level j: the cyclic sequence x_n = 3^n mod 2^j (period 2^(j-2)); n is
"detected" if 2^j/8 <= x_n <= 7*2^j/8.  Because every odd k is +-3^m mod 2^j,
min over odd k of #{t<T : ||k 3^t / 2^j|| >= 1/8} = min over cyclic windows.
K3 at level j: x_n = 2^n mod 3^j (period 2*3^(j-1)), detected if
3^j <= 9 x_n <= 8*3^j.
Output per level: period, longest undetected cyclic run, and for each C the
minimum number of detected terms in a cyclic window of length ceil(C*j).
usage: python columns.py 2|3 jmin jmax
"""
import sys, math
import numpy as np
from numba import njit

@njit(cache=True)
def scan(g, mod, lo, hi, period, Ts):
    nT = len(Ts)
    Tmax = 0
    for i in range(nT):
        if Ts[i] > Tmax: Tmax = Ts[i]
    buf = np.zeros(Tmax, dtype=np.uint8)
    cnt = np.zeros(nT, dtype=np.int64)
    best = np.full(nT, 1 << 60, dtype=np.int64)
    x = np.uint64(1); G = np.uint64(g); Mo = np.uint64(mod)
    run = 0; longest = 0; first_run = -1
    total = period + Tmax
    for n in range(total):
        d = 1 if (x >= lo and x <= hi) else 0
        if n < period:
            if d == 0:
                run += 1
                if run > longest: longest = run
            else:
                if first_run < 0: first_run = run
                run = 0
        pos = n % Tmax
        for i in range(nT):
            T = Ts[i]
            if n >= T:
                cnt[i] -= buf[(n - T) % Tmax]
            cnt[i] += d
            if n >= T - 1 and cnt[i] < best[i]:
                best[i] = cnt[i]
        buf[pos] = d
        x = (x * G) % Mo
    if first_run >= 0 and run + first_run > longest:
        longest = run + first_run          # cyclic wrap
    return longest, best

def main():
    p = int(sys.argv[1]); j0 = int(sys.argv[2]); j1 = int(sys.argv[3])
    Cs = [1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]
    print("# base", p, " C =", Cs, flush=True)
    for j in range(j0, j1 + 1):
        if p == 2:
            mod = 1 << j; g = 3; period = 1 << (j - 2)
            lo = mod // 8; hi = 7 * (mod // 8)
        else:
            mod = 3 ** j; g = 2; period = 2 * 3 ** (j - 1)
            lo = -(-mod // 9); hi = 8 * mod // 9
        Ts = np.array([math.ceil(C * j) for C in Cs], dtype=np.int64)
        if Ts.max() >= period: continue
        longest, best = scan(g, mod, lo, hi, period, Ts)
        props = " ".join("%d/%d=%.3f" % (b, T, b / T) for b, T in zip(best, Ts))
        print("j=%d period=%d longest_run=%d (%.3f j)  min windows: %s"
              % (j, period, longest, longest / j, props), flush=True)
main()
