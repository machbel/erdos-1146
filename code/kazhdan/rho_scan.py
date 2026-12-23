r"""rho_q = max over r in (Z/q) \ {0} of Re eta_{G_q}(r), G_q = <2,3> mod q, gcd(q,6)=1.

eta_{G}(r) = |G|^{-1} sum_{g in G} e(g r / q).  Computed for all r by one FFT of the
indicator of G.  Non-units r are included (they give eta of a divisor q' | q, which is
the same quantity for q'), so rho_q here = max over all d | q, d > 1.

usage: python rho_scan.py QMIN QMAX STEP OFFSET OUT
  scans q in [QMIN, QMAX) with q % STEP == OFFSET (for splitting across processes).
"""
import sys
import numpy as np


def subgroup(q):
    # powers of 2
    p2 = [1]
    x = 2 % q
    while x != 1:
        p2.append(x)
        x = (x * 2) % q
    p2 = np.array(p2, dtype=np.int64)
    s2 = set(p2.tolist())
    parts = [p2]
    t = 3 % q
    while t not in s2:
        parts.append((p2 * t) % q)
        t = (t * 3) % q
    return np.concatenate(parts)


def rho(q):
    G = subgroup(q)
    ind = np.zeros(q)
    ind[G] = 1.0
    # eta(r) = (1/|G|) sum_g e(g r/q) ; numpy fft uses e(-g r/q), real part identical
    eta = np.fft.rfft(ind).real / len(G)
    eta[0] = -9
    r = int(np.argmax(eta))
    return float(eta[r]), r, len(G)


def main():
    qmin, qmax, step, off, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    with open(out, "w") as fh:
        for q in range(qmin, qmax):
            if q % step != off or q % 2 == 0 or q % 3 == 0 or q < 5:
                continue
            v, r, g = rho(q)
            fh.write(f"{q} {r} {g} {v:.6f}\n")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "one":
        q = int(sys.argv[2])
        print(q, rho(q))
    else:
        main()
