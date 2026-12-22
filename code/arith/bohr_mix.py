"""(d) numerical evaluation of the explicit dual measure of Theorem J2.
nu = p*avg_i nu_A(i) + (1-p)/2*avg_i nu_B2(i) + (1-p)/2*avg_j nu_B3(j),  each nu_* having density
prod_t phi_{delta_t}(g_t theta)/Z  (phi = triangle bump, positive definite).
For each h in T_M we compute 2-2*nuhat(h) by the (rapidly convergent) Fourier sum over relations,
then divide by (1-eps) to account for the removal of ||theta||<omega/M.
usage: bohr_mix.py K [eta] [D] [p] [nsample]"""
import sys, math, random
K=int(sys.argv[1]); eta=float(sys.argv[2]) if len(sys.argv)>2 else 0.05
D=float(sys.argv[3]) if len(sys.argv)>3 else 64.0
p=float(sys.argv[4]) if len(sys.argv)>4 else 1/3
ns=int(sys.argv[5]) if len(sys.argv)>5 else 0
omega=1.0
M=1<<K; l3=math.log2(3); K3=int(K/l3)
Dint=int(D)
def sinc2(x):
    # (sin(pi x)/(pi x))^2
    if abs(x)<1e-9: return 1.0
    return (math.sin(math.pi*x)/(math.pi*x))**2
def phat(k,delta):   # Fourier coeff of triangle bump of half-width delta (normalised so phat(0)=1)
    return sinc2(k*delta)
def ratio(num,den):  # float of big rational
    return num/den if den<(1<<1000) and abs(num)<(1<<1000) else float(num*(1<<60)//den)/float(1<<60)
Z=3
def nuhat_two(h,g1,d1,g2,d2):
    """W=phi_d1(g1 th)phi_d2(g2 th), gcd(g1,g2)=1. returns What(h)/What(0) (truncated sums)."""
    # solutions k1 g1 + k2 g2 = h : k1 = k1_0 + g2 z
    inv=pow(g1,-1,g2) if g2>1 else 0
    def S(hh):
        k10=(hh*inv)%g2 if g2>1 else 0
        tot=0.0
        for z in range(-Z,Z+1):
            k1=k10+g2*z
            k2=(hh-k1*g1)//g2
            tot+=phat_big(k1,d1)*phat_big(k2,d2)
        return tot
    return S(h)/S(0)
def phat_big(k,d):
    # d is a pair (num,den) rational delta ; x=k*num/den
    num,den=d
    x=abs(k)*num
    if x==0: return 1.0
    if x>den*10**6: return 0.0
    return sinc2(x/den if den<(1<<900) else (x*(1<<80)//den)/float(1<<80))
pts=[(a,b) for b in range(K3+1) for a in range(K+1) if (1<<a)*3**b<=M]
if ns: 
    random.seed(1)
    special=[(a,0) for a in range(K+1)]+[(0,b) for b in range(K3+1)]+[(a,b) for (a,b) in pts if (1<<a)*3**b*2>M]
    pts=list(set(special+random.sample(pts,min(ns,len(pts)))))
# rational eta
EN=int(round(eta*10**6)); ED=10**6
famA=[]
for i in range(1,K+1):
    j=0
    while (1<<i)*3**j < Dint*M: j+=1
    if j==0: continue
    famA.append((i,j))
best=0; arg=None; sumA=sumB=0
epsA=1/(eta*D)          # mass of excluded zone: 2/(3 eta D) for A, 1/(eta D) for B (omega>=eta)
vals=[]
for (a,b) in pts:
    h=(1<<a)*3**b
    # family A
    sA=0.0
    for (i,j) in famA:
        g1=1<<i; g2=3**j
        sA+=2-2*nuhat_two(h,g1,(EN*g1,ED*M),g2,(EN*g2,ED*M))
    sA/=len(famA)
    # family B2: g=1 with delta0=eta*D/2^i ; g=2^i with delta=eta 2^i/M
    sB2=0.0
    for i in range(1,K+1):
        g=1<<i
        # What(h)=sum_k2 phat0(h-g k2) phat2(k2)
        def S(hh):
            k2c=hh//g; tot=0.0
            for k2 in range(k2c-Z,k2c+Z+2):
                tot+=phat_big(hh-g*k2,(EN*Dint,ED*g))*phat_big(k2,(EN*g,ED*M))
            return tot
        sB2+=2-2*S(h)/S(0)
    sB2/=K
    sB3=0.0
    for j in range(1,K3+1):
        g=3**j
        def S(hh):
            k2c=hh//g; tot=0.0
            for k2 in range(k2c-Z,k2c+Z+2):
                tot+=phat_big(hh-g*k2,(EN*Dint,ED*g))*phat_big(k2,(EN*g,ED*M))
            return tot
        sB3+=2-2*S(h)/S(0)
    sB3/=K3
    vals.append((sA,sB2,sB3,a,b))
def val(p):
    return max((p*sA+(1-p)/2*(sB2+sB3),a,b) for sA,sB2,sB3,a,b in vals)
bestp=min(((val(q/100)[0],q/100) for q in range(10,60)),key=lambda t:t[0])
v=val(p)
print(f"K={K} eta={eta} D={D} |pts|={len(pts)} p={p:.3f}: max_h E f = {v[0]:.4f} at {v[1:]} ; /(1-eps), eps<={epsA:.4f}: {v[0]/(1-epsA):.4f} ; best p={bestp[1]} -> {bestp[0]:.4f} -> {bestp[0]/(1-epsA):.4f}")
