"""Wrap statistics of the orbit 3^n mod 2^j (REPORT.md, Section 6).

A time n is a *wrap* if ||3^n/2^j|| > 1/6, i.e. the balanced ternary digit
w_n of the orbit point is non-zero.  Every odd k is +-3^m mod 2^j, so maxima
over cyclic windows of this one sequence are maxima over all odd numerators.

For each level j the program prints
  L_q  = longest cyclic window that contains fewer than q wraps (q = 1..QMAX),
  R_q  = largest total length of q wrap-free runs that lie in one window of
         length <= CWIN*j (q = 1..4; runs are maximal wrap-free intervals).
usage: python wraps.py jmin jmax
"""
import sys, math
import numpy as np
from numba import njit

QMAX = 8
RB = 4096

@njit(cache=True)
def scan(j, steps, win):
    mod = np.uint64(1) << np.uint64(j)
    mask = mod - np.uint64(1)
    lo = (np.uint64(1) << np.uint64(j)) // np.uint64(6)        # x*6 > 2^j  <=> x > lo
    hi = (np.uint64(5) * (np.uint64(1) << np.uint64(j))) // np.uint64(6)  # x*6 < 5*2^j <=> x <= hi
    last = np.full(QMAX + 1, -1, dtype=np.int64)   # last[0] newest wrap time
    L = np.zeros(QMAX + 1, dtype=np.int64)
    runs = np.zeros(RB, dtype=np.int64)            # ring buffer of run lengths
    nr = 0
    R = np.zeros(5, dtype=np.int64)
    top = np.zeros(4, dtype=np.int64)
    x = np.uint64(1)
    three = np.uint64(3)
    for n in range(steps):
        if x > lo and x <= hi:
            # wrap at time n
            if last[0] >= 0:
                g = n - last[0] - 1
                runs[nr % RB] = g
                nr += 1
                # windows ending just before this wrap: collect runs backwards
                for q in range(4):
                    top[q] = 0
                span = 0
                m = 0
                while m < nr and m < RB:
                    gg = runs[(nr - 1 - m) % RB]
                    if span + gg > win:
                        break
                    span += gg + 1
                    # insert gg into top-4
                    v = gg
                    for q in range(4):
                        if v > top[q]:
                            tmp = top[q]; top[q] = v; v = tmp
                    m += 1
                s = 0
                for q in range(4):
                    s += top[q]
                    if s > R[q + 1]:
                        R[q + 1] = s
            for q in range(1, QMAX + 1):
                if last[q - 1] >= 0:
                    d = n - last[q - 1] - 1
                    if d > L[q]:
                        L[q] = d
            for q in range(QMAX, 0, -1):
                last[q] = last[q - 1]
            last[0] = n
        x = (x * three) & mask
    return L, R

if __name__ == "__main__":
    jmin, jmax = int(sys.argv[1]), int(sys.argv[2])
    CWIN = 4
    print("# j  L_1..L_%d | R_1..R_4 (window %dj) | 0.6309j" % (QMAX, CWIN))
    for j in range(jmin, jmax + 1):
        period = 1 << (j - 2)
        steps = period + 64 * j * QMAX
        L, R = scan(j, steps, CWIN * j)
        print(j, " ".join(str(int(v)) for v in L[1:]), "|",
              " ".join(str(int(v)) for v in R[1:]), "| %.1f" % (j * math.log(2) / math.log(3)),
              flush=True)
