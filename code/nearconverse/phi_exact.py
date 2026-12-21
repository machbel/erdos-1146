"""Exact finite extremal problem Phi_alpha(N) (Section 1 of REPORT.md), by CP-SAT.

Phi_alpha(N) = min { |(A u H u (A+H)) n [1,N]| / N - alpha :  A subset [1,N], A(n) >= alpha*n for all n <= N }.
H = 3-smooth numbers ("s3") or powers of 2 ("p2").
Usage: python phi_exact.py s3|p2 NUM DEN N1 N2 ... [--t SECONDS]
"""
import sys, math
from fractions import Fraction
from ortools.sat.python import cp_model

def gens(kind, N):
    if kind == "p2":
        return [2**a for a in range(N.bit_length()) if 2**a <= N]
    out = []
    p = 1
    while p <= N:
        q = p
        while q <= N:
            out.append(q); q *= 3
        p *= 2
    return sorted(out)

def solve(kind, alpha, N, tlim):
    H = gens(kind, N)
    Hset = set(H)
    m = cp_model.CpModel()
    x = [None] + [m.NewBoolVar(f"x{n}") for n in range(1, N + 1)]
    s = [None] + [m.NewBoolVar(f"s{n}") for n in range(1, N + 1)]
    for n in range(1, N + 1):
        m.AddImplication(x[n], s[n])
        for h in H:
            if n + h <= N:
                m.AddImplication(x[n], s[n + h])
        if n in Hset:
            m.Add(s[n] == 1)             # 0 is adjoined to A, so H itself lies in A+H
        need = math.ceil(alpha * n)          # A(n) >= alpha n  <=>  A(n) >= ceil(alpha n)
        m.Add(sum(x[1:n + 1]) >= need)
    m.Minimize(sum(s[1:]))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = tlim
    sol.parameters.num_workers = 8
    st = sol.Solve(m)
    A = [n for n in range(1, N + 1) if sol.Value(x[n])]
    S = int(round(sol.ObjectiveValue()))
    return st == cp_model.OPTIMAL, S, int(round(sol.BestObjectiveBound())), A

if __name__ == "__main__":
    args = sys.argv[1:]
    tlim = 120.0
    if "--t" in args:
        i = args.index("--t"); tlim = float(args[i + 1]); del args[i:i + 2]
    kind = args[0]; alpha = Fraction(int(args[1]), int(args[2]))
    for N in map(int, args[3:]):
        opt, S, lb, A = solve(kind, alpha, N, tlim)
        runs = sum(1 for a in A if a + 1 not in A)
        print(f"{kind} alpha={alpha} N={N} |S|={S} (lb {lb}, {'optimal' if opt else 'NOT proved'}) "
              f"Phi={S / N - float(alpha):.4f} Phi*logN={(S / N - float(alpha)) * math.log(N):.3f} |A|={len(A)} runs={runs}", flush=True)
        if N <= 64:
            print("   A =", A, flush=True)
