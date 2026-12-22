"""Rigorous re-computation of the upper bound stored in certs/ub_K*.json (format of ub3.py).

Certificate: K, P, nu = [[hex N_j, w_j]]; the atoms are theta_j = N_j / 2^P (exact dyadic rationals).
Checked/computed here, with exact integers and mpmath interval arithmetic (precision 100 bits):
   (1) 2^(P-K) <= N_j <= 2^(P-1)                      (theta_j in [1/M, 1/2]),   w_j > 0;
   (2) U = max_{h = 2^a 3^b <= 2^K}  sum_j w_j 4 sin^2(pi r_{h,j} / 2^P) / sum_j w_j,   r_{h,j} = (h N_j) mod 2^P (exact).
The upper end of the interval for U is a rigorous upper bound for lambda(2^K, 1): for any probability measure nu on
[1/M, 1/2],  lambda = min_nu' max_h int f_h dnu' <= max_h int f_h dnu.
usage: python verify_ub.py [-j NPROC] [--hybrid] FILE [FILE ...]      (appends to verify_ub_log.jsonl)

--hybrid (for the large certificates, K >= 192): first pass in double precision over all h (exact residues r_{h,j},
x = r / 2^P correctly rounded, math.sin, math.fsum); interval arithmetic only for the h whose double value is within
1e-6 of the maximum.  For the other h the bound "value <= max - 1e-6 + 1e-10" relies on the accuracy of the double
computation (each term has an error < 1e-14 if the library sine is accurate to a few ulp), not on intervals.
"""
import sys, json, os, time
from multiprocessing import Pool
from mpmath import iv

iv.prec = 100
_G = {}

def _init(atoms, P):
    _G['atoms'] = [(N, iv.mpf(w)) for N, w in atoms]; _G['P'] = P
    _G['den'] = iv.mpf(1 << P)

def _chunk(hs):
    P = _G['P']; mod = (1 << P) - 1; den = _G['den']; four = iv.mpf(4)
    best = None; bh = None
    for h in hs:
        s = iv.mpf(0)
        for N, w in _G['atoms']:
            r = (h * N) & mod
            s += w * four * iv.sin(iv.pi * iv.mpf(r) / den) ** 2
        if best is None or s.b > best:
            best = s.b; bh = h
    return str(best), bh

def _chunk_float(hs):
    import math
    P = _G['P']; mod = (1 << P) - 1; q = 1 << P
    out = []
    for h in hs:
        out.append((math.fsum(float(w.mid) * 4.0 * math.sin(math.pi * (((h * N) & mod) / q)) ** 2 for N, w in _G['atoms']), h))
    return out

def verify(fn, nproc=6, hybrid=False):
    c = json.load(open(fn)); K = c['K']; P = c['P']; M = 1 << K
    atoms = []
    for hx, w in c['nu']:
        N = int(hx, 16)
        assert (1 << (P - K)) <= N <= (1 << (P - 1)), "atom outside [1/M, 1/2]"
        assert w > 0
        atoms.append((N, w))
    T = sorted((1 << a) * 3 ** b for a in range(K + 1) for b in range(K + 1) if (1 << a) * 3 ** b <= M)
    chunks = [T[i::4 * nproc] for i in range(4 * nproc)]
    floor_ = None
    with Pool(nproc, initializer=_init, initargs=(atoms, P)) as pool:
        if hybrid:
            vals = [x for r in pool.map(_chunk_float, chunks) for x in r]
            mx = max(v for v, _ in vals)
            sel = [h for v, h in vals if v >= mx - 1e-6]
            floor_ = mx - 1e-6 + 1e-10
            chunks = [sel[i::nproc] for i in range(nproc) if sel[i::nproc]]
        res = pool.map(_chunk, chunks)
    iv.prec = 100
    best = max((iv.mpf(b).b, h) for b, h in res)
    tot = sum(iv.mpf(w) for _, w in atoms)
    top = iv.mpf(best[0])
    if floor_ is not None and floor_ > top.b:
        top = iv.mpf(floor_)
    U = (top / tot).b
    return K, len(atoms), len(T), U, best[1]

if __name__ == '__main__':
    args = sys.argv[1:]; nproc = 6
    if args[0] == '-j':
        nproc = int(args[1]); args = args[2:]
    hybrid = False
    if args[0] == '--hybrid':
        hybrid = True; args = args[1:]
    for fn in args:
        t0 = time.time()
        K, na, nT, U, h = verify(fn, nproc, hybrid)
        Uf = float(U); 
        import math
        Uup = math.nextafter(Uf, 9.0)
        c = json.load(open(fn))
        print(f"{os.path.basename(fn)}: K={K} atoms={na} |T|={nT} U_iv<={Uup:.9f} (float U of the search {c['U_float']:.9f}; LP {c['LP']:.9f}; ratio {c['ratio']:.4f})  [{time.time()-t0:.0f}s]", flush=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_ub_log.jsonl'), 'a') as f:
            f.write(json.dumps(dict(file=os.path.basename(fn), mode='hybrid' if hybrid else 'interval', K=K, atoms=na, U_iv=Uup, U_float=c['U_float'], LP=c['LP'], ratio=c['ratio'])) + '\n')
