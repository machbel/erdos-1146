"""(d) anatomy of the atoms of a dual measure nu: big undetected triangles of each atom.
usage: atoms.py CERT [ntop]"""
import sys, json, math
from fractions import Fraction
c=json.load(open(sys.argv[1])); K=c['K']; M=1<<K
ntop=int(sys.argv[2]) if len(sys.argv)>2 else 40
rho=Fraction(1,8)
L2=math.log(2); L3=math.log(3)
pts=[(a,b) for b in range(0,60) for a in range(0,K+1) if (1<<a)*3**b<=M]
def comps(th):
    U=set()
    for (a,b) in pts:
        x=(th*(1<<a)*3**b)%1
        if min(x,1-x)<rho: U.add((a,b))
    res=[]
    seen=set()
    for P in sorted(U,key=lambda p:p[0]*L2+p[1]*L3):
        if P in seen: continue
        a,b=P
        if (a-1,b) in U or (a,b-1) in U: continue
        # apex; flood
        st=[P]; comp=set([P])
        while st:
            q=st.pop()
            for d in ((1,0),(0,1)):
                r=(q[0]+d[0],q[1]+d[1])
                if r in U and r not in comp: comp.add(r); st.append(r)
        seen|=comp
        res.append((len(comp),P))
    return sorted(res,reverse=True), len(U)
def facs(q):
    i=0
    while q%2==0: q//=2; i+=1
    j=0
    while q%3==0: q//=3; j+=1
    return i,j,q
nu=sorted(c['nu'],key=lambda t:-t[2]); tot=sum(w for _,_,w in nu)
print("K",K,"|Lambda|",len(pts),"atoms",len(nu))
for p,q,w in nu[:ntop]:
    th=Fraction(int(p),int(q)); i,j,r=facs(th.denominator)
    cs,nU=comps(th)
    print(f"w={w/tot:.4f} th={float(th):.3e} num={th.numerator} den=2^{i}3^{j}*{r} log2(M th)={math.log2(float(th))+K:.1f} undet={nU/len(pts):.3f} big:", [(n,P) for n,P in cs[:5]])
