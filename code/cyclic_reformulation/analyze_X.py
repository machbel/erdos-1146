# Describe an extremal-looking set X in Z/2^k found by cyc_core.py: runs, Fourier mass, safe set.
import sys, numpy as np
from fractions import Fraction
from cyc_sa import gens, boundary
kind, k, f = sys.argv[1], int(sys.argv[2]), sys.argv[3]
q = 1 << k
X = np.load(f); G = gens(kind, k, np.random.default_rng(12345 + k))
B, cnt = boundary(X, G, q)
Z = ~X
safe = Z & (cnt == 0)
print(f'{f}: |X|={X.sum()} boundary={B} safe={safe.sum()} runs of X={(X & ~np.roll(X, 1)).sum()} runs of safe={(safe & ~np.roll(safe,1)).sum()}')
for name, S in (('X', X), ('safe', safe)):
    F = np.fft.fft(S.astype(float)); P = np.abs(F) ** 2; P[0] = 0
    tot = P.sum(); idx = np.argsort(-P)[:12]
    print(f' Fourier of {name}: top frequencies xi/q (share of non-zero energy):',
          ', '.join(f'{Fraction(int(i), q)}:{P[i] / tot:.3f}' for i in idx if i <= q // 2))
    # energy by 2-adic valuation of xi (denominator 2^(k-v))
    v = np.array([(int(x) & -int(x)).bit_length() - 1 if x else k for x in range(q)])
    print('  energy share by denominator 2^j of xi/q:', ' '.join(f'j={k - j}:{P[v == j].sum() / tot:.3f}' for j in range(k - 1, -1, -1)))
    # low-frequency share |xi| <= 8
    print('  share with |xi|<=8:', (P[1:9].sum() + P[-8:].sum()) / tot)
s = np.nonzero(safe)[0]
print(' safe points (first 60):', s[:60].tolist())
print(' safe mod 2^j counts:', {j: np.bincount(s % (1 << j), minlength=1 << j).tolist() for j in (1, 2, 3)})
print(' safe by top 3 bits:', np.bincount(s >> (k - 3), minlength=8).tolist())
d = np.diff(s); u, c = np.unique(d, return_counts=True); o = np.argsort(-c)[:12]
print(' most frequent gaps between consecutive safe points:', [(int(u[i]), int(c[i])) for i in o])
