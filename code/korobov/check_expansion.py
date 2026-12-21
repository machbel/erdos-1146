"""Exact checks for Section 1 of REPORT.md (Lemma E: p-adic binomial expansion).

For (p, g) in {(2, 3), (3, 2)} and a stride q with g^q = 1 + p^s w, p !| w:
  (E1) v_p(g^q - 1) = s for q = 2^(s-2) (p = 2, s >= 3), q = 2*3^(s-1) (p = 3, s >= 1);
  (E2) a g^(t+qy) / p^j  ==  sum_{l=0..k} xi_l y^l   (mod 1),  k = ceil(j/s) - 1,
       xi_l = (a g^t / p^j) sum_{i=l..k} p^(si) w^i s(i,l) / i!   (s(i,l): Stirling, first kind);
  (E3) if k < p^s: v_p(xi_l) = -(j - s l + v_p(l!)) for 1 <= l <= k, the denominator q_l of
       xi_l divides p^j k!, and  P^(k-l) < q_l <= P^(k+1-l) p^l k^k  with P = p^s;
  (E4) report what happens to the valuation formula when k >= p^s (outside the lemma).
All arithmetic is exact (Python integers and Fractions).
"""
from fractions import Fraction
from math import factorial
import random, sys

def vp(n, p):
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def vp_frac(x, p):
    return vp(x.numerator, p) - vp(x.denominator, p)

def stirling1(K):
    s = [[0] * (K + 1) for _ in range(K + 1)]
    s[0][0] = 1
    for i in range(1, K + 1):
        for l in range(1, i + 1):
            s[i][l] = s[i - 1][l - 1] - (i - 1) * s[i - 1][l]
    return s

def stride(p, s):
    return 2 ** (s - 2) if p == 2 else 2 * 3 ** (s - 1)

def coefficients(p, g, s, j, a, t, st):
    q = stride(p, s)
    w, rem = divmod(g ** q - 1, p ** s)
    assert rem == 0 and w % p != 0
    k = -(-j // s) - 1
    xi = []
    for l in range(k + 1):
        tot = Fraction(0)
        for i in range(l, k + 1):
            tot += Fraction(p ** (s * i) * w ** i * st[i][l], factorial(i))
        xi.append(tot * Fraction(a * g ** t, p ** j))
    return q, k, xi

def main():
    random.seed(1146)
    st = stirling1(140)
    # (E1)
    for s in range(3, 16):
        assert vp(3 ** stride(2, s) - 1, 2) == s
    for s in range(1, 9):
        assert vp(2 ** stride(3, s) - 1, 3) == s
    print("(E1) v_2(3^(2^(s-2))-1)=s for 3<=s<=15, v_3(2^(2*3^(s-1))-1)=s for 1<=s<=8: OK")

    n_id = n_val = 0
    out_total = out_fail = 0
    for p, g, s_list in ((2, 3, (3, 4, 5, 6, 8)), (3, 2, (1, 2, 3, 4))):
        for s in s_list:
            P = p ** s
            for trial in range(40):
                j = random.randint(s + 1, min(s * 130, 420))
                a = random.choice([x for x in range(1, 200) if x % p != 0]) * random.choice([1, -1])
                t = random.randint(0, 30)
                q, k, xi = coefficients(p, g, s, j, a, t, st)
                # (E2): identity modulo 1 at several y, including y > k and y < k
                for y in [0, 1, 2, k, k + 1, 2 * k + 3, random.randint(0, 500)]:
                    lhs = Fraction(a * g ** (t + q * y), p ** j)
                    rhs = sum(xi[l] * y ** l for l in range(k + 1))
                    assert (lhs - rhs).denominator == 1, (p, s, j, a, t, y)
                    n_id += 1
                inside = k < P
                for l in range(1, k + 1):
                    ql = xi[l].denominator
                    assert (p ** j * factorial(k)) % ql == 0
                    e = j - s * l + vp(factorial(l), p)
                    ok = (vp_frac(xi[l], p) == -e)
                    if inside:
                        assert ok, (p, s, j, l)
                        assert P ** (k - l) < ql <= P ** (k + 1 - l) * p ** l * k ** k
                        n_val += 1
                    else:
                        out_total += 1
                        out_fail += (not ok)
    print(f"(E2) polynomial identity mod 1: {n_id} cases OK")
    print(f"(E3) valuation and size of q_l (k < p^s): {n_val} coefficients OK")
    print(f"(E4) outside the lemma (k >= p^s): formula fails for {out_fail} of {out_total} coefficients")
    # (E4) directed search: smallest failures for p=2, s=3 and p=3, s=1
    for p, g, s in ((2, 3, 3), (3, 2, 1), (3, 2, 2)):
        found = None
        for j in range(s + 1, 130 * s):
            q, k, xi = coefficients(p, g, s, j, 1, 0, st)
            for l in range(1, k + 1):
                if vp_frac(xi[l], p) != -(j - s * l + vp(factorial(l), p)):
                    found = (j, k, l, vp_frac(xi[l], p), -(j - s * l + vp(factorial(l), p)))
                    break
            if found:
                break
        print(f"     p={p}, s={s} (p^s={p**s}): first failure (j,k,l,v_p(xi_l),formula) = {found}")

if __name__ == "__main__":
    main()
