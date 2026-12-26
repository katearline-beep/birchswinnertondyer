"""Ordinary finite measures modulo p, two generator checks, no BSD ratio."""
from math import comb
from sage.all import EllipticCurve, QQ, GF, prime_range, proof
proof.all(True)
E = EllipticCurve([1,-1,0,-79,289])
M = E.modular_symbol(sign=1,implementation="num")
if E.conductor()!=234446 or E.real_components()!=2:
    raise ValueError("model")

def row(p):
    F = GF(p)
    alpha = F(E.ap(p))
    if not alpha:
        raise ValueError("supersingular")
    mod = p*p
    small = M.all_values_for_one_denominator(p,1)
    large = M.all_values_for_one_denominator(mod,1)
    if len(small)!=p-1 or len(large)!=p*(p-1):
        raise ValueError("cusps")
    for table in (small,large):
        if any(table[1-u]!=v or v.denominator()%p==0 for u,v in table.items()):
            raise ValueError("symbol check")
    def moments(g):
        out = [F(0)]*5
        seen = set()
        for j in range(p):
            mass = F(0)
            for z in range(1,p):
                a = pow(z,p,mod)*pow(g,j,mod)%mod
                seen.add(a)
                mass += F(large[QQ(a)/mod])-F(small[QQ(a%p)/p])/alpha
            for k in range(5):
                out[k] += F(comb(j,k))*mass
        if len(seen)!=p*(p-1):
            raise ValueError("generator")
        return [v/(2*alpha**2) for v in out]
    x,y = moments(p+1),moments((p+1)**2)
    if any(x[:4]) or any(y[:4]) or 16*y[4]!=x[4]:
        raise ValueError("lower terms or covariance")
    return int(x[4]),int(y[4])

for q in prime_range(5,48):
    p = int(q)
    print("ROW",p,E.ap(p),*row(p),flush=True)
