# r = +-1, larger structured denominators q = d*2^i*3^j, d | gcd(2^n-1,3^m-1) (n<=240, m<=150).
import math
from math import gcd
def cmean(g,m,x,cap=2*10**6):
    # mean of f(g^k x/m) over the orbit of x under multiplication by g (x unit mod m)
    s=0.0; y=x%m; k=0
    while True:
        s+=4*math.sin(math.pi*y/m)**2; k+=1; y=y*g%m
        if y==x%m: return s/k
        if k>cap: return None
ds=set()
for n in range(1,241):
    A=2**n-1
    for m in range(1,151):
        g=gcd(A,3**m-1)
        while g%2==0: g//=2
        while g%3==0: g//=3
        if g>=5: ds.add(g)
ds=sorted(ds); print(len(ds),"d; max",ds[-1])
res=[]
for d in ds:
    for i in range(0,7):
        for j in range(0,5):
            q=d*2**i*3**j; q2=d*3**j; q3=d*2**i
            for r in (1,q-1):
                c2=cmean(2,q2,r%q2); 
                if c2 is None: continue
                c3=cmean(3,q3,r%q3)
                if c3 is None: continue
                res.append((c2+c3,c2,c3,q,r,d,i,j))
res.sort()
for t in res[:20]: print("%.5f C2=%.4f C3=%.4f q=%d r=%d d=%d i=%d j=%d"%t)
