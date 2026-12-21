# Independent upper-bound check: lambda <= max_h sum nu_j 4 sin^2(pi h p_j/q_j) for nu on [omega/M,1/2].
import json,glob,os,sys,math
from fractions import Fraction
d=sys.argv[1]; bad=0; n=0
for f in sorted(glob.glob(os.path.join(d,'certs','cert_*.json'))):
    c=json.load(open(f)); K=c['K']; lw=c['lw']; M=1<<K
    T=sorted(2**a*3**b for a in range(K+1) for b in range(K+1) if 2**a*3**b<=M)
    atoms=c.get('nu') or c.get('nu_atoms')
    tot=0.0; pts=[]
    for a in atoms:
        p,q,w=int(a[0]),int(a[1]),float(a[2])
        assert Fraction(p,q)>=Fraction(1<<lw,M) and Fraction(p,q)<=Fraction(1,2), f
        pts.append((p,q,w)); tot+=w
    U=max(sum(w*4*math.sin(math.pi*((h*p)%q)/q)**2 for p,q,w in pts) for h in T)/tot
    n+=1; ok=U<=c['U']+1e-9; bad+= not ok
    print(os.path.basename(f),K,lw,round(U,6),c['U'],'OK' if ok else 'FAIL')
print('checked',n,'fail',bad)
