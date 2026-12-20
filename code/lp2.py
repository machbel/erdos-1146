# LP value v(N): max over probability weights w on 3-smooth h<=N/4 (or powers of 2 with kind=p2) of
#   min over theta in grid (1/(R N))Z, 16/N <= theta <= 1/2, of w{h : ||h theta|| > 0.1}.
# Solved by constraint generation (scipy HiGHS). Usage: python lp2.py N s3|p2 [R]
import numpy as np, sys, time
from scipy.optimize import linprog
N=int(sys.argv[1]); kind=sys.argv[2]; rho=0.1; omega=16; R=int(sys.argv[3]) if len(sys.argv)>3 else 8
H=sorted({2**a*3**b for a in range(64) for b in range(41) if 2**a*3**b<=N//4}) if kind=='s3' else [2**a for a in range(64) if 2**a<=N//4]
H=np.array(H,dtype=np.float64); m=len(H); G=R*N
lo=omega*R; hi=G//2
def bad(th,hs): x=np.outer(th,hs)%1.0; return (np.minimum(x,1-x)>rho)
rng=np.random.default_rng(1)
Th=list((rng.integers(lo,hi,300))/G)
# seed with 3-smooth rationals j/q, j small
for q in H:
    for j in range(1,4):
        if j/q>=omega/N and j/q<=0.5: Th.append(j/q)
t0=time.time()
for it in range(400):
    B=bad(np.array(Th),H).astype(float)
    c=np.zeros(m+1); c[-1]=-1
    res=linprog(c,A_ub=np.hstack([-B,np.ones((len(Th),1))]),b_ub=np.zeros(len(Th)),A_eq=[list(np.ones(m))+[0]],b_eq=[1],bounds=[(0,None)]*m+[(None,None)],method='highs')
    w=res.x[:m]; t=res.x[-1]; act=w>1e-9; hs=H[act]; ws=w[act]
    worst=(1e9,None); CH=150_000
    for s in range(lo,hi,CH):
        th=np.arange(s,min(s+CH,hi))/G; x=np.outer(th,hs)%1.0; val=(np.minimum(x,1-x)>rho)@ws
        i=int(np.argmin(val))
        if val[i]<worst[0]: worst=(val[i],th[i])
    if worst[0]>=t-1e-9: break
    Th.append(worst[1])
print(kind,'N=2^%d |H|=%d v=%.4f iters=%d time=%.0fs'%(round(np.log2(N)),m,worst[0],it,time.time()-t0),flush=True)
