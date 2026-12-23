# For rationals theta=r/q: C2 = Cesaro mean of f(2^a theta) over a (periodic part),
# C3 likewise for 3^b. f(x)=4 sin^2(pi x)=2-2cos(2 pi x).
# Also eta_G for G=<2,3> mod m (gcd(m,6)=1): invariant orbit measure value 2-2Re eta.
import sys, numpy as np
from math import gcd
def orbit(g, m):
    s=[1%m]; x=(g)%m
    while x!=1%m:
        s.append(x); x=(x*g)%m
    return s
def eta_all(H, m):
    ind=np.zeros(m); ind[list(H)]=1
    return np.fft.fft(ind).conj()/len(H)   # eta(r)=(1/|H|) sum_h e(hr/m)
def strip(q,p):
    v=0
    while q%p==0: q//=p; v+=1
    return q,v
Q=int(sys.argv[1])
best=[]; bestG=[]
for q in range(2,Q+1):
    q2,v2=strip(q,2)   # C2: denominator after removing 2-part
    q3,v3=strip(q,3)
    # C2(r/q): for a>=v2, 2^a r/q = 2^{a-v2} r/q2 ; orbit of 2 mod q2 (q2 odd)
    if q2>1:
        e2=eta_all(orbit(2,q2),q2).real
    if q3>1:
        e3=eta_all(orbit(3,q3),q3).real
    r=np.array([r for r in range(1,q) if gcd(r,q)==1])
    c2=np.zeros(len(r)) if q2==1 else 2-2*e2[r%q2]
    c3=np.zeros(len(r)) if q3==1 else 2-2*e3[r%q3]
    s=c2+c3; i=int(np.argmin(s))
    best.append((s[i],q,int(r[i]),c2[i],c3[i]))
    if gcd(q,6)==1:
        G=set()
        for x in orbit(2,q):
            for y in orbit(3,q): G.add(x*y%q)
        eg=eta_all(G,q).real[r]; j=int(np.argmax(eg))
        bestG.append((eg[j],q,int(r[j]),len(G)))
best.sort(); bestG.sort(reverse=True)
print("min C2+C3 over rationals r/q, q<=",Q)
for t in best[:25]: print("  %.5f q=%d r=%d C2=%.4f C3=%.4f"%t)
print("max Re eta_<2,3> (invariant orbit measure gives sup_h int f_h = 2-2eta)")
for t in bestG[:15]: print("  %.5f m=%d r=%d |G|=%d"%t)
