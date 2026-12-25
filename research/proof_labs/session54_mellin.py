"""Enclose the fourth COMPLETED central derivative. AI-assisted, unreviewed."""
from decimal import Decimal as D, getcontext

getcontext().prec = 48
S = 10**24
M = 2048

def coefficients():
    # Count roots of the quadratic in y, then expand the Euler product.
    a = [0, 1] + [0]*(M-1)
    for p in range(2, M+1):
        if a[p] is None:
            continue
        for j in range(p*p, M+1, p):
            a[j] = None
    primes = [p for p in range(2,M+1) if a[p] is not None]
    a = [1]*(M+1)
    for p in primes:
        if p == 2:
            b = p-sum((y*y+x*y-x**3+x*x+79*x-289)%p == 0
                      for x in range(p) for y in range(p))
        else:
            roots = [0]*p
            for y in range(p):
                roots[y*y%p] += 1
            b = p-sum(roots[(4*x**3-3*x*x-316*x+1156)%p] for x in range(p))
        k, prev, cur = p, 1, b
        while k <= M:
            for j in range(1,M//k+1):
                if j%p:
                    a[j*k] *= cur
            k, prev, cur = k*p, cur, b*cur-(p if p != 2 else 0)*prev
    if a[3] != -3 or a[11] != -6:
        raise ValueError("small prime control")
    return a

def moment(a, steps):
    # Fixed-point outward rounding. q decreases and w increases with u.
    def endpoint(i):
        u = D(i)/steps
        t = u.exp()
        q = (-D(2)*D("3.141592653589793238462643383279502884197")*t/D(234446).sqrt()).exp()
        w = t*u**4
        return int(q*S), int(w*S)
    lo = hi = 0
    q, w = endpoint(0)
    for i in range(1,8*steps+1):
        r, v = endpoint(i)
        low = high = S
        pos_l = pos_h = neg_l = neg_h = 0
        for n in range(1,M+1):
            low = low*max(0,r-2)//S
            high = (high*(q+2)+S-1)//S
            if a[n] >= 0:
                pos_l += a[n]*low
                pos_h += a[n]*high
            else:
                neg_l += a[n]*high
                neg_h += a[n]*low
        lo += max(0,w-2)*pos_l + (v+2)*neg_l
        hi += (v+2)*pos_h + max(0,w-2)*neg_h
        q,w = r,v
    den = steps*S*S
    return 2*lo//den-1, -((-2*hi)//den)+1

if __name__ == "__main__":
    a = coefficients()
    if moment([0]*(M+1), 4) != (-1, 1):
        raise ValueError("zero-series control")
    for steps in (128,256):
        l,h = moment(a,steps)
        print(steps,l,h,flush=True)
        if not 0 < l <= h:
            raise ValueError("inconclusive")
