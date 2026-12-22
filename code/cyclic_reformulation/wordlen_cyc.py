# Cyclic word length: l_q(x) = least r such that x = t_1 + ... + t_r (mod q) with t_i in T_q = {2^a 3^b < q},
# q = 2^k, l_q(0) = 0.  Balls B_r = {l_q <= r} satisfy B_r + T_q = B_{r+1}, so the vertex boundary of B_r
# in the Cayley graph of Z/q is exactly the sphere of radius r+1 (Proposition O4 of REPORT.md).  Exact (d).
# usage: python wordlen_cyc.py k1 k2 ...
import sys, time
for k in map(int, sys.argv[1:]):
    q = 1 << k
    T = sorted(2**a * 3**b for a in range(k + 1) for b in range(k + 1) if 2**a * 3**b < q)
    mask = (1 << q) - 1
    B = 1; prev = 1; r = 0; t0 = time.time(); rows = []
    while prev < q:
        C = B
        for h in T:
            C |= ((B << h) & mask) | (B >> (q - h))
        r += 1; cnt = C.bit_count(); rows.append((r, cnt / q, (cnt - prev) / q)); prev = cnt; B = C
    print(f'k={k} |T_q|={len(T)} ' + ' '.join(f'r={r}:ball={b:.4f}' for r, b, s in rows) + f' t={time.time()-t0:.0f}s', flush=True)
    best = min(((rows[i + 1][2], rows[i][0], rows[i][1]) for i in range(len(rows) - 1) if 0.1 <= rows[i][1] <= 0.9), default=None)
    print(f'   balls with density in [0.1,0.9]: smallest boundary/q = {best}', flush=True)
