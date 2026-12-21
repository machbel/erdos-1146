"""Tables, fits and structure of the optimisers from results*.jsonl and certs/.   usage: python analyze.py"""
import json, glob, os, math
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

def load():
    best = {}
    for fn in glob.glob(os.path.join(HERE, 'results*.jsonl')):
        for line in open(fn):
            r = json.loads(line)
            k = (r['K'], r['lw'])
            L, U = best.get(k, (None, None))
            if r.get('L') is not None and (L is None or r['L'] > L): L = r['L']
            if U is None or r['U'] < U: U = r['U']
            best[k] = (L, U)
    return best

def table(best):
    Ks = sorted({k for k, _ in best})
    print("| K | " + " | ".join(f"omega={2**lw}: [L, U]" for lw in (0, 2, 4)) + " |")
    print("|---|---|---|---|")
    for K in Ks:
        row = []
        for lw in (0, 2, 4):
            if (K, lw) in best:
                L, U = best[(K, lw)]
                row.append(f"[{'-' if L is None else format(math.floor(L*1e4)/1e4, '.4f')}, {math.ceil(U*1e4)/1e4:.4f}]")
            else:
                row.append("")
        print(f"| {K} | " + " | ".join(row) + " |")

MODELS = {
    'a + b/x': (lambda x: np.vstack([np.ones_like(x), 1 / x]).T),
    'a + b/ln x': (lambda x: np.vstack([np.ones_like(x), 1 / np.log(x)]).T),
    'b/ln x': (lambda x: np.vstack([1 / np.log(x)]).T),
    'a + b/sqrt x': (lambda x: np.vstack([np.ones_like(x), 1 / np.sqrt(x)]).T),
    'a + b/x + c/x^2': (lambda x: np.vstack([np.ones_like(x), 1 / x, 1 / x ** 2]).T),
}

def fit_set(x, y, label, xpred=()):
    print(f"\n{label}: {len(x)} points, x = {int(x[0])}..{int(x[-1])}")
    out = {}
    for name, f in MODELS.items():
        coef, *_ = np.linalg.lstsq(f(x), y, rcond=None)
        res = f(x) @ coef - y
        out[name] = lambda xx, f=f, coef=coef: f(xx) @ coef
        print(f"  {name:18s} coef={np.round(coef, 4)}  rms={float(np.sqrt(np.mean(res**2))):.5f}  max|res|={float(np.max(np.abs(res))):.5f}"
              + (f"  limit a={coef[0]:.3f}" if name.startswith('a') else "  limit 0"))
    c = np.polyfit(np.log(x), np.log(y), 1)
    res = np.exp(np.polyval(c, np.log(x))) - y
    out['C x^-g'] = lambda xx, c=c: np.exp(np.polyval(c, np.log(xx)))
    print(f"  {'C x^-g':18s} C={math.exp(c[1]):.4f} g={-c[0]:.4f}  rms={float(np.sqrt(np.mean(res**2))):.5f}  max|res|={float(np.max(np.abs(res))):.5f}  limit 0")
    for xp in xpred:
        print(f"    prediction at x={xp}: " + "  ".join(f"{n}: {float(g(np.array([float(xp)]))[0]):.4f}" for n, g in out.items()))
    return out

def fits(best, lw, Kmin=20):
    pts = [(K, L, U) for (K, l), (L, U) in sorted(best.items()) if l == lw and K >= Kmin]
    tp = [(K, 0.5 * (L + U)) for K, L, U in pts if L is not None and U - L < 0.012 * U]
    if len(tp) >= 5:
        K = np.array([p[0] for p in tp], float); y = np.array([p[1] for p in tp])
        out = fit_set(K - lw, y, f"omega=2^{lw}, midpoints of the tight intervals (U-L < 1.2% of U), K >= {Kmin}, x = K - log2(omega)")
        rest = [(Kk, L, U) for Kk, L, U in pts if Kk > K[-1]]
        if rest:
            print("  extrapolation of these fits against the certified bounds at larger K (value - U in brackets;")
            print("  a positive bracket means that the extrapolation contradicts the certified upper bound):")
            for Kk, L, U in rest:
                xx = np.array([float(Kk - lw)])
                print(f"    K={Kk}: [L,U]=[{'-' if L is None else format(L, '.4f')}, {U:.4f}]  "
                      + "  ".join(f"{n}: {float(g(xx)[0]):.4f} ({float(g(xx)[0]) - U:+.4f})" for n, g in out.items()))
    if len(pts) >= 5:
        K = np.array([p[0] for p in pts], float); y = np.array([p[2] for p in pts])
        fit_set(K - lw, y, f"omega=2^{lw}, certified upper bounds U for all K >= {Kmin}", xpred=(128, 256, 1024))

_DS = {}
CLASSES = ['tiny', 'low', 'k/2^i', 'k/3^j', 'k/2^i3^j', 'other']
def classify(th, K, lw):
    """type of a frequency theta (M = 2^K), tested in this order:
       'tiny'      M*theta <= 16*omega;
       'k/2^i'     |theta - k/2^i| <= 1/(2M) for some 2^i <= M/1024 (any numerator k);
       'k/3^j'     the same with 3^j <= M/1024;
       'k/2^i3^j'  the same with D = 2^i 3^j <= M/1024, i, j >= 1;
       'low'       none of these and M*theta < 4096;
       'other'     none of these.
    Returns (type, nearest fraction of that type with the smallest denominator).
    Chance that a uniformly random theta gets the type k/2^i or k/3^j: at most sum_D D/M <= 0.4%;
    the type k/2^i3^j: about 0.0012*K (4% at K=32)."""
    M = 1 << K
    if th * M <= 16 * (1 << lw):
        return 'tiny', None
    if K not in _DS:
        p2 = [1 << i for i in range(1, K) if (1 << i) * 1024 <= M]
        p3 = [3 ** j for j in range(1, K) if 3 ** j * 1024 <= M]
        mx = sorted((1 << i) * 3 ** j for i in range(1, K) for j in range(1, K) if (1 << i) * 3 ** j * 1024 <= M)
        _DS[K] = (p2, p3, mx)
    for name, Ds in zip(('k/2^i', 'k/3^j', 'k/2^i3^j'), _DS[K]):
        for D in Ds:
            k = round(th * D)
            if k >= 1 and abs(th - Fraction(k, D)) * M * 2 <= 1:
                return name, Fraction(k, D)
    return ('low' if th * M < 4096 else 'other'), None

def structure(K, lw, top=12):
    fn = os.path.join(HERE, 'certs', f'cert_K{K}_w{lw}.json')
    if not os.path.exists(fn): return
    c = json.load(open(fn)); M = 1 << K
    print(f"\n--- structure at K={K}, omega=2^{lw}: LP={c['LP']:.5f}, |supp mu|={len(c['mu_lp'])} of |T|={c['nT']}, |supp nu|={len(c['nu'])}")
    mass = {}; atoms = []
    for p, q, w in c['nu']:
        th = Fraction(int(p), int(q))
        cl, fr = classify(th, K, lw)
        mass[cl] = mass.get(cl, 0) + w
        atoms.append((w, th, cl, fr))
    print("  nu mass by type of frequency:", {k: round(mass.get(k, 0), 3) for k in CLASSES})
    oct_ = np.zeros(K + 1)
    for w, th, cl, fr in atoms:
        oct_[min(K, int(math.floor(-math.log2(float(th)))))] += w
    print("  nu mass by octave floor(log2(1/theta)) = 1..K:", np.round(oct_[1:], 3).tolist())
    atoms.sort(reverse=True)
    print("  largest atoms: " + "; ".join(
        f"{w:.3f}@{(str(fr) if fr is not None and fr.denominator < 10**6 else ('%.3g/M' % (float(th)*M)))}"
        f"{'' if fr is None or fr == th else ('%+.2f/M' % (float(th - fr) * M))}" for w, th, cl, fr in atoms[:top]))
    # mu
    mu = c['mu_lp']
    P2 = sum(w for a, b, w in mu if b == 0); P3 = sum(w for a, b, w in mu if a == 0)
    band = sum(w for a, b, w in mu if 2 * (1 << a) * 3 ** b > M)
    inter = sum(w for a, b, w in mu if a > 0 and b > 0 and 2 * (1 << a) * 3 ** b <= M)
    one = sum(w for a, b, w in mu if a == 0 and b == 0)
    print(f"  mu mass: powers of 2 (b=0) {P2:.3f}, powers of 3 (a=0) {P3:.3f} (h=1 counted in both: {one:.3f}), "
          f"top band h>M/2 {band:.3f}, interior (a,b>0, h<=M/2) {inter:.3f}")
    sc = np.zeros(K + 1)
    for a, b, w in mu:
        sc[min(K, int(math.floor(a + b * math.log2(3) + 1e-12)))] += w
    q = K // 4
    print("  mu mass by quarter of the scale log2 h:", [round(float(sc[i * q:(i + 1) * q if i < 3 else K + 1].sum()), 3) for i in range(4)],
          " last 3 octaves:", round(float(sc[K - 2:].sum()), 3))
    mx = sorted(mu, key=lambda t: -t[2])[:8]
    print("  largest mu atoms (a,b,weight):", [(a, b, round(w, 4)) for a, b, w in mx])

def structure_table(lw=0):
    print(f"\nomega=2^{lw}")
    print("| K | LP | nu: " + " | ".join(CLASSES) + " | den<=64 | den>2^(K/2) | nu(1/2) | nu(1/3) | mu: b=0 | a=0 | band | interior | supp mu / T |")
    print("|" + "---|" * (len(CLASSES) + 11))
    for fn in sorted(glob.glob(os.path.join(HERE, 'certs', f'cert_K*_w{lw}.json')), key=lambda f: json.load(open(f))['K']):
        c = json.load(open(fn)); K = c['K']; M = 1 << K
        mass = dict.fromkeys(CLASSES, 0.0); n2 = n3 = d64 = dbig = 0.0
        for p, q, w in c['nu']:
            th = Fraction(int(p), int(q))
            cl, fr = classify(th, K, lw)
            mass[cl] += w
            if th == Fraction(1, 2): n2 += w
            if th == Fraction(1, 3): n3 += w
            if fr is not None and fr.denominator <= 64: d64 += w
            if fr is not None and fr.denominator > 2 ** (K / 2): dbig += w
        mu = c['mu_lp']
        P2 = sum(w for a, b, w in mu if b == 0); P3 = sum(w for a, b, w in mu if a == 0)
        band = sum(w for a, b, w in mu if 2 * (1 << a) * 3 ** b > M)
        inter = sum(w for a, b, w in mu if a > 0 and b > 0 and 2 * (1 << a) * 3 ** b <= M)
        print(f"| {K} | {c['LP']:.4f} | " + " | ".join(f"{mass[k]:.3f}" for k in CLASSES)
              + f" | {d64:.3f} | {dbig:.3f} | {n2:.3f} | {n3:.3f} | {P2:.3f} | {P3:.3f} | {band:.3f} | {inter:.3f} | {len(mu)}/{c['nT']} |")

if __name__ == '__main__':
    best = load()
    table(best)
    for lw in (0, 2, 4):
        fits(best, lw, Kmin=20)
    fits(best, 0, Kmin=10)
    print("\nK, U, U*ln(K), K*(U-0.68)   (omega = 1)")
    for (K, l), (L, U) in sorted(best.items()):
        if l == 0:
            print(f"  {K:3d}  {U:.4f}  {U*math.log(K):.3f}  {K*(U-0.68):.2f}")
    structure_table(0)
    structure_table(4)
    for K, lw in ((16, 0), (24, 0), (32, 0), (32, 4), (64, 0), (96, 0)):
        structure(K, lw)
