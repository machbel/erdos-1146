# Numerical check of Theorem K3(ii): explicit measure nu on Z[1/6]/Z \ {0},
# nu = 1/2 B2 + 1/2 B3, B2: i uniform on [I0,I0+N), theta=k/2^i, 0<|k|<K Fejer weights;
# B3: j uniform on [J0,J0+N3), theta=k/3^j. Exact cost int f_h dnu for h=2^a 3^b
# (depends on h mod 2^i resp. mod 3^j; computed with Python ints).
import sys, math
I0,N,K=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
J0=round(I0/math.log2(3)); N3=round(N/math.log2(3))
w=[K-abs(k) for k in range(-K+1,K) if k!=0]; ks=[k for k in range(-K+1,K) if k!=0]; W=sum(w)
def f(x): return 4*math.sin(math.pi*x)**2
def cost2(a,b):
    tot=0.0
    for i in range(I0,I0+N):
        if a>=i: continue
        m=2**(i-a); u=pow(3,b,m)
        tot+=sum(wk*f(((u*k)%m)/m) for wk,k in zip(w,ks))/W
    return tot/N
def cost3(a,b):
    tot=0.0
    for j in range(J0,J0+N3):
        if b>=j: continue
        m=3**(j-b); u=pow(2,a,m)
        tot+=sum(wk*f(((u*k)%m)/m) for wk,k in zip(w,ks))/W
    return tot/N3
best=(0,None)
L=I0+N+12
for a in range(0,L+1):
    for b in range(0,round(L/math.log2(3))+1):
        c=0.5*cost2(a,b)+0.5*cost3(a,b)
        if c>best[0]: best=(c,(a,b))
print("I0=%d N=%d K=%d  max_h cost = %.4f at (a,b)=%s"%(I0,N,K,best[0],best[1]))
# beyond the range all atoms are covered exactly when a>=I0+N and b>=J0+N3; pure powers:
print("pure 3^b, b large: %.4f ; pure 2^a, a large: %.4f"%(0.5*cost2(0,400)+0.5*cost3(0,400),0.5*cost2(400,0)+0.5*cost3(400,0)))
