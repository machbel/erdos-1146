# min over rationals r/q (q<=Q) of C2+C3, C2/C3 = Cesaro means of f(2^a th), f(3^b th), f=4sin^2(pi x)
import sys, numpy as np
from math import gcd
def orbit(g,m):
    s=[1%m]; x=g%m
    while x!=1%m: s.append(x); x=x*g%m
    return s
def strip(q,p):
    while q%p==0: q//=p
    return q
cache={}
def eta(g,m):
    k=(g,m)
    if k not in cache:
        ind=np.zeros(m); ind[orbit(g,m)]=1
        cache[k]=(np.fft.fft(ind).real/ind.sum())   # real part is symmetric
    return cache[k]
Q0,Q=int(sys.argv[1]),int(sys.argv[2])
res=[]
for q in range(Q0,Q+1):
    q2,q3=strip(q,2),strip(q,3)
    if q2==1 or q3==1: continue          # 6-smooth-free part trivial cases: C2+C3>=2 proved
    r=np.arange(1,q); r=r[np.gcd(r,q)==1]
    s=(2-2*eta(2,q2)[r%q2])+(2-2*eta(3,q3)[r%q3])
    i=int(np.argmin(s)); res.append((float(s[i]),q,int(r[i])))
    if len(cache)>4000: cache.clear()
res.sort()
for t in res[:30]: print("%.5f q=%d r=%d"%t)
