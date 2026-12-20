# Fixed measure mu_M = 1/4(powers of 2) + 1/4(powers of 3) + 1/4(top band [rho M/omega, M]) + 1/4(uniform on T_M),
# evaluated EXACTLY (integer arithmetic) at structured adversarial frequencies for large M:
# theta = sums of up to 3 terms +-n_i/(2^k_i 3^j_i) (small n_i), plus local random perturbations; then greedy local search.
import random, sys, math
from fractions import Fraction as Fr
L2=int(sys.argv[1]); M=2**L2; rho=Fr(1,10); omega=16
T=sorted(2**a*3**b for a in range(L2+1) for b in range(int(L2/1.58)+2) if 2**a*3**b<=M)
p2=[h for h in T if h&(h-1)==0]; p3=[3**b for b in range(60) if 3**b<=M]
band=[h for h in T if h*omega>=rho*M]
w={}
for g in (p2,p3,band,T):
    for h in g: w[h]=w.get(h,0)+0.25/len(g)
H=list(w); W=[w[h] for h in H]
def det(th):
    p,q=th.numerator,th.denominator; s=0.0
    for h,wh in zip(H,W):
        r=(h*p)%q; d=min(r,q-r)
        if 10*d>=q: s+=wh
    return s
def ok(th): return Fr(omega,M)<=th<=Fr(1,2)
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 0)
best=(9,None)
def rnd_term():
    k=random.randint(0,L2); j=random.randint(0,int(L2/1.58))
    return Fr(random.choice([1,1,1,2,3,5,7])*random.choice([1,-1]),2**k*3**j)
for it in range(4000):
    th=sum((rnd_term() for _ in range(random.randint(1,3))),Fr(0))
    th=abs(th-round(th))
    if random.random()<0.3: th+=Fr(random.randint(-50,50),M*random.choice([1,10,100]))
    th=abs(th); th=min(th%1,1-th%1)
    if not ok(th): continue
    d=det(th)
    if d<best[0]: best=(d,th)
# local search around best
th=best[1]
for it in range(3000):
    c=th+Fr(random.randint(-1000,1000),M*random.choice([1,4,64,1024]))
    c=min(c%1,1-c%1)
    if ok(c):
        d=det(c)
        if d<=best[0]: best=(d,c); th=c
print('M=2^%d |T|=%d  min det over structured search = %.4f at theta ~ %.12g'%(L2,len(T),best[0],float(best[1])))
