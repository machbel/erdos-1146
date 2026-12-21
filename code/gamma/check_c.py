"""Numerical checks of the lemmas behind Theorem C (REPORT.md section 3).  Exact rational arithmetic for theta.
 1. Visibility lemma: for every N and every theta with ||theta|| >= 8/N there is a full block k<k* with
    |D_k(theta)| <= 0.641, or the top block k* is visible at level i*; and the generators used are <= N.
 2. Disc inequality: |z|<=0.65, |D|<=0.641  =>  Re((1-z) conj(1-D)) >= 0.0351 |1-D|^2.
 3. Concavity of F(p)=sqrt(p)/sqrt(ln(1/(A p))) for A p < e^-sqrt3, Mills' bound, binomial maximum.
 4. Integer check with true carries: for n outside the fragile set E, |F(n+h)-F(n)| <= 2*|supp(h)|, |supp(h)|<=r+1.
"""
import math, random, cmath
from fractions import Fraction as Fr
random.seed(7)
def s(k): return 2**(k+2)-4
def ell(k): return 2**(k+2)
def nrm(y):
    y=y-math.floor(y); return min(y,1-y)
def absD(n,y):
    """|(1/n) sum_{c=1}^n e(-c y)| for integer n>=1 and exact rational y"""
    a=nrm(y)
    if a==0: return 1.0
    num=abs(math.sin(math.pi*float(nrm(n*y))))
    den=math.pi*float(n*a) if a<Fr(1,10**6) else n*math.sin(math.pi*float(a))
    return min(1.0,num/den)
# ---- 1
bad=0; tests=0; worst=0.0
for trial in range(4000):
    K=random.randint(2,7)
    N=random.randint(2**s(K),2**s(K+1)-1) if random.random()<0.7 else 2**s(K)*random.randint(1,40)
    ks=max(k for k in range(0,K+2) if N//2**s(k)>=15)
    n=N//2**s(ks)
    istar=min(ell(ks),max(i for i in range(3,ell(ks)+1) if 2**i+2<=n))
    assert (2**istar+2)*2**s(ks)<=N
    mode=random.randint(0,4)
    if mode==0: th=Fr(random.randint(1,10**30),10**30)
    elif mode==1: th=Fr(8,N)+Fr(random.randint(0,10**6),10**6*N)          # lowest allowed frequencies
    elif mode==2: j=random.randint(0,ks); th=Fr(random.randint(1,7),2**s(j+1))  # block atoms
    elif mode==3: th=Fr(1,2**random.randint(1,s(ks)+istar))
    else: th=Fr(random.randint(1,2**40),2**40*2**s(random.randint(0,ks)))
    if nrm(th)<Fr(8,N): continue
    tests+=1
    vis=[absD(2**ell(k),2**s(k)*th) for k in range(ks)]
    top=absD(2**istar,2**s(ks)*th)
    best=min(vis+[top])
    worst=max(worst,best)
    if best>0.641: bad+=1
print("1. visibility lemma: %d tests, violations %d, largest min-|D| = %.4f (bound 0.641)"%(tests,bad,worst))
# ---- 2
mn=9
for _ in range(400000):
    z=cmath.rect(0.65*math.sqrt(random.random()) if random.random()<.5 else 0.65,random.uniform(0,2*math.pi))
    D=cmath.rect(0.641*math.sqrt(random.random()) if random.random()<.5 else 0.641,random.uniform(0,2*math.pi))
    u=1-D; w=1-z
    mn=min(mn,(w*u.conjugate()).real/abs(u)**2)
print("2. disc inequality: min Re(w conj u)/|u|^2 = %.4f (claimed >= 0.0351)"%mn)
# ---- 3
ok=True
for A in [1e-3,0.1,1,2*math.pi]:
    for e in range(1,60):
        p=math.exp(-e/2)*math.exp(-math.sqrt(3))/A*0.999
        F=lambda p: math.sqrt(p)/math.sqrt(math.log(1/(A*p)))
        h=p*1e-3
        if F(p+h)+F(p-h)-2*F(p)>1e-18: ok=False
mills=all(0.5*math.erfc(t/math.sqrt(2))<=math.exp(-t*t/2)/math.sqrt(2*math.pi)/t for t in [x/10 for x in range(1,120)])
binm=all(math.comb(m,m//2)/2**m<=math.sqrt(2/(math.pi*m)) for m in range(1,400))
print("3. concavity ok: %s; Mills ok: %s; binomial max <= sqrt(2/(pi m)): %s"%(ok,mills,binm))
# ---- 4  small blocks, true integer addition
L=5; q=2**L; Kb=14; W=range(5,12); r=3
def blocks(n): return [(n>>(L*k))&(q-1) for k in range(Kb+2)]
def Fv(n): 
    b=blocks(n); return sum(1 if b[k]<q//2 else -1 for k in W)
def fragile(n):
    b=blocks(n); return any(b[k] in (q//2-1,q-1) for k in W)
def supp(h): return [k for k,d in enumerate(blocks(h)) if d]
viol=0; cnt=0; mx=0; mxs=0
for _ in range(200000):
    ks=random.randint(6,13); S=random.sample(range(ks),random.randint(0,r))
    h=random.randint(1,q)*2**(L*ks)+sum(random.choice([q,random.randint(1,q)])*2**(L*k) for k in S)
    n=random.randint(1,2**(L*Kb))
    sp=supp(h); mxs=max(mxs,len(sp))
    if fragile(n): continue
    cnt+=1
    d=abs(Fv(n+h)-Fv(n)); mx=max(mx,d)
    if d>2*len([k for k in sp if k in W]) or len(sp)>r+1: viol+=1
print("4. carries: %d non-fragile samples, violations %d, max |dF| = %d, max |supp h| = %d (r+1 = %d)"%(cnt,viol,mx,mxs,r+1))
