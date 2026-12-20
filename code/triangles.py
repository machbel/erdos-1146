# Checks the triangle lemma: for rho<=1/4 the undetected set U={(a,b): 2^a3^b<=M, ||2^a3^b theta||<rho}
# splits into grid-components, each equal to {Q>=m : h(Q)|E|<rho} (unique minimal element m), with
# theta = E mod (1/h(m))Z. Exact rational arithmetic (theta = p/q).
import random, sys
from fractions import Fraction as Fr
def check(theta, M, rho):
    pts=[(a,b) for a in range(0,200) for b in range(0,130) if 2**a*3**b<=M]
    T=set(pts); h=lambda P:2**P[0]*3**P[1]
    def res(P):
        x=(h(P)*theta)%1
        return x if x<Fr(1,2) else x-1
    U={P for P in pts if abs(res(P))<rho}
    seen=set(); ncomp=0
    for P in U:
        if P in seen: continue
        comp=[];st=[P];seen.add(P)
        while st:
            Q=st.pop();comp.append(Q)
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                R=(Q[0]+d[0],Q[1]+d[1])
                if R in U and R not in seen: seen.add(R);st.append(R)
        ncomp+=1
        Es={res(Q)/h(Q) for Q in comp}
        assert len(Es)==1, 'E not constant'
        E=Es.pop()
        mins=[Q for Q in comp if not any((R[0]<=Q[0] and R[1]<=Q[1] and R!=Q) for R in comp)]
        assert len(mins)==1, 'minimal element not unique'
        m=mins[0]
        tri={Q for Q in T if Q[0]>=m[0] and Q[1]>=m[1] and h(Q)*abs(E)<rho}
        assert tri==set(comp), 'component is not a triangle'
        assert ((theta-E)*h(m)).denominator==1, 'theta != E mod 1/h(m)'
    return ncomp,len(U),len(pts)
random.seed(1)
tot=0
for trial in range(3000):
    M=random.choice([10**3,10**5,10**8,10**12])
    q=random.choice([random.randint(2,10**6), 2**random.randint(1,30)*3**random.randint(0,18), 2**random.randint(1,40)*3**random.randint(0,25)+random.randint(-3,3)])
    q=max(q,2); p=random.randint(1,q//2) if random.random()<0.7 else random.randint(1,min(5,q//2))
    rho=random.choice([Fr(1,4),Fr(1,5),Fr(1,8),Fr(1,10)])
    nc,nu,nt=check(Fr(p,q),M,rho); tot+=nc
print('ok: 3000 random (theta,M,rho), total components checked =',tot)
