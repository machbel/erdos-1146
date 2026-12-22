"""(d) nu-averages of f over a-axis, b-axis, top bands, for a dual-measure certificate."""
import sys, json, math
from fractions import Fraction
import mpmath as mp
mp.mp.prec=200
for fn in sys.argv[1:]:
    c=json.load(open(fn)); K=c['K']; M=1<<K
    l3=math.log2(3)
    nu=c['nu']; tot=sum(w for _,_,w in nu)
    def f(th,h):
        x=(th*h)%1
        return float(4*mp.sin(mp.pi*mp.mpf(x.numerator)/x.denominator)**2)
    A=[1<<a for a in range(K+1)]
    B=[3**b for b in range(int(K/l3)+1)]
    def band(lo,hi):
        return [(1<<a)*3**b for b in range(int(K/l3)+1) for a in range(K+1) if (1<<a)*3**b<=M and (1<<a)*3**b*(2**lo)> M*1.0/ (2**(hi-lo)) * (2**(lo)) and (1<<a)*3**b > M>>hi and (1<<a)*3**b <= M>>lo]
    T1=band(0,1); T4=band(0,4); T16=band(0,K//4)
    sets={'a-axis':A,'b-axis':B,'top1':T1,'top4':T4,'topK/4':T16}
    res={}
    for name,S in sets.items():
        tot_f=0
        mx=0
        for h in S:
            v=sum(w*f(Fraction(int(p),int(q)),h) for p,q,w in nu)/tot
            tot_f+=v; mx=max(mx,v)
        res[name]=(tot_f/len(S),mx,len(S))
    print("K",K,"U",c.get('U_float'), {k:(round(v[0],4),round(v[1],4),v[2]) for k,v in res.items()})
    print("   sum a+b+top1 =",round(res['a-axis'][0]+res['b-axis'][0]+res['top1'][0],4), " a+b+top4=",round(res['a-axis'][0]+res['b-axis'][0]+res['top4'][0],4))
