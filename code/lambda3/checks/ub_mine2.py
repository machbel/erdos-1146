# Independent: U = max_h sum nu 4 sin^2(pi h p/q)/sum nu, with h over T=2^a3^b<=2^K, atoms in [1/M,1/2].
import json,sys,math
from fractions import Fraction
import mpmath as mp
mp.mp.dps=30
for f in sys.argv[1:]:
    c=json.load(open(f)); K=c['K']; M=1<<K
    T=[2**a*3**b for a in range(K+1) for b in range(K+1) if 2**a*3**b<=M]
    at=[(int(x,16),1<<c['P'],float(w)) for x,w in c['nu']]
    for p,q,w in at: assert Fraction(1,M)<=Fraction(p,q)<=Fraction(1,2) and w>=0
    tot=sum(w for _,_,w in at)
    best=0;bh=None
    for h in T:
        s=sum(w*4*math.sin(math.pi*((h*p)%q)/q)**2 for p,q,w in at)
        if s>best: best,bh=s,h
    # recompute argmax top in mpmath
    s=mp.fsum(mp.mpf(w)*4*mp.sin(mp.pi*mp.mpf((bh*p)%q)/q)**2 for p,q,w in at)/mp.fsum(mp.mpf(w) for _,_,w in at)
    print(f,K,len(T),len(at),'U=%.9f'%(best/tot),'mp=%s'%mp.nstr(s,12),'claimed',c.get('U_float'))
