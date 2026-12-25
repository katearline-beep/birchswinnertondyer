"""AI-assisted rational check of both meshes in session54_mellin.py.

Every coarse node is also a fine node. At each one, compare the padded
decimal intervals with independently computed integer bounds at scale F.
For |z| < 1, 1+z <= exp(z) <= 1/(1-z). Apply to the endpoints divided
by H, then square 110 times with outward rounding. Machin's identity uses
even partial sums of arctan and the first omitted positive term.
"""
from math import isqrt
from decimal import Decimal as D,getcontext
getcontext().prec=48
F=10**70
H=2**110
S=10**24
def ceil(n,d):return -(-n//d)
def expbounds(x,y):
    a=F+x//H
    b=ceil(F*F*H,F*H-y)
    for _ in range(110):
        a=a*a//F
        b=ceil(b*b,F)
    return a,b
# alternating Machin bounds
from fractions import Fraction
def atan(k):
    a=sum(Fraction((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(60))
    return a,a+Fraction(1,121*k**121)
a,b=atan(5)
d,e=atan(239)
pi0=int((16*a-4*e)*F)
pi1=int((16*b-4*d)*F)+1
r=isqrt(234446*F*F)
for i in range(2049):
    u=i*F//256
    l,h=expbounds(u,u)
    q0,q1=expbounds(-ceil(2*pi1*h,r),-2*pi0*l//(r+1)+1)
    w0=l*i**4//256**4
    w1=ceil(h*i**4,256**4)
    z=D(i)/256
    t=z.exp()
    q=(-D(2)*D("3.141592653589793238462643383279502884197")*t/D(234446).sqrt()).exp()
    w=t*z**4
    for low,high,v in [(q0,q1,q),(w0,w1,w)]:
        if not (int(v*S)-2)*F <= low*S <= high*S <= (int(v*S)+2)*F:
            raise ValueError(f'endpoint {i} failed inclusion')
print("PASS all 2049 endpoint pairs by rational Machin, integer sqrt and 1+x <= exp(x) <= 1/(1-x), 110 outward squarings")
