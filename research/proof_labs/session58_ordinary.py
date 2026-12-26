"""Ordinary finite measures modulo p, two generator checks, no BSD ratio."""
from math import comb
from sage.all import EllipticCurve, QQ, Integers, prime_range, proof
proof.all(True)
E = EllipticCurve([1,-1,0,-79,289])
M = E.modular_symbol(sign=1,implementation="num")
if E.conductor()!=234446 or E.real_components()!=2:
    raise ValueError("model")

def row(p, digits=1):
    F = Integers(p**digits)
    alpha = F(E.ap(p))
    if not alpha.is_unit():
        raise ValueError("supersingular")
    if digits==2:
        alpha -= F(p)/alpha
    if alpha**2-E.ap(p)*alpha+p != 0:
        raise ValueError("ordinary root")
    mod = p**(digits+1)
    prev = mod//p
    small = M.all_values_for_one_denominator(prev,1)
    large = M.all_values_for_one_denominator(mod,1)
    if len(small)!=prev//p*(p-1) or len(large)!=prev*(p-1):
        raise ValueError("cusps")
    for table in (small,large):
        if any(table[1-u]!=v or v.denominator()%p==0 for u,v in table.items()):
            raise ValueError("symbol check")
    def moments(g):
        out = [F(0)]*5
        seen = set()
        for j in range(prev):
            mass = F(0)
            for z in range(1,p):
                a = pow(z,prev,mod)*pow(g,j,mod)%mod
                seen.add(a)
                mass += F(large[QQ(a)/mod])-F(small[QQ(a%prev)/prev])/alpha
            for k in range(5):
                out[k] += F(comb(j,k))*mass
        if len(seen)!=prev*(p-1):
            raise ValueError("generator")
        return [v/(2*alpha**(digits+1)) for v in out]
    x,y = moments(p+1),moments((p+1)**2)
    if any(x[:4]) or any(y[:4]) or 16*y[4]!=x[4]:
        raise ValueError("lower terms or covariance")
    return int(x[4]),int(y[4])

for q in prime_range(5,54):
    p = int(q)
    x,y = row(p)
    print("ROW",p,E.ap(p),x,y,flush=True)
    if x == 0:
        if p>7:
            print("UNRESOLVED",p,flush=True)
            continue
        a,b = row(p,2)
        if a%p!=x or b%p!=y:
            raise ValueError("level mismatch")
        print("LIFT",p,a,b,flush=True)
