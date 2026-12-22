# Necessary-condition check: F(theta)=sum mu^ 4sin^2(pi h theta) >= L at many exact rational theta in [2^-K,1/2].
import json,sys,math,random
random.seed(7)
f=sys.argv[1]; c=json.load(open(f)); K=c['K']; M=1<<K; L=c['L']
mu=[(2**int(a)*3**int(b),float(w)) for a,b,w in c['mu_cert']]; tot=sum(w for _,w in mu)
def F(p,q): return sum(w*4*math.sin(math.pi*((h*p)%q)/q)**2 for h,w in mu)/tot
pts=set()
R=1<<160
for _ in range(6000):  # log-uniform random
    x=math.exp(random.uniform(math.log(1/M),math.log(0.5))); pts.add((int(x*R)|1,R))
for i in range(1,21):
    for k in range(1,1<<min(i,12)):
        if 2*k<=(1<<i): pts.add((k,1<<i))
for j in range(1,13):
    for k in range(1,min(3**j,4000)):
        if 2*k<=3**j: pts.add((k,3**j))
# just right of k/2^i, k/3^j for small denominators, at offsets m/M
for q in [2,3,4,6,8,9,12,16,27]:
    for k in range(0,q//2+1):
        for m in [1,2,3,5,8]:
            for s in [1,-1]:
                p=k*M*q+s*m*q  # theta = k/q + s*m/M  -> (k*M+s*m)/(q*M)... keep rational
                pts.add((k*M+s*m,q*M))
mn=9;arg=None
for p,q in pts:
    if not (q<=M*p*1 and 2*p<=q): continue
    v=F(p,q)
    if v<mn: mn,arg=v,(p,q)
print(f,'K',K,'L',round(L,5),'npts',len(pts),'min sampled',round(mn,5),'ratio',round(mn/L,4),'at',arg[0]/arg[1])
