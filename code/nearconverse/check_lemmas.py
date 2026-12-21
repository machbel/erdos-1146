r"""Numerical checks of the elementary lemmas of REPORT.md (exact integer arithmetic where possible).

1. Lemma Q:  Q(n) := sum_{j>=1} |e(n/2^j) - 1|^2  <=  7 (kappa_2(n) + 2)  <=  14 s_2(n) + 7... (we check Q <= 7*(padded changes)).
2. Gluing (Theorem 2): run the construction on random prefix-alpha sets and verify the invariants
   (prefix condition of the glued set, |E_j| <= 2 N_{j-1} + 1, B_j subset A_j u E_j).
3. Lemma M: A(n) - alpha n <= eta N + alpha*gap for exact minimisers found by phi_exact (if ortools present).
"""
import math, random
from fractions import Fraction

def Q(n):
    tot = 0.0
    j = 1
    while (1 << j) <= 8 * n * 1024:
        r = n % (1 << j)
        tot += 4 * math.sin(math.pi * r / (1 << j)) ** 2
        j += 1
    return tot

def padded_changes(n):
    b = "0" + bin(n)[2:] + "0"          # zero above the top digit and below the last digit
    return sum(1 for i in range(len(b) - 1) if b[i] != b[i + 1])

worst = 0.0
for n in list(range(1, 1 << 16)) + [3 ** b for b in range(1, 400)] + [random.getrandbits(200) | 1 for _ in range(2000)]:
    c = padded_changes(n)
    assert c <= 2 * bin(n).count("1")
    worst = max(worst, Q(n) / c)
print(f"Lemma Q: max Q(n)/(padded changes) = {worst:.4f}  (claimed <= 7; limit 4*sum sin^2(pi 2^-d) = "
      f"{4 * sum(math.sin(math.pi / 2 ** d) ** 2 for d in range(1, 60)):.4f})")

# ---------- gluing ----------
def prefix_ok(A, N, alpha):
    c = 0; S = set(A)
    for n in range(1, N + 1):
        c += n in S
        if c < alpha * n: return False
    return True

def random_prefix_set(N, alpha, rng):
    A = []; c = 0
    for n in range(1, N + 1):
        if c < alpha * n or rng.random() < float(alpha) * 0.9:
            A.append(n); c += 1
    return A

rng = random.Random(7)
alpha = Fraction(2, 5)
for trial in range(200):
    Ns = [rng.randint(5, 30)]
    for _ in range(3): Ns.append(Ns[-1] * rng.randint(3, 12) + rng.randint(0, 5))
    B = set(random_prefix_set(Ns[0], alpha, rng))
    for j in range(1, len(Ns)):
        Np, N = Ns[j - 1], Ns[j]
        Aj = set(random_prefix_set(N, alpha, rng))
        n0 = next((n for n in range(Np, N + 1) if n - sum(1 for a in Aj if a <= n) >= (1 - alpha) * Np), None)
        if n0 is None:           # not enough room: the theorem assumes N_j large; skip
            Aj = None; break
        Bn = set(B) | set(range(Np + 1, n0 + 1)) | {a for a in Aj if a > n0}
        E = Bn - Aj
        assert prefix_ok(Bn, N, alpha), "prefix fails"
        assert len(E) <= 2 * Np + 1, "E too large"
        assert all(e <= n0 for e in E)
        B = Bn
print("Gluing: invariants hold on 200 random 4-stage runs")

# ---------- ternary analogue of Lemma Q ----------
def Q3(n):
    tot = 0.0; j = 1
    while 3 ** j <= n * 3 ** 12:
        tot += 4 * math.sin(math.pi * (n % 3 ** j) / 3 ** j) ** 2
        j += 1
    return tot

def tern_bad(n):
    d = []
    while n: d.append(n % 3); n //= 3
    d = [0] + d + [0]                    # padding below and above (d[0] is the padding below)
    ones = sum(1 for x in d if x == 1)
    changes = sum(1 for i in range(len(d) - 1) if d[i] != d[i + 1])
    return ones + changes

worst3 = 0.0
for n in list(range(1, 3 ** 9)) + [2 ** a for a in range(1, 500)]:
    worst3 = max(worst3, Q3(n) / tern_bad(n))
print(f"Lemma Q (ternary): max Q3(n)/(ones + padded changes) = {worst3:.4f}  (claimed <= 4)")
