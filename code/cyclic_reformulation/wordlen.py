# Word length with respect to the 3-smooth numbers:
#   l(n) = least r such that n is a sum of r numbers 2^a 3^b (repetitions allowed), l(0) = 0.
# B_r = {0 <= n <= N : l(n) <= r} satisfies B_{r+1} = B_r u (B_r + T_N), so the layers are computed
# with big-integer bit sets (bit n of the Python int = membership of n).  Exact computation (d).
# usage: python wordlen.py K [kind]     N = 2^K ; kind = H (default) or P2
import sys, time
K = int(sys.argv[1]); kind = sys.argv[2] if len(sys.argv) > 2 else 'H'
N = 1 << K
if kind == 'H':
    T = sorted(2**a * 3**b for a in range(K + 1) for b in range(K + 1) if 2**a * 3**b <= N)
else:
    T = [1 << a for a in range(K + 1)]
mask = (1 << (N + 1)) - 1
B = 1
t0 = time.time()
prev = 1
r = 0
print(f'kind={kind} K={K} N=2^{K} |T_N|={len(T)}', flush=True)
cum = []
while True:
    C = B
    for h in T:
        C |= (B << h) & mask
    r += 1
    cnt = C.bit_count()
    sphere = cnt - prev
    print(f'r={r} |ball|={cnt - 1} ball/N={(cnt - 1) / N:.6f} sphere/N={sphere / N:.6f} t={time.time() - t0:.0f}s', flush=True)
    cum.append((cnt - 1) / N)
    prev = cnt
    B = C
    if cnt == N + 1:
        break
# ball test: the ball B_r has (B_r + T_N) \ B_r = sphere r+1
print('ball test (density of B_r, relative size of its boundary = sphere r+1):')
for i in range(len(cum) - 1):
    print(f'  r={i + 1}: density {cum[i]:.4f}, boundary {cum[i + 1] - cum[i]:.4f}')
