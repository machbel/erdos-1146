# Detection of a FIXED measure mu on 3-smooth h<=M:
# mu = 1/4 (powers of 2) + 1/4 (powers of 3) + 1/4 (top band h in [rho*M/omega, M]) + 1/4 (uniform on all 3-smooth <= M)
# det(theta) = mu{h : ||h theta|| > rho}; report min over theta in [omega/M, 1/2] on grid j/(R*M).
import numpy as np, sys, time
M=int(sys.argv[1]); R=int(sys.argv[2]) if len(sys.argv)>2 else 4; rho=0.1; omega=16
S=sorted({2**a*3**b for a in range(80) for b in range(60) if 2**a*3**b<=M})
S=np.array(S,dtype=np.float64)
p2=np.array([s for s in S if (s==2**int(round(np.log2(s))))]); p3=np.array([s for s in S if s==3**int(round(np.log(s)/np.log(3)))])
band=S[S>=rho*M/omega]
w={}
for grp in (p2,p3,band,S):
    for s in grp: w[s]=w.get(s,0)+0.25/len(grp)
hs=np.array(sorted(w)); ws=np.array([w[h] for h in hs])
G=R*M; lo=int(omega*R); hi=G//2
best=(9,None); CH=100000; t0=time.time()
for s in range(lo,hi,CH):
    th=np.arange(s,min(s+CH,hi))/G; x=np.outer(th,hs)%1.0
    val=(np.minimum(x,1-x)>rho)@ws; i=int(np.argmin(val))
    if val[i]<best[0]: best=(val[i],th[i])
th=best[1]
print('M=2^%d |H|=%d min det=%.4f at theta=%.10f (=%d/%d) time %.0fs'%(round(np.log2(M)),len(S),best[0],th,round(th*G),G,time.time()-t0),flush=True)
