"""Theorem C, the mechanism in numbers (idealised product model; REPORT.md section 3).

m independent blocks; a generator changes at most r+1 blocks arbitrarily.
 set side     : A = {F > t}, F = sum of m fair signs.  Exit heads lie in {t-2(r+1) < F <= t};
                we print that probability exactly (t = median), and the cruder bound (r+1)*sqrt(2/(pi m)).
 Gaussian side: nu = uniform on one atom per block.  Then sup over generators equals
                (1/sqrt m) * sum of the r largest values of (|Z_k| - Re Z_k)   (Monte Carlo),
                plus the proved lower bound  0.0058*min(1,(r/2) sqrt(ln(m/2pi)/m))  for EVERY nu.
Usage: python toy_gap.py [samples]
"""
import sys, math, numpy as np
from math import comb
smp=int(sys.argv[1]) if len(sys.argv)>1 else 2000
rng=np.random.default_rng(1)
print("%8s %6s %12s %12s %14s %12s"%("m","r","set exact","set bound","Gauss nat. nu","proved lb"))
for m in [64,256,1024,4096,16384,65536,262144]:
    r=math.ceil(math.sqrt(m/math.log(m+2)))
    # F = 2*Bin(m,1/2)-m ; window of r+1 consecutive values of Bin below/at median
    lo=m//2-(r+1)+1
    if m<=4096:
        pe=sum(comb(m,j) for j in range(max(lo,0),m//2+1))/2**m
    else:
        from scipy.stats import binom
        pe=float(binom.cdf(m//2,m,0.5)-binom.cdf(lo-1,m,0.5))
    pb=(r+1)*math.sqrt(2/(math.pi*m))
    tot=0.0; n=max(50,min(smp,int(4e7/m)))
    for _ in range(n):
        X=rng.standard_normal(m); Y=rng.standard_normal(m)
        v=np.hypot(X,Y)-X
        tot+=np.partition(v,m-r)[m-r:].sum()/math.sqrt(m)
    lb=0.0058*min(1,(r/2)*math.sqrt(math.log(m/(2*math.pi))/m))
    print("%8d %6d %12.4f %12.4f %14.3f %12.5f"%(m,r,pe,pb,tot/n,lb))
