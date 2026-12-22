import math
L32 = math.log(2)/math.log(3)
# largest j for which A1's proportion fails to exceed the trivial one, as a function of the constant
for c in [13.1, 13.5, 14, 16, 20]:
    bad = [j for j in range(2, 20000) if 1/(12*max(2, 3*j/(c*math.sqrt(j)))**2) <= 1/(math.floor((j-1)*L32)+1)]
    print("const %.1f: fails for %d values of j, largest %s" % (c, len(bad), bad[-1] if bad else None))
print("smallest j with l_j+1 > 48:", min(j for j in range(2, 500) if math.floor((j-1)*L32)+1 > 48))
# L_q and R_q recomputed independently for small j
def sres(x, j):
    m = 1 << j; x %= m
    return x - m if x >= m//2 else x
for j in range(8, 21):
    per = 1 << (j-2); E = [1]
    for _ in range(per-1): E.append(sres(3*E[-1], j))
    Q = 1 << j
    wr = [1 if 6*abs(e) > Q else 0 for e in E]
    pos = [i for i, x in enumerate(wr) if x]; n = len(pos)
    row = []
    for q in range(1, 9):
        # longest cyclic window with fewer than q wraps = max over i of pos[i+q]-pos[i]-1
        best = 0
        for i in range(n):
            a = pos[i]; b = pos[(i+q) % n] + (per if i+q >= n else 0)
            best = max(best, b-a-1)
        row.append(best)
    print(j, math.floor((j-1)*L32), row)
