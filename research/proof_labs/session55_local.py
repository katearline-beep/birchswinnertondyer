"""Check the arithmetic premises of the ordinary valuation argument."""
from math import gcd, isqrt, lcm

def count(q):
    return 1 + sum((y*y+x*y-x**3+x*x+79*x-289) % q == 0
                   for x in range(q) for y in range(q))

def check():
    b2, b4, b6 = 1-4, -2*79, 4*289
    b8 = (b2*b6-b4*b4)//4
    c4 = b2*b2-24*b4
    disc = -b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    q = 117223
    if (disc, gcd(c4, disc)) != (4*q, 1) or any(q%i == 0 for i in range(2,isqrt(q)+1)):
        raise ArithmeticError("bad-prime test")
    a3, a11 = 4-count(3), 12-count(11)
    if (a3,a11) != (-3,-6) or pow((a3*a3-12)%11,5,11) != 10:
        raise ArithmeticError("Frobenius test")
    n = lcm(2,count(11))
    epsilon = (1-pow(a11,-1,11))**2 % 11
    if n%11 == 0 or epsilon == 0:
        raise ArithmeticError("nonunit scaling")
    print("c4, Delta, a3, a11, n, epsilon mod 11:", c4,disc,a3,a11,n,epsilon)

if __name__ == "__main__":
    check()
