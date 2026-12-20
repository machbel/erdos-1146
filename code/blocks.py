# Checks for Proposition 3' (block lemma): for a convergent p/q of beta=log_2 3 and any b0, the q points
# u_{b0+j} = {g - (b0+j) beta}, 0<=j<q, hit every interval I of length |I| at least q|I|-2 times.
# beta to 80 digits via decimal; random g, b0, intervals. Also lists convergents of log_2 3.
from decimal import Decimal as D, getcontext, ROUND_FLOOR
import random
def frac(x): return x - x.to_integral_value(rounding=ROUND_FLOOR)   # true fractional part in [0,1)
getcontext().prec=80
beta=D(3).ln()/D(2).ln()
# continued fraction
x=beta; a=[]; 
for _ in range(25):
    ai=int(x); a.append(ai); x=1/(x-ai)
p0,q0,p1,q1=1,0,a[0],1; conv=[(p1,q1)]
for ai in a[1:]:
    p0,q0,p1,q1=p1,q1,ai*p1+p0,ai*q1+q0; conv.append((p1,q1))
print('partial quotients of log_2 3:',a[:20])
print('convergent denominators:',[q for p,q in conv[:16]])
random.seed(3); worst=10**9
for (p,q) in conv[1:9]:
    for t in range(300):
        g=D(random.random()); b0=random.randint(0,10**6)
        pts=sorted(frac(g-(b0+j)*beta) for j in range(q))
        for _ in range(20):
            s=D(random.random()); L=D(random.random())*D('0.5')
            cnt=sum(1 for y in pts if frac(y-s)<=L)
            worst=min(worst, cnt-(q*L-2))
print('min over tests of count-(q|I|-2) =',float(worst),'(must be >= 0)')
