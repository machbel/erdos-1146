"""Referee checks: Lemma 2.1, Theorem N2 part 2 counting, Proposition N3 inequality."""
import math, random, cmath
from fractions import Fraction
LOG2, LOG3 = math.log(2), math.log(3); BETA = LOG3/LOG2; LAM = 1/(2*LOG2*LOG3)
rng = random.Random(7)
# Lemma 2.1
for j in range(3, 15):
    S = set(); x = 1
    for m in range(2**(j-2)): S.add(x); S.add((-x) % 2**j); x = x*3 % 2**j
    assert x == 1 and len(S) == 2**(j-1), j
    assert all(pow(3, d, 2**j) != 1 for d in range(1, 2**(j-2)) if (2**(j-2)) % d == 0 and d < 2**(j-2))
for j in range(1, 9):
    S = set(); x = 1
    for m in range(2*3**(j-1)): S.add(x); x = x*2 % 3**j
    assert x == 1 and len(S) == 2*3**(j-1)
print("Lemma 2.1 ok")
def nrm(fr):
    f = fr - (fr.numerator//fr.denominator); return min(f, 1-f)
def parts(M):
    P2 = [2**a for a in range(M.bit_length()) if 2**a <= M]
    P3 = []; x = 1
    while x <= M: P3.append(x); x *= 3
    T = [p3*2**a for p3 in P3 for a in range(M.bit_length()) if p3*2**a <= M]
    B = [h for h in T if 2*h > M]
    return P2, P3, T, B
# part 2, K2: M=3^(T-1), theta=k/2^a
worst = 0
for T in (60, 120, 200):
    M = 3**(T-1); L = math.log(M); P2, P3, TM, B = parts(M)
    assert len(P3) == T == len(B) and len(TM) >= LAM*L*L and len(P2) >= L/LOG2
    for _ in range(30):
        a = rng.randint(1, T//2); k = rng.getrandbits(40) | 1; th = Fraction(k, 2**a); rho = Fraction(1, 4)
        d = [sum(1 for h in X if nrm(h*th) >= rho) for X in (P2, P3, TM, B)]
        assert d[0] <= a and d[2] <= a*T and d[3] <= a/BETA+1
        other = d[0]/len(P2)+d[2]/len(TM)+d[3]/len(B)
        worst = max(worst, other*L/(2.8*a+1.1))
print("K2 side terms / ((2.8a+1.1)/L): max ratio", worst)
worst = 0
for T in (90, 190, 300):
    M = 2**(T-1); L = math.log(M); P2, P3, TM, B = parts(M)
    assert len(P2) == T
    for _ in range(30):
        j = rng.randint(1, len(P3)-1); k = rng.getrandbits(40)*3+rng.choice([1, 2]); th = Fraction(k, 3**j); rho = Fraction(1, 4)
        d = [sum(1 for h in X if nrm(h*th) >= rho) for X in (P2, P3, TM, B)]
        assert d[1] <= j and d[2] <= j*(L/LOG2+1) and d[3] <= j
        other = d[1]/len(P3)+d[2]/len(TM)+d[3]/len(B)
        worst = max(worst, other*L/(4.5*j))
print("K3 side terms / (4.5j/L): max ratio", worst)
print("K3 with C'=2/c: need 4.5*j/L<=2c at j=cT/2, L=(T-1)log2: 4.5/(2 log2) =", 4.5/(2*LOG2), "> 2  => C'=2/c insufficient for K3; need C'>=", 4.5/(2*LOG2), "/c")
# B part
worst = 0
for K in (100, 300):
    M = 2**K; L = math.log(M); P2, P3, TM, B = parts(M); rho = Fraction(1, 4)
    for _ in range(40):
        Y = Fraction(rng.randint(10**6, 10**6*2**rng.randint(0, K//3)), 10**6); th = Y/M
        d = [sum(1 for h in X if nrm(h*th) >= rho) for X in (P2, P3, TM)]
        other = d[0]/len(P2)+d[1]/len(P3)+d[2]/len(TM)
        worst = max(worst, other*L/(4.3*math.log(2*float(Y)/float(rho))))
print("B side terms / (4.3 log(2Y/rho)/L): max ratio", worst)
# N3
def kplus(n):
    s = '0'+bin(n)[2:]+'0'; return sum(1 for i in range(len(s)-1) if s[i] != s[i+1])
worst = 0
for _ in range(3000):
    j = rng.randint(3, 60); k = rng.getrandbits(rng.randint(1, 80)) | 1; b = rng.randint(0, 40); a = rng.randint(0, j)
    n = k*3**b % 2**j
    integ = sum(abs(cmath.exp(2j*math.pi*((k*3**b) % 2**(i-a))/2**(i-a))-1)**2 for i in range(a+1, j+1))
    worst = max(worst, integ/(7*kplus(n)))
    m = 2**j-n
    assert abs(kplus(m)-kplus(n)) <= 2
print("N3: j*int f_h dnu / (7 kappa+): max ratio", worst)
print("sum 4 sin^2(pi 2^-d) =", sum(4*math.sin(math.pi*2**-d)**2 for d in range(1, 60)))
