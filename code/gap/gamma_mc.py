"""Monte Carlo for the Gaussian sup functional Gamma_nu = E sup_h (g(-h)-g(0))_+   (d)

nu = uniform on {+-2^{-j}: K/2 < j <= K-2}, M = 2^K.  Generator sets:
  P2   = {2^a <= M}
  H    = {2^a 3^b <= M}
  BLK  = block set {c 2^{s_k}} with s_k = k^2 (c sampled: 64 random c per block plus c=1 and powers of 2);
         for BLK the measure nu is uniform on {+-2^{-s_j}} (the block frequencies), as in Theorem B.
Columns: eps = max_h Var(D_h), Gamma (MC), the union bound sqrt(2 eps ln(|T|+1)), sqrt(eps/(2 pi)).
"""
import sys, math, random
import numpy as np
rng = np.random.default_rng(11); random.seed(11)

def incr_matrix(hs, js):
    """E[h, j] = e(-h/2^j) - 1, exact reduction of h mod 2^j"""
    E = np.empty((len(hs), len(js)), dtype=complex)
    for a, h in enumerate(hs):
        for b, j in enumerate(js):
            r = h & ((1 << j) - 1)
            sh = max(0, j - 60)
            fr = (r >> sh) / float(1 << (j - sh))
            E[a, b] = np.exp(-2j * np.pi * fr) - 1
    return E

def gamma(hs, js, ns=400):
    E = incr_matrix(hs, js)
    m = len(js)
    # atoms +theta_j and -theta_j, each of mass 1/(2m), independent complex Gaussians
    Z1 = rng.standard_normal((ns, m)) + 1j * rng.standard_normal((ns, m))
    Z2 = rng.standard_normal((ns, m)) + 1j * rng.standard_normal((ns, m))
    D = (np.real(Z1 @ E.T) + np.real(Z2 @ np.conj(E).T)) / math.sqrt(2 * m)
    eps = np.max(np.sum(np.abs(E) ** 2, axis=1)) / m
    G = np.mean(np.maximum(D.max(axis=1), 0))
    return eps, G

def row(name, hs, js):
    eps, G = gamma(hs, js)
    print(f"  {name:5s} |T|={len(hs):6d} |J|={len(js):4d}  eps={eps:6.3f}  Gamma={G:6.3f}  "
          f"union={math.sqrt(2*eps*math.log(len(hs)+1)):6.3f}  sqrt(eps/2pi)={math.sqrt(eps/(2*math.pi)):.3f}")

if __name__ == "__main__":
    Ks = [int(x) for x in sys.argv[1:]] or [64, 128, 256]
    for K in Ks:
        print(f"K={K}")
        js = list(range(K // 2 + 1, K - 1))
        row("P2", [1 << a for a in range(K + 1)], js)
        H = []
        p3 = 1
        while p3 <= (1 << K):
            h = p3
            while h <= (1 << K):
                H.append(h); h *= 2
            p3 *= 3
        row("H", H, js)
    for nb in [6, 10, 16, 24, 32]:
        s = [k * k for k in range(nb + 1)]
        hs = []
        for k in range(nb):
            q = 1 << (s[k + 1] - s[k])
            cs = {1, q - 1, q // 2} | {1 << i for i in range(s[k + 1] - s[k])} | {random.randrange(1, q) for _ in range(64)}
            hs += [c << s[k] for c in cs if 1 <= c < q]
        print(f"blocks={nb} (M=2^{s[nb]})")
        row("BLK", hs, s[nb // 2: nb])
