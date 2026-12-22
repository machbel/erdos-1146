"""Checks for Lemma A1 (two-point input), A2 (carry identity) and A3 (Lemma C, (1.1)).
Pure Python, exact law of h, true addition mod 2^K.  Run: python -I gapA_lemmaC.py
"""
import random, itertools, math
random.seed(11460)

def pnorm(vals, p):
    # ||f||_p with normalised counting measure, 0<p<1, f>=0 (0^p = 0)
    return (sum(v ** p for v in vals) / len(vals)) ** (1.0 / p)

# ---- A2: carry identity  x+h = y0 + 2(x'+h'+x0*h0) mod 2^K, exhaustive K<=6
bad = 0
for K in range(1, 7):
    Q = 1 << K
    for x in range(Q):
        for h in range(Q):
            x0, h0 = x & 1, h & 1
            xp, hp = x >> 1, h >> 1
            y0 = x0 ^ h0
            rhs = (y0 + 2 * ((xp + hp + x0 * h0) % (Q >> 1))) % Q
            if rhs != (x + h) % Q:
                bad += 1
print("A2 carry identity, exhaustive K=1..6: violations =", bad)

# ---- A1: two-point inequality E[F(x0)G(y0)] >= ||F||_p ||G||_q,  rho=1-2beta <= sqrt((1-p)(1-q))
def two_point(F, G, beta):
    # x0 uniform bit, y0 = x0 xor h0, P(h0=1)=beta
    return 0.5 * sum(F[x] * ((1 - beta) * G[x] + beta * G[1 - x]) for x in (0, 1))
worst = 1e9; ntest = 0
for _ in range(200000):
    beta = random.uniform(1e-3, 0.5)
    rho = 1 - 2 * beta
    p = random.uniform(1e-3, 0.999)
    # admissible q: (1-p)(1-q) >= rho^2  <=>  q <= 1 - rho^2/(1-p)
    qmax = 1 - rho * rho / (1 - p)
    if qmax <= 1e-3:
        continue
    q = random.uniform(1e-3, qmax) if random.random() < 0.7 else qmax
    F = [random.choice([0.0, random.random(), random.expovariate(1.0)]) for _ in range(2)]
    G = [random.choice([0.0, random.random(), random.expovariate(1.0)]) for _ in range(2)]
    lhs = two_point(F, G, beta); rhs = pnorm(F, p) * pnorm(G, q)
    worst = min(worst, lhs - rhs); ntest += 1
print("A1 two-point inequality: tests =", ntest, " min(lhs-rhs) = %.3e" % worst)

# ---- A3: Lemma C on Z/2^K, exact expectation over h ~ pi_{K,beta}
def law(K, beta):
    Q = 1 << K
    return [beta ** bin(h).count("1") * (1 - beta) ** (K - bin(h).count("1")) for h in range(Q)]
worstratio = 1e9; worstdiff = 1e9; ntest = 0
for K in range(1, 6):
    Q = 1 << K
    for _ in range(600):
        beta = random.uniform(0.01, 0.5); rho = 1 - 2 * beta
        p = random.uniform(0.01, 0.99); qmax = 1 - rho * rho / (1 - p)
        if qmax <= 0.01:
            continue
        q = random.choice([qmax, random.uniform(0.01, qmax)])
        kind = random.randrange(4)
        if kind == 0:
            f = [random.random() for _ in range(Q)]; g = [random.random() for _ in range(Q)]
        elif kind == 1:   # indicators
            f = [float(random.random() < 0.5) for _ in range(Q)]; g = [float(random.random() < 0.5) for _ in range(Q)]
        elif kind == 2:   # intervals (structured for the cyclic order)
            a = random.randrange(Q); b = random.randrange(Q); L1 = random.randrange(1, Q + 1); L2 = random.randrange(1, Q + 1)
            f = [float((x - a) % Q < L1) for x in range(Q)]; g = [float((x - b) % Q < L2) for x in range(Q)]
        else:             # heavy tails
            f = [random.expovariate(1.0) ** 3 for _ in range(Q)]; g = [random.expovariate(1.0) ** 3 for _ in range(Q)]
        w = law(K, beta)
        lhs = sum(f[x] * sum(w[h] * g[(x + h) % Q] for h in range(Q)) for x in range(Q)) / Q
        rhs = pnorm(f, p) * pnorm(g, q)
        ntest += 1
        worstdiff = min(worstdiff, lhs - rhs)
        if rhs > 0:
            worstratio = min(worstratio, lhs / rhs)
print("A3 Lemma C, K=1..5: tests =", ntest, " min(lhs-rhs) = %.3e  min(lhs/rhs) = %.6f" % (worstdiff, worstratio))

# ---- A3': (1.1) exhaustively for ALL pairs of subsets of Z/8 (K=3), several beta
K = 3; Q = 8; viol = 0; minratio = 1e9
for beta in (0.02, 0.1, 0.25, 0.4, 0.5):
    eps = 2 * beta; w = law(K, beta)
    # edge weight matrix P(x in X, x+h in Y) = (1/Q) sum_{x in X} sum_h w[h] 1_Y(x+h)
    trans = [[w[(y - x) % Q] for y in range(Q)] for x in range(Q)]
    rowmask = {}
    for X in range(1, 1 << Q):
        xs = [x for x in range(Q) if X >> x & 1]
        col = [sum(trans[x][y] for x in xs) / Q for y in range(Q)]
        a = len(xs) / Q
        for Y in range(1, 1 << Q):
            pr = sum(col[y] for y in range(Q) if Y >> y & 1)
            b = bin(Y).count("1") / Q
            bound = (a * b) ** (1 / eps)
            if pr < bound - 1e-12:
                viol += 1
            minratio = min(minratio, pr / bound)
print("A3' inequality (1.1), all 255x255 set pairs in Z/8, 5 values of beta: violations =", viol, " min ratio = %.4f" % minratio)
