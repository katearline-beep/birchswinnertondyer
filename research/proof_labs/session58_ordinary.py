"""Ordinary finite measures modulo p, two generator checks, no BSD ratio."""
from math import comb
import sys
from sage.all import EllipticCurve, QQ, Integers, prime_range, proof
proof.all(True)
E = EllipticCurve([1,-1,0,-79,289])
mode = sys.argv[1] if len(sys.argv)>1 else "num"
if mode not in ("num","eclib"):
    raise ValueError("implementation")
M = E.modular_symbol(sign=1,implementation=mode)

def table(m,p):
    if mode=="num":
        return M.all_values_for_one_denominator(m,1)
    return {QQ(i)/m: M(QQ(i)/m) for i in range(1,m) if i%p}
if E.conductor()!=234446 or E.real_components()!=2:
    raise ValueError("model")

def row(p, digits=1):
    F = Integers(p**digits)
    alpha = F(E.ap(p))
    ordinary = alpha.is_unit()
    if not ordinary and E.ap(p)!=0:
        raise ValueError("unsupported supersingular")
    if ordinary and digits==2:
        alpha -= F(p)/alpha
    if ordinary and alpha**2-E.ap(p)*alpha+p != 0:
        raise ValueError("ordinary root")
    mod = p**(digits+1)
    prev = mod//p
    small = table(prev,p)
    large = table(mod,p)
    if len(small)!=prev//p*(p-1) or len(large)!=prev*(p-1):
        raise ValueError("cusps")
    for data in (small,large):
        if any(data[1-u]!=v or v.denominator()%p==0 for u,v in data.items()):
            raise ValueError("symbol check")
    def moments(g):
        out = [F(0)]*5
        raw = [F(0)]*5
        seen = set()
        for j in range(prev):
            mass = direct = F(0)
            for z in range(1,p):
                a = pow(z,prev,mod)*pow(g,j,mod)%mod
                seen.add(a)
                direct += F(large[QQ(a)/mod])
                if ordinary:
                    mass += F(large[QQ(a)/mod])-F(small[QQ(a%prev)/prev])/alpha
            for k in range(5):
                out[k] += F(comb(j,k))*mass
                raw[k] += F(comb(j,k))*direct
        if len(seen)!=prev*(p-1):
            raise ValueError("generator")
        return [v/2 for v in raw], ([v/(2*alpha**(digits+1)) for v in out] if ordinary else None)
    left,right = moments(p+1),moments((p+1)**2)
    values = []
    for x,y in zip(left,right):
        if x is None:
            continue
        if any(x[:4]) or any(y[:4]) or 16*y[4]!=x[4]:
            raise ValueError("lower terms or covariance")
        values.append(int(x[4]))
    return values

from runpy import run_path
from pathlib import Path
expected = run_path(str(Path(__file__).with_name("session58_check.py")))["ROWS"]
observed = {}
for q in prime_range(5,101):
    p = int(q)
    values = row(p)
    print("RAW THEN ORDINARY",p,E.ap(p),values,flush=True)
    if not values[0]:
        if p!=7 or values != [0,0]:
            raise ValueError("unresolved first level")
        lifted = row(p,2)
        if [v%p for v in lifted]!=values:
            raise ValueError("level mismatch")
        print("LIFT",p,lifted,flush=True)

        values = lifted
    observed[p]=(int(E.ap(p)),values[0],values[1] if len(values)>1 else None)
if observed!=expected:
    raise ValueError("coefficient table mismatch")
print("PASS",mode,len(observed))
