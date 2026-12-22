"""(d) S(theta)=mean_a f(2^a th)+mean_b f(3^b th)+mean_{top band} f(h th) over the atoms of a dual measure."""
import sys, json, math
from fractions import Fraction
import mpmath as mp
mp.mp.prec=260
for fn in sys.argv[1:]:
    c=json.load(open(fn)); K=c['K']; M=1<<K; l3=math.log2(3); K3=int(K/l3)
    A=[1<<a for a in range(K+1)]; B=[3**b for b in range(K3+1)]
    T=[(1<<a)*3**b for b in range(K3+1) for a in range(K+1) if M//2<(1<<a)*3**b<=M]
    def f(th,h):
        x=(th*h)%1
        return float(4*mp.sin(mp.pi*mp.mpf(x.numerator)/x.denominator)**2)
    nu=c['nu']; tot=sum(w for _,_,w in nu); rows=[]
    for p,q,w in nu:
        th=Fraction(int(p),int(q))
        sa=sum(f(th,h) for h in A)/len(A); sb=sum(f(th,h) for h in B)/len(B); st=sum(f(th,h) for h in T)/len(T)
        rows.append((sa+sb+st,sa,sb,st,w/tot,th))
    rows.sort(key=lambda r:r[0])
    print("K",K,"nu-mean S =",round(sum(r[0]*r[4] for r in rows),4)," min S over atoms =",round(rows[0][0],4))
    for r in rows[:6]:
        print("   S=%.3f a=%.3f b=%.3f top=%.3f w=%.4f th~%.3e log2(M th)=%.1f den bits=%d"%(r[0],r[1],r[2],r[3],r[4],float(r[5]),math.log2(float(r[5]))+K,r[5].denominator.bit_length()-1))
    import collections
    h=collections.Counter()
    for r in rows: h[round(r[0]*5)/5]+=r[4]
    print("   hist S:",sorted((k,round(v,3)) for k,v in h.items()))
