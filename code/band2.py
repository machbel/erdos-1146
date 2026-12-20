# Proposition 3' check: detected fraction (rho=1/4) in the top band B_M = H∩(M/2,M] for theta=c/M,
# c on a geometric grid up to large values, exact integer arithmetic. Shows where top-band detection breaks down.
import sys, math
def band(M): return [2**((M//3**b).bit_length()-1)*3**b for b in range(2000) if 3**b<=M]
for e in (320,640,1280):
    M=2**e+12345; B=band(M); n=len(B)
    out=[]
    for c0 in (4,16,64,256,1024,4096):
        worst=1.0; worstc=None
        for k in range(300):
            c=c0*(1+k/300)                # c in [c0,2c0)
            num=int(c*10**6); den=M*10**6  # theta = c/M exactly as rational num/den
            det=sum(1 for h in B if min((h*num)%den, den-(h*num)%den)*4>=den)
            if det/n<worst: worst,worstc=det/n,c
        out.append('c~%d:%.3f'%(c0,worst))
    print('M~2^%d n=%d  '%(e,n)+'  '.join(out),flush=True)
