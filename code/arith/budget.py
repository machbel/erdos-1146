"""(d) budget statistics of the atoms of a dual measure.
For each atom theta and each component C (apex m, |E|): level l=log2 h(m), reach r=min(K, log2(rho/|E|)), size s=r-l.
Prints, nu-weighted: distribution of sum of sizes of components with s>=S0 (bits), relative to K.
usage: budget.py CERT [S0]"""
import sys, json, math
from fractions import Fraction
c=json.load(open(sys.argv[1])); K=c['K']; M=1<<K
S0=float(sys.argv[2]) if len(sys.argv)>2 else 6.0
rho=Fraction(1,8)
l3=math.log2(3)
pts=[(a,b) for b in range(0,int(K/l3)+1) for a in range(0,K+1) if (1<<a)*3**b<=M]
def comps(th):
    und={}
    for (a,b) in pts:
        h=(1<<a)*3**b
        x=(th*h)%1
        if x>Fraction(1,2): x-=1
        if abs(x)<rho: und[(a,b)]=x/h   # E
    res=[]
    for (a,b),E in und.items():
        if (a-1,b) in und or (a,b-1) in und: continue
        lev=a+b*l3
        r=K if E==0 else min(K, math.log2(float(rho))-math.log2(abs(float(E))) if abs(E)>0 else K)
        if E!=0:
            # exact log2 of |E| for tiny E
            r=min(K, math.log2(rho.numerator/rho.denominator) - (math.log2(abs(E.numerator))-math.log2(E.denominator)))
        res.append((r-lev,(a,b),lev,r))
    return sorted(res,reverse=True)
nu=sorted(c['nu'],key=lambda t:-t[2]); tot=sum(w for _,_,w in nu)
rows=[]
for p,q,w in nu:
    th=Fraction(int(p),int(q))
    cs=comps(th)
    big=[t for t in cs if t[0]>=S0]
    S=sum(t[0] for t in big)
    rmax=max((t[3] for t in big),default=0)
    # meet level
    if big:
        ma=min(t[1][0] for t in big); mb=min(t[1][1] for t in big); meet=ma+mb*l3
        ja=max(t[1][0] for t in big); jb=max(t[1][1] for t in big); join=ja+jb*l3
    else: meet=0; join=0
    rows.append((w/tot,S,len(big),rmax-meet,join-meet,th,big))
print("K",K,"S0",S0)
import statistics
ws=sum(r[0] for r in rows)
print("nu-mean of sum sizes / K:", sum(r[0]*r[1] for r in rows)/K)
print("nu-mean #big:", sum(r[0]*r[2] for r in rows))
print("nu-mean excess  S-(rmax-meet):", sum(r[0]*(r[1]-r[3]) for r in rows))
print("nu-mean excess per big:", sum(r[0]*(r[1]-r[3]) for r in rows)/sum(r[0]*r[2] for r in rows))
print("max excess:", max(r[1]-r[3] for r in rows), "min:", min(r[1]-r[3] for r in rows))
# histogram of S/K weighted
import collections
hist=collections.Counter()
for r in rows: hist[round(r[1]/K,1)]+=r[0]
print("hist S/K:", sorted((k,round(v,3)) for k,v in hist.items()))
hist=collections.Counter()
for r in rows: hist[int(round((r[1]-r[3])/4))*4]+=r[0]
print("hist excess bits:", sorted((k,round(v,3)) for k,v in hist.items()))
rows.sort(key=lambda r:-(r[1]-r[3]))
for r in rows[:8]:
    print(f"w={r[0]:.4f} S={r[1]:.1f} n={r[2]} rmax-meet={r[3]:.1f} join-meet={r[4]:.1f} th~{float(r[5]):.3e}", [(round(t[0],1),t[1],round(t[3],1)) for t in r[6]])
