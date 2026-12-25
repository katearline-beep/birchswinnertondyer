"""Reproducible interval checks for E=234446.a1. See the Session 57 audit."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

S = 10**140


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def up(a,b):
    return -(-a//b)


class I:
    """Closed intervals with endpoints scaled by S."""
    def __init__(self, a, b=None):
        self.a, self.b = (a*S,a*S) if b is None else (a,b)
        check(type(self.a) is int and type(self.b) is int and self.a<=self.b, "interval")

    def __add__(self, y):
        y = box(y)
        return I(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.b,-self.a)

    def __sub__(self,y):
        return self + (-y)

    def __rsub__(self,y):
        return -self + y

    def __mul__(self,y):
        if type(y) is int:
            return I(min(self.a*y,self.b*y),max(self.a*y,self.b*y))
        vals = [x*z for x in (self.a,self.b) for z in (y.a,y.b)]
        return I(min(vals)//S,up(max(vals),S))

    __rmul__ = __mul__

    def __truediv__(self,y):
        y = box(y)
        check(y.a>0,"positive divisor")
        return self * I(S*S//y.b,up(S*S,y.a))

    def sqrt(self):
        return I(isqrt(self.a*S),1+isqrt(self.b*S))

    def unary(self, fn):
        # The input has at most 146 significant digits. Correct rounding at
        # 180 digits contributes less than a unit at the output scale.
        with localcontext() as ctx:
            ctx.prec = 180
            def endpoint(n):
                v = fn(D(n)/S)
                check(abs(v)<10**10,"range")
                return int(v*S)
            return I(endpoint(self.a)-2,endpoint(self.b)+2)

    def show(self, digits=15):
        scale = S//10**digits
        return (self.a//scale,up(self.b,scale),digits)


def box(x):
    return x if isinstance(x,I) else I(x)


def power(x,k):
    out = I(1)
    for _ in range(k):
        out = out*x
    return out


def forms(a,b):
    # x=a/b. The doubled x-coordinate is G/F.
    c,d = a*a,b*b
    return (c*c+158*c*d-2312*a*b*d+7108*d*d,
            4*c*a*b-3*c*d-316*a*b*d+1156*d*d)


def absmin(x):
    return max(0,x.a,-x.b)


def absmax(x):
    return max(-x.a,x.b)


def height_bounds():
    q = 117223
    check(all(q%d for d in range(2,isqrt(q)+1)), "prime")
    for x in range(8):  # polynomial identity of degree at most 6
        g,f = forms(x,1)
        check((5626704*x**3+1406676*x*x+740849360*x-14412802296)*f
              +(-22506816*x*x+11253408*x+2374937980)*g == (4*q)**2,"Bezout")
    r = 7592
    check([x for x in range(q) if all(v%q==0 for v in forms(x,1))]==[r],
          "common residue")
    check((12*r*r-6*r-316)%q==0 and forms(r,1)[1]%(q*q)!=0,"no square lift")
    # Archimedean lower bound on the two unit charts by bisection.
    pending = [(-S,S)]
    while pending:
        l,h = pending.pop()
        t = I(l,h)
        if all(max(map(absmin,forms(a,b))) >= S//100
               for a,b in [(t,I(1)),(I(1),t)]):
            continue
        m = (l+h)//2
        check(l<m<h,"chart minimum")
        pending.extend([(l,m),(m,h)])


def height(x, steps=30):
    # x-only canonical height, without the extra factor 1/2.
    x = Q(x)
    a,b = I(x.numerator),I(x.denominator)
    result = I(0)
    for i in range(steps+1):
        top = I(max(absmin(a),absmin(b)),max(absmax(a),absmax(b)))
        check(top.a>0,"height separation")
        result += top.unary(D.ln)/(4**i)
        if i==steps:
            break
        a,b = forms(a/top,b/top)
        if i==0 and x.numerator%2==0:
            a,b = a/4,b/4
    err = up(4*S,4**steps)
    return result + I(-err,err)


def det(A):
    n = len(A)
    total = 0
    for perm in permutations(range(n)):
        term = (-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        for i,j in enumerate(perm):
            term *= A[i][j]
        total += term
    return total


B = [(4,3),(5,-2),(6,-1),(8,7)]
OLD = [(-10,7),(-9,19),(-7,25),(0,17)]
ROWS = [(1,0,-1,-1),(1,0,0,1),(-1,0,-1,0),(0,1,0,1)]


def add(P,R):
    if P is None:
        return R
    if R is None:
        return P
    x,y = P
    u,v = R
    check(x!=u,"distinct abscissas needed")
    slope = Q(v-y,u-x)
    t = slope*slope+slope+1-x-u
    return t,slope*(x-t)-y-t


def combine(row):
    out = None
    for (x,y),k in zip(B,row):
        if k:
            out = add(out,(x,y if k==1 else -x-y))
    return out


def lattice():
    check(all((2*y+x)**2==forms(x,1)[1] for x,y in B),"points")
    check(list(map(combine,ROWS))==OLD and abs(det(ROWS))==3,"index three")
    h = [height(x) for x,y in B]
    G = [[h[i] if i==j else (height(add(P,R)[0])-h[i]-h[j])/2
          for j,R in enumerate(B)] for i,P in enumerate(B)]
    regulator = det(G)
    check(regulator.a>0,"independence")
    trace_bound = sum(h)/4
    check(trace_bound.b<5*S//4,"covering")
    check(I(64).unary(D.ln).a > (I(1600).unary(D.ln)/3+I(5)/4).b,"search cutoff")
    small = []
    for d in range(1,9):
        for a in range(-64,65):
            if gcd(a,d)!=1:
                continue
            b = d*d
            v = 4*a**3-3*a*a*b-316*a*b*b+1156*b**3
            if v>=0 and isqrt(v)**2==v and height(Q(a,b),5).a<=5*S//4:
                small.append((a,d))
    check(small==[(4,1),(5,1),(6,1)],"unresolved small point")
    print("Small x numerator and denominator root",small)
    print("Index of old lattice in new",abs(det(ROWS)))
    print("Trace/4",trace_bound.show())
    return regulator

def pi_bounds():
    def atan(k):
        a = sum(Q((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(108))
        b = a+Q(1,217*k**217)
        return I(int(a*S),int(b*S)+1)
    return 16*atan(5)-4*atan(239)


def period(pi):
    def root(l,h):
        l,h = int(l*S),int(h*S)
        def f(n):
            return forms(n,S)[1]
        check(f(l)*f(h)<0,"root bracket")
        sign = f(l)>0
        while h-l>1:
            m = (l+h)//2
            if (f(m)>0)==sign:
                l = m
            else:
                h = m
        return I(l,h)
    a,b,c = root(-11,-10),root(5, Q(11,2)),root(Q(11,2),6)
    x,y = (c-a).sqrt(),(c-b).sqrt()
    for _ in range(10):
        x,y = (x+y)/2,(x*y).sqrt()
    return 2*pi/I(y.a,x.b)


def coefficient(pi, steps):
    # Same Hecke recurrence as Session 54, extended to 6000 terms.
    make = run_path(str(Path(__file__).with_name("session54_mellin.py")))["coefficients"]
    make.__globals__["M"] = 6000
    coeff = make()
    check(len(coeff)==6001,"cutoff")
    c = 2*pi/I(234446).sqrt()
    total = I(0)
    for i in range(1,9*steps+1):
        u = I(i)/steps
        t = u.unary(D.exp)
        q = (-c*t).unary(D.exp)
        val = I(0)
        for n in range(6000,0,-1):
            val = (val+coeff[n])*q
        total += power(u,4)*t*val
    err = S//10**21
    moment = 2*total/steps + I(-err,err)
    print("Completed derivative",steps,moment.show(19))
    check(16304*S < moment.a <= moment.b < 16779*S,"Session 56")
    return moment*c/24


def main():
    height_bounds()
    regulator = lattice()
    pi = pi_bounds()
    omega = period(pi)
    first,second = [coefficient(pi,k) for k in (16,20)]
    leading = I(max(first.a,second.a),min(first.b,second.b))
    ratio = leading/(2*omega*regulator)
    print("Bounds (lower integer, upper integer, decimal places)")
    for name,val in [("Real period",omega),("Regulator",regulator),
                     ("Taylor coefficient",leading),("BSD ratio",ratio)]:
        print(name,val.show())
    check(ratio.a<=S<=ratio.b and max(S-ratio.a,ratio.b-S)<S//10**15,"compatibility")
    check((ratio/9).b<S and (2*ratio).a>S,"normalization controls")
    print("PASS conditional compatibility only. Equality is not certified.")


if __name__ == "__main__":
    main()
