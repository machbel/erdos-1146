# Periodic sets.  For A = {n : n mod m in X} (X subset of Z/m) the set A + H is periodic with residue set
# X + (H mod m) u X, so the asymptotic density of (A+H)\A is b(X) = |(X + H_m) \ X| / m, H_m = H mod m.
# With Z = complement of X and Y = {y in Z : y - g in Z for all g in H_m} (safe residues):
#     b(X) = (|Z| - |Y|)/m,   and   min_{|X| = m/2} b = 1/2 - max{|Y| : |Y u (Y - H_m)| <= m/2}/m.
# Exact optimisation by CP-SAT (d).   usage: python periodic.py m1 m2 ...  [time limit 120 s each]
import sys
from ortools.sat.python import cp_model

def Hmod(m):
    s = set(); x = 1
    # 2^a 3^b mod m: closure of {1} under x -> 2x, x -> 3x (mod m)
    stack = [1 % m]; s.add(1 % m)
    while stack:
        x = stack.pop()
        for y in ((2 * x) % m, (3 * x) % m):
            if y not in s:
                s.add(y); stack.append(y)
    return sorted(s)

for m in map(int, sys.argv[1:]):
    G = Hmod(m)
    mod = cp_model.CpModel()
    Y = [mod.NewBoolVar(f'y{i}') for i in range(m)]
    Z = [mod.NewBoolVar(f'z{i}') for i in range(m)]
    for y in range(m):
        mod.AddImplication(Y[y], Z[y])
        for g in G:
            mod.AddImplication(Y[y], Z[(y - g) % m])
    mod.Add(sum(Z) <= m // 2)
    mod.AddImplication(Y[0].Not(), Y[0].Not())
    mod.Add(Y[0] == 1)          # translation symmetry (valid when the optimum is > 0)
    mod.Maximize(sum(Y))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 120; sol.parameters.num_workers = 4
    st = sol.Solve(mod)
    val = int(sol.ObjectiveValue()); ub = int(sol.BestObjectiveBound())
    ys = [i for i in range(m) if sol.Value(Y[i])]
    print(f'm={m} |H_m|={len(G)} ({len(G)/m:.3f}) max safe={val} (upper bound {ub}, {sol.StatusName(st)}) '
          f'min boundary density at density 1/2 = {(m//2 - val)}/{m} = {(m//2 - val)/m:.4f}  Y={ys[:40]}', flush=True)
