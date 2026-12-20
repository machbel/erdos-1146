# Exact branch-and-bound: minimise  F(theta) = D2/|P2| + D3/|P3|  over theta in [M^{-1/2}, 1/2],
# where D2 = #{2^a<=M : ||2^a theta|| >= 1/9}, D3 = #{3^b<=M : ||3^b theta|| >= 1/9}.
# Intervals [n/2^t,(n+1)/2^t]; lower bound = number of h whose image interval is certainly in [1/9,8/9] mod 1.
import sys, math
L2=int(sys.argv[1]); M=2**L2
P2=[2**a for a in range(L2+1)]; P3=[3**b for b in range(200) if 3**b<=M]
w2=1/len(P2); w3=1/len(P3)
def certain(n,t,h):
    lo=n*h; hi=lo+h; den=1<<t
    if hi-lo>=den: return False
    q,r=divmod(lo,den); q2,r2=divmod(hi,den)
    if q!=q2: return False
    return 9*r>=den and 9*r2<=8*den
def exact(num,den):  # value at theta=num/den
    s=0.0
    for h,w in ((x,w2) for x in P2):
        r=(h*num)%den; 
        if 9*min(r,den-r)>=den: s+=w
    for h in P3:
        r=(h*num)%den
        if 9*min(r,den-r)>=den: s+=w3
    return s
sq=math.isqrt(M)   # theta >= 1/sq roughly M^{-1/2}
T=L2+5
best=[9.0,None]
# incumbent: theta=1/2^k near M^{-1/2}
for k in range(1,L2):
    th_num,th_den=1,2**k
    if th_den<=sq:
        v=exact(th_num,th_den)
        if v<best[0]: best=[v,(th_num,th_den)]
nodes=0
def lb(n,t):
    s=0.0
    for h in P2:
        if certain(n,t,h): s+=w2
    for h in P3:
        if certain(n,t,h): s+=w3
    return s
sys.setrecursionlimit(10000)
def dfs(n,t):
    global nodes
    nodes+=1
    # interval [n/2^t,(n+1)/2^t]; require (n+1)/2^t >= 1/sq
    if (n+1)*sq < (1<<t): return
    if lb(n,t)>=best[0]: return
    if t>=T:
        num=2*n+1; den=1<<(t+1)
        if num*sq>=den:
            v=exact(num,den)
            if v<best[0]: best[0]=v; best[1]=(num,den)
        return
    dfs(2*n,t+1); dfs(2*n+1,t+1)
dfs(0,1)
num,den=best[1]
print('L2=%d |P2|=%d |P3|=%d  min (D2/|P2|+D3/|P3|) over theta>=M^-1/2 : %.4f at theta=%.6g (log2 theta=%.2f) nodes=%d'%(L2,len(P2),len(P3),best[0],num/den,math.log2(num/den),nodes),flush=True)
