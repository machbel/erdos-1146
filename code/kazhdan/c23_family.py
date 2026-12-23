# Rationals with denominators q = d*2^i*3^j, d | gcd(2^n-1, 3^m-1): candidates for C2+C3 < 2.
import numpy as np
from math import gcd
def orbit(g,m):
    s=[1%m]; x=g%m
    while x!=1%m: s.append(x); x=x*g%m
    return s
def eta(g,m):
    ind=np.zeros(m); ind[orbit(g,m)]=1
    return np.fft.fft(ind).real/ind.sum()
ds=set()
for n in range(1,121):
    for m in range(1,81):
        g=gcd(2**n-1,3**m-1)
        g//= (2**(g%2==0)) # ensure odd handled below
        while g%2==0: g//=2
        while g%3==0: g//=3
        if 5<=g<=3*10**6: ds.add(g)
ds=sorted(ds); print(len(ds),"moduli d; largest",ds[-5:])
res=[]
for d in ds:
    for i in range(0,5):
        for j in range(0,3):
            q=d*2**i*3**j
            if q>2*10**7: continue
            q2=d*3**j; q3=d*2**i
            e2=eta(2,q2); e3=eta(3,q3)
            # r must be a unit mod q; r mod q2 and r mod q3 determined by CRT; scan r over units mod lcm
            L=q
            r=np.arange(1,L); r=r[(r%2!=0) if i>0 else slice(None)] if False else r
            r=r[np.gcd(r,L)==1]
            s=4-2*e2[r%q2]-2*e3[r%q3]
            k=int(np.argmin(s)); res.append((float(s[k]),q,int(r[k]),d,i,j))
res.sort()
for t in res[:25]: print("%.5f q=%d r=%d d=%d i=%d j=%d"%t)
