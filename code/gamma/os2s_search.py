r"""One-sided versus two-sided vertex boundary in small cyclic Cayley digraphs.

Graph: x -> x+h on Z/n, h in T.  For a set A:
  O(A)   = (A+T) \ A          heads of exits        (the quantity of problem 1146)
  O(A^c) = (A^c+T) & A        heads of entries
  I(A)   = (A^c-T) & A        tails of exits
  I(A^c) = (A-T) \ A          tails of entries
A symmetric stationary Gaussian level set has all four small in expectation
(REPORT.md, Theorem 2).  We compute, over all A with |A| = n/2 (exhaustive),
  m1 = min |O(A)|,   m2 = min max(|O(A)|,|O(A^c)|),   m4 = min max(all four).
Usage: python os2s_search.py n d trials [seed] [force]   (force: comma list of generators always in T)
"""
import sys, numpy as np
n=int(sys.argv[1]); d=int(sys.argv[2]); trials=int(sys.argv[3])
seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
force=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else []
rng=np.random.default_rng(seed)
mask=np.uint32((1<<n)-1)
A=np.arange(1<<n,dtype=np.uint32)
pc=np.bitwise_count(A)
A=A[pc==n//2]
C=(~A)&mask
def rot(X,h):
    h%=n
    return ((X<<np.uint32(h))|(X>>np.uint32(n-h)))&mask
def stats(T):
    U=np.zeros_like(A);Uc=np.zeros_like(A);D=np.zeros_like(A);Dc=np.zeros_like(A)
    for h in T:
        U|=rot(A,h);Uc|=rot(C,h);D|=rot(A,n-h);Dc|=rot(C,n-h)
    O=np.bitwise_count(U&C); Oc=np.bitwise_count(Uc&A)
    I=np.bitwise_count(Dc&A); Ic=np.bitwise_count(D&C)
    m1=int(O.min()); m2=int(np.maximum(O,Oc).min())
    m4=int(np.maximum(np.maximum(O,Oc),np.maximum(I,Ic)).min())
    i=int(np.argmin(O + 0.001*Oc.astype(float)))
    return m1,m2,m4,int(A[i]),int(Oc[np.argmin(O*100-Oc.astype(int))])
best=(0,None)
hist={}
for t in range(trials):
    rest=[x for x in range(1,n) if x not in force]
    T=sorted(force+list(rng.choice(rest,size=d-len(force),replace=False)))
    T=[int(x) for x in T]
    m1,m2,m4,a,ocmax=stats(T)
    key=(m1,m2,m4); hist[key]=hist.get(key,0)+1
    if m1==0: continue
    r=m4/m1
    if r>best[0]: best=(r,(T,m1,m2,m4,format(a,'0%db'%n)))
print("n=%d d=%d trials=%d force=%s"%(n,d,trials,force))
for k in sorted(hist): print("  (m1,m2,m4)=%s : %d"%(k,hist[k]))
print("  largest m4/m1 = %.3f at %s"%best)
