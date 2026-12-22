"""(d) Theorem J3 in continued-fraction form: partial quotients of 3^j/2^i.
For 1<=i<=I, 1<=j<=J prints the largest partial quotient met and the largest value of
log2(a_max)/(i+j*log2(3))  (J3 says: <= eps + C_eps/(i+j log2 3))."""
import sys, math
I=int(sys.argv[1]); J=int(sys.argv[2])
best=(0,0,0); bestr=(0,0,0,0); l3=math.log2(3)
for i in range(1,I+1):
    for j in range(1,J+1):
        p=3**j; q=1<<i
        p%=q
        amax=0; first=(3**j<(1<<i))   # if 3^j<2^i the first quotient belongs to b=0 (same component as (0,0)): skip
        while p:
            a=q//p; q,p=p,q-a*p
            if first: first=False; continue
            if a>amax: amax=a
        if amax>best[0]: best=(amax,i,j)
        r=math.log2(amax+1)/(i+j*l3)
        if i+j*l3>=40 and r>bestr[0]: bestr=(r,amax,i,j)
print("I,J",I,J,"largest partial quotient",best," largest log2(a)/(i+j log2 3) for size>=40 bits:",bestr)
