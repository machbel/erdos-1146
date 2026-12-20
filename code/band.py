# Check of Proposition 3: for theta in [1/M, C/M], the fraction of h in H∩(M/2,M] with ||h theta||>=1/4 (worst case rho)
# is >= 1/13 for large M. Exact integer arithmetic on a fine grid of c = M*theta.
import sys
from fractions import Fraction as Fr
def band(M): return sorted(2**((M//3**b).bit_length()-1)*3**b for b in range(400) if 3**b<=M)
for e in (40,80,160,320):
    M=2**e+12345; B=band(M); assert all(M//2<h<=M for h in B)
    worst=1
    for k in range(0,4001):
        c=Fr(1)+Fr(k,4000)*15            # c in [1,16]
        th=c/M; det=0
        for h in B:
            x=(h*th)%1; d=min(x,1-x)
            if d>=Fr(1,4): det+=1
        worst=min(worst,det/len(B))
    print('M~2^%d |band|=%d  min over c in [1,16] of detected fraction (rho=1/4) = %.3f'%(e,len(B),worst))
