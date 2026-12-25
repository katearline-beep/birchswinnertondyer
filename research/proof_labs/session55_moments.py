"""Independent finite sums using Sage's numerical modular symbols, no p-adic series API."""
from math import comb
from functools import lru_cache
from sage.all import EllipticCurve, QQ, GF, proof

proof.all(True)
E = EllipticCurve([1,-1,0,-79,289])
p = 11
F = GF(p)
alpha = F(-6)
if E.real_components() != 2 or E.ap(p) != -6 or E.conductor() != 234446:
    raise ValueError("unexpected model")
M = E.modular_symbol(sign=1, implementation="num")

@lru_cache(None)
def table(modulus):
    values = M.all_values_for_one_denominator(modulus,1)
    if len(values) != modulus - modulus//p:
        raise ValueError("incomplete cusp set")
    if any(values[1-x] != v for x,v in values.items()):
        raise ValueError("plus symmetry")
    print("SYMBOLS", modulus, len(values), flush=True)
    return values

def symbol(a, modulus):
    b = a % modulus
    value = QQ(table(modulus)[QQ(b)/modulus])
    if value.denominator() % p == 0:
        raise ValueError("nonintegral symbol at 11")
    return F(value)

def moments(n, generator):
    modulus = p**n
    roots = [pow(a, p**(n-1), modulus) for a in range(1,p)]
    if len(set(roots)) != 10 or any(pow(z,10,modulus)!=1 for z in roots):
        raise ValueError("root representatives")
    row = [F(0)]*5
    for j in range(p**(n-1)):
        s = F(0)
        for z in roots:
            a = z*pow(generator,j,modulus) % modulus
            s += symbol(a,modulus) - symbol(a,modulus//p)/alpha
        for k in range(5):
            row[k] += F(comb(j,k))*s
    return [v/(2*alpha**n) for v in row]

def valid(row):
    return not any(row[:4]) and bool(row[4])

if valid([0]*5) or valid([0,0,1,0,1]):
    raise ValueError("negative controls")
for layer in (2,3):
    r = moments(layer,12)
    print("MOMENTS",layer,r,flush=True)
    if not valid(r) or r[4] != 2:
        raise ValueError("no isolated fourth unit")
    if layer == 2:
        baseline = r
        alt = moments(2,12**2)
        print("GENERATOR SQUARED", alt, flush=True)
        if not valid(alt) or 16*alt[4] != r[4]:
            raise ValueError("generator covariance")
    elif r != baseline:
        raise ValueError("incompatible layers")
print("PASS independent residues",baseline)
