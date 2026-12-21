"""Check (d) of the two identities used in the proof of Lemma K.

(1) van der Corput with stride q:  |sum_{t<T} z_t|^2 <= (T+q(H-1))/H * [ T + 2 sum_{d=1}^{H-1} (1-d/H) |sum_{t<T-qd} z_{t+qd} conj(z_t)| ].
(2) Differencing reduces the level exactly (integer arithmetic):
    a 3^t (3^{2^u d} - 1) / 2^j  =  a' 3^t / 2^{j - u - 2 - v_2(d)}  with a' odd          (u >= 1),
    a 2^t (2^{2*3^u d} - 1) / 3^j = a' 2^t / 3^{j - u - 1 - v_3(d)}  with 3 !| a'          (u >= 0).
(3) Complete sums vanish: sum over a full period of e(a 3^t/2^j) (j >= 4, period 2^(j-2)) and of e(a 2^t/3^j) (j >= 2, period 2*3^(j-1)).
"""
import random, cmath, math
def e(x): return cmath.exp(2j * math.pi * x)
def val(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
rnd = random.Random(11)
# (2)
for _ in range(1500):
    u = rnd.randrange(1, 7); d = rnd.randrange(1, 300)
    n = 3**(2**u * d) - 1
    assert val(n, 2) == u + 2 + val(d, 2)
    u = rnd.randrange(0, 5); n = 2**(2 * 3**u * d) - 1
    assert val(n, 3) == u + 1 + val(d, 3)
print("(2) valuations v_2(3^(2^u d)-1) = u+2+v_2(d), v_3(2^(2*3^u d)-1) = u+1+v_3(d): ok")
# (3)
for j in range(4, 14):
    for a in (1, 3, 5, 7, 11):
        P = 2**(j - 2); s = sum(e(a * pow(3, t, 2**j) / 2**j) for t in range(P)); assert abs(s) < 1e-7
for j in range(2, 9):
    for a in (1, 2, 4, 5, 7):
        P = 2 * 3**(j - 1); s = sum(e(a * pow(2, t, 3**j) / 3**j) for t in range(P)); assert abs(s) < 1e-7
print("(3) complete sums vanish: ok")
# (1)
worst = 0
for _ in range(300):
    T = rnd.randrange(50, 600); j = rnd.randrange(6, 40); a = rnd.randrange(1, 2**j) | 1
    z = [e(a * pow(3, t, 2**j) / 2**j) for t in range(T)]
    u = rnd.randrange(1, 5); q = 2**u; H = rnd.randrange(1, 12)
    lhs = abs(sum(z))**2
    rhs = T
    for d in range(1, H):
        inner = sum(z[t + q * d] * z[t].conjugate() for t in range(max(0, T - q * d)))
        rhs += 2 * (1 - d / H) * abs(inner)
    rhs *= (T + q * (H - 1)) / H
    assert lhs <= rhs + 1e-6
    worst = max(worst, lhs / rhs)
print(f"(1) van der Corput with stride: ok on 300 random cases (max lhs/rhs = {worst:.3f})")
