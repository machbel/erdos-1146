"""Numerical check (d) of Lemma K (short 2-adic and 3-adic exponential sums by iterated differencing).

K2:  for r >= 0, X >= 1, T <= X, a odd, 4 <= j <= 2 + (r+1)/2 * log2 X:   |sum_{t<T} e(a 3^t / 2^j)| <= 7 X^(1 - 2^-(r+1)).
K3:  for r >= 0, X >= 1, T <= X, 3 !| a, 2 <= j <= (r+1)/2 * log3 X:       |sum_{t<T} e(a 2^t / 3^j)| <= 7 X^(1 - 2^-(r+1)).
The bound is only non-trivial for huge X; here we (1) confirm it is never violated (taking X = T), and
(2) record the actual size of the sums and the detected proportion #{t<T : ||k g^t / p^j|| >= 1/8 (resp. 1/9)} / T,
which is what the strips of Proposition 12 need (>= 1/5 for T >= 70^(2^R), j <= R/2 * log_3 T).
Residues are exact integers; only the final complex sum is floating point.
"""
import math, random, cmath
import numpy as np

def sums(g, p, j, a, T):
    mod = p**j; x = a % mod; vals = np.empty(T, dtype=np.float64)
    for t in range(T):
        vals[t] = x / mod; x = (x * g) % mod
    return vals

def main():
    rnd = random.Random(3); viol = 0; n = 0
    print("p g    T      j   j/log_p T   max|S|/T   min detected prop   bound K (r minimal)/T")
    for (g, p, thr, jmin) in [(3, 2, 1 / 8, 4), (2, 3, 1 / 9, 2)]:
        for T in [300, 3000, 30000]:
            lg = math.log(T, p)
            for mult in [0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 10.0]:
                j = max(jmin, int(mult * lg)); worstS = 0.0; mindet = 1.0
                for _ in range(12):
                    a = rnd.randrange(1, p**j)
                    while a % p == 0: a = rnd.randrange(1, p**j)
                    v = sums(g, p, j, a, T)
                    S = abs(np.exp(2j * np.pi * v).sum()); worstS = max(worstS, S)
                    d = np.minimum(v, 1 - v); mindet = min(mindet, float((d >= thr).mean()))
                    # least r allowing this j with X = T
                    if p == 2: r = max(0, math.ceil(2 * (j - 2) / math.log2(T) - 1))
                    else:      r = max(0, math.ceil(2 * j / math.log(T, 3) - 1))
                    bound = 7 * T**(1 - 2.0**-(r + 1)); n += 1
                    if S > bound + 1e-6: viol += 1
                print(f"{p} {g} {T:6d} {j:5d}   {j/lg:6.2f}     {worstS/T:7.4f}      {mindet:6.3f}            {min(1.0, bound/T):6.3f}")
    print(f"{n} sums, violations of Lemma K: {viol}")
    # adversarial a for the 2-adic case: a = 1 (pure powers of 3) and j just above log2 T, where 3^t < 2^j for small t
    print("special: a=1, T=1000; j, detected proportion of t<T with ||3^t/2^j|| >= 1/8")
    for j in [8, 12, 20, 40, 100, 400, 1000, 1500]:
        v = sums(3, 2, j, 1, 1000); d = np.minimum(v, 1 - v)
        print(f"   j={j:5d}: {float((d >= 1/8).mean()):.3f}")
main()
