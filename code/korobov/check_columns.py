"""(d) Small-scale illustration for Corollary V of REPORT.md.  The theorem itself only
starts at T >= exp(2.2e10); here we just display, for T = 20000, the size of the sums
and the detected proportions for levels j up to 3 (log T)^(3/2), and we test the two
reductions of Section 3 exactly at toy size:
  (R1) |S - P^-2 sum_{t<T} sum_{x,y<=P} z_{t+qxy}| <= 2 q P^2;
  (R2) z_{t+qxy} = e(F_t(xy)) with the polynomial F_t of Lemma E (exact, via residues).
"""
from math import log, pi, cos, sin, sqrt
import cmath, random

def column(p, g, a, j, T):
    m = p ** j; x = a % m; out = []
    for _ in range(T):
        out.append(x); x = x * g % m
    return out, m

def main():
    T = 20000
    jmax = int(3 * log(T) ** 1.5)
    print(f"T = {T}, levels j <= {jmax} = 3 (log T)^1.5")
    for p, g, thr in ((2, 3, 8), (3, 2, 9)):
        worst_sum = 0.0; worst_prop = 1.0
        for a in [1, 5, 7, 11, 13, 101, 12345677, 3 ** 40 + 2, 2 ** 61 - 1]:
            if a % p == 0:
                continue
            for j in range(5, jmax + 1):
                res, m = column(p, g, a, j, T)
                s = sum(cmath.exp(2j * pi * (r / m)) for r in res)
                det = sum(1 for r in res if thr * min(r, m - r) >= m)   # ||r/m|| >= 1/thr, exact
                if p ** j > 4 * T:                                        # beyond the periodic range
                    worst_sum = max(worst_sum, abs(s) / T)
                worst_prop = min(worst_prop, det / T)
        print(f"  p={p}, g={g}: max |S|/T over levels with p^j > 4T: {worst_sum:.4f}; "
              f"min detected proportion over all levels: {worst_prop:.4f}")
    # (R1), (R2) at toy size, exact residues
    random.seed(3)
    for p, g, s in ((2, 3, 4), (3, 2, 2)):
        q = 2 ** (s - 2) if p == 2 else 2 * 3 ** (s - 1)
        P = p ** s
        w = (g ** q - 1) // p ** s
        for trial in range(3):
            j = random.randint(3 * s + 1, 9 * s)
            a = random.choice([1, 5, 7, 11])
            T = 40 * q * P * P
            m = p ** j
            res, _ = column(p, g, a, j, T + q * P * P + 1)
            z = [cmath.exp(2j * pi * (r / m)) for r in res]
            S = sum(z[:T])
            avg = 0
            pref = [0j]
            for v in z:
                pref.append(pref[-1] + v)
            for x in range(1, P + 1):
                for y in range(1, P + 1):
                    avg += pref[T + q * x * y] - pref[q * x * y]
            avg /= P * P
            assert abs(S - avg) <= 2 * q * P * P
            # (R2): residues of a g^(t+q Y) mod p^j equal a g^t sum_i C(Y,i) p^(si) w^i mod p^j
            k = -(-j // s) - 1
            from math import comb
            for t in (0, 1, 17):
                for Y in (0, 1, 5, P, P * P):
                    lhs = a * pow(g, t + q * Y, m) % m
                    rhs = a * pow(g, t, m) * sum(comb(Y, i) * p ** (s * i) * w ** i for i in range(k + 1)) % m
                    assert lhs == rhs
            print(f"  (R1),(R2) p={p} s={s} j={j} k={k} T={T}: |S - avg| = {abs(S-avg):.1f} <= 2qP^2 = {2*q*P*P}; residues OK")

if __name__ == "__main__":
    main()
