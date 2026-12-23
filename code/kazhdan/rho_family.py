r"""rho_q for structured q: divisors q of 2^A - 3^B and of 2^A 3^B - 1 (small exponents),
which have a short relation in <2,3> mod q, so G_q tends to be small.

usage: python rho_family.py EMAX QMAX OUT
"""
import sys
from math import gcd
import sympy
from rho_scan import rho


def divisors_upto(n, qmax):
    f = sympy.factorint(n, limit=10**6)
    # only use fully factored part: sympy returns composite cofactors if limit hit
    ds = [1]
    for p, e in f.items():
        if not sympy.isprime(p):
            continue
        ds = [d * p**k for d in ds for k in range(e + 1) if d * p**k <= qmax]
    return ds


def main():
    emax, qmax, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seen = {}
    for A in range(1, emax + 1):
        for B in range(1, emax + 1):
            for n in (abs(2**A - 3**B), 2**A * 3**B - 1):
                if n < 5:
                    continue
                for q in divisors_upto(n, qmax):
                    if q >= 5 and gcd(q, 6) == 1 and q not in seen:
                        v, r, g = rho(q)
                        seen[q] = (v, r, g, A, B)
    with open(out, "w") as fh:
        for q, (v, r, g, A, B) in sorted(seen.items(), key=lambda t: -t[1][0]):
            fh.write(f"{q} {r} {g} {v:.6f} A={A} B={B}\n")


if __name__ == "__main__":
    main()
