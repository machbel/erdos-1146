import sys, json, time, math
from core import Problem
from verify import load_mu
import arith
fn = sys.argv[1]
c = json.load(open(fn)); K = c['K']; P = Problem(K, 0); mu = load_mu(P, c['mu_lp']); t = c.get('LP_final') or c['LP']
t0 = time.time()
pts = arith.padic_oracle(P, mu, 0.985 * t, B=int(sys.argv[2]) if len(sys.argv) > 2 else 1 << 16)
print(f"K={K} LP={t:.5f}: {len(pts)} points below 0.985 LP in {time.time()-t0:.0f}s; lowest:")
tot = math.fsum(mu)
for f, th in pts[:10]:
    ex = sum(w / tot * 4 * math.sin(math.pi * ((h * th.numerator) % th.denominator) / th.denominator) ** 2 for (h, a, b), w in zip(P.T, mu) if w > 0)
    print(f"   F={f:.5f} (direct {ex:.5f}) = {f/t:.4f} LP at {th.numerator}/{'2^%d' % (th.denominator.bit_length()-1) if th.denominator & (th.denominator-1) == 0 else th.denominator}")
