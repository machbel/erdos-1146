# Regime theta >= M^{-1/2}.  (1) N_rho(n) = #{j>=1 : ||n/2^j|| >= rho}, rho = 1/9, for n = 3^b:
# proportion N_rho(3^b)/log2(3^b), its minimum and mean over b.  (2) exact uniform detection on
# T_M = {2^a 3^b <= M} of theta = 2^{-k}, M = 4^k (the frequency M^{-1/2}).  Exact integer arithmetic.
import math
def N(n):
    c=0; j=1
    while (1<<j) <= 9*n:            # for 2^j > 9n, n/2^j < 1/9: undetected
        r=n & ((1<<j)-1); d=1<<j
        if 9*min(r,d-r) >= d: c+=1
        j+=1
    return c
B=3000; pr=[]
for b in range(20,B+1):
    n=3**b; pr.append((N(n)/(b*math.log2(3)),b))
print('b in [20,%d]: min N/log2(3^b) = %.3f at b=%d, mean = %.3f, max = %.3f'%(B,min(pr)[0],min(pr)[1],sum(p for p,_ in pr)/len(pr),max(pr)[0]))
for lo,hi in ((20,100),(100,500),(500,1500),(1500,3000)):
    s=[p for p,b in pr if lo<=b<hi]; print('  b in [%d,%d): min %.3f mean %.3f'%(lo,hi,min(s),sum(s)/len(s)))
print('uniform detection of theta=2^-k on T_M, M=4^k:')
for k in (20,40,80,160,320):
    M=4**k; tot=0; det=0; b=0; p3=1
    while p3<=M:
        a=0; h=p3
        while h<=M:
            tot+=1
            if a<k:
                j=k-a; r=p3 & ((1<<j)-1); d=1<<j
                if 9*min(r,d-r)>=d: det+=1
            a+=1; h<<=1
        b+=1; p3*=3
    print('  k=%d |T_M|=%d detected fraction %.4f'%(k,tot,det/tot))
