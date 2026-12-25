"""Four independent rational points via tiny F_q/2 tests. No BSD input."""
from itertools import product
from math import gcd, isqrt

POINTS = ((-10, 7), (-9, 19), (-7, 25), (0, 17))
TESTS = ((47, 22), (5, 4), (11, 8), (13, 7))
DELTA = 468892


def cubic(x):
    # (2y+x)^2 = F(x)
    return 4*x**3 - 3*x*x - 316*x + 1156


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def quotient_test(q, r, points):
    require(q > 2 and all(q % d for d in range(2, isqrt(q)+1)), "prime")
    require(gcd(DELTA, q) == 1 and cubic(r) % q == 0, "bad root")
    # Independent enumeration in the original coordinates, including infinity.
    group = [None] + [(x,y) for x,y in product(range(q), repeat=2)
                      if (y*y+x*y-x**3+x*x+79*x-289) % q == 0]

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u:
            if (y+v+x) % q == 0:
                return None
            slope = (3*x*x-2*x-79-y)*pow(2*y+x,-1,q) % q
        else:
            slope = (v-y)*pow(u-x,-1,q) % q
        t = (slope*slope+slope+1-x-u) % q
        return t, (slope*(x-t)-y-t) % q

    doubles = {add(P,P) for P in group}
    require(doubles.issubset(group) and 2*len(doubles)==len(group), "quotient")
    squares = {a*a % q for a in range(1,q)}
    row = []
    for x,y in points:
        require((x-r) % q != 0, "exceptional symbol")
        bit = int((x-r) % q not in squares)
        require(bit == int((x % q,y % q) not in doubles), "symbol mismatch")
        row.append(bit)
    return row


def verify(points, tests):
    require(len(points)==len(tests)==4, "size")
    require(all((2*y+x)**2 == cubic(x) for x,y in points), "off curve")
    require(all(cubic(x) % 3 for x in range(3)), "possible rational 2-torsion")
    rows = [quotient_test(q,r,points) for q,r in tests]
    require(rows == [[int(i==j) for j in range(4)] for i in range(4)], "identity")
    return rows


if __name__ == "__main__":
    print("Rows", verify(POINTS,TESTS))
    for pts, tests in [(POINTS[:3]+POINTS[:1],TESTS),
                       (((-10,8),)+POINTS[1:],TESTS),
                       (POINTS,((29,16),)+TESTS[1:]),
                       (POINTS,((47,23),)+TESTS[1:])]:
        try:
            verify(pts, tests)
        except ValueError as error:
            print("Rejected",error)
        else:
            raise RuntimeError("negative control accepted")
    print("PASS rank lower bound only. Complex vanishing requires external input.")
