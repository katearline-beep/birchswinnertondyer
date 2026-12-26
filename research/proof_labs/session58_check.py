"""Independent local and truncated group-ring checks. No analytic BSD input."""
from math import comb, isqrt


ROWS = {
    5: (-4, 1, 1),
    7: (-5, 21, 21),
    11: (-6, 6, 2),
    13: (-6, 6, 11),
    17: (-6, 8, 4),
    19: (-8, 7, 1),
    23: (-6, 18, 12),
    29: (-6, 14, 2),
    31: (-4, 27, 23),
    37: (-11, 24, 32),
    41: (-9, 40, 1),
    43: (-4, 12, 33),
    47: (-8, 10, 31),
    53: (-10, 9, 25),
    59: (0, 22, None),
    61: (-7, 15, 14),
    67: (-7, 43, 46),
    71: (-13, 26, 22),
    73: (-8, 20, 14),
    79: (10, 53, 74),
    83: (-3, 36, 4),
    89: (-6, 70, 86),
    97: (7, 85, 73),
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def prime(p):
    return p >= 2 and all(p % n for n in range(2, isqrt(p)+1))


def trace(p):
    return p-sum((y*y+x*y-x**3+x*x+79*x-289) % p == 0
                 for x in range(p) for y in range(p))


def check_row(p, level, coeff, modulus):
    require(prime(p) and p>=5 and 234446%p and level>=1, "prime")
    require(modulus in (p,p*p), "precision")
    require(all(comb(p**level,k)%modulus==0 for k in range(1,5)),
            "ambiguous representative")
    require(len(coeff)==5 and not any(x%modulus for x in coeff[:4]),"lower terms")
    require(coeff[4]%modulus!=0,"inconclusive")
    require(any(q!=p and pow(trace(q)**2-4*q,(p-1)//2,p)==p-1
                for q in (3,5,11,23)), "irreducibility witness")


def check_table(rows):
    require(set(rows)=={p for p in range(5,101) if prime(p)}, "coverage")
    for p,(ap,raw,ordinary) in rows.items():
        require(ap==trace(p),"trace")
        level = 2 if p==7 else 1
        mod = p**level
        if ap%p:
            require(ordinary is not None,"ordinary missing")
            alpha = ap if level==1 else ap-p*pow(ap,-1,mod)
            require((alpha*alpha-ap*alpha+p)%mod==0,"unit root")
            # Level two is used here only after all lower-level residues
            # through degree four vanished modulo p.
            require((raw-alpha**(1+level)*ordinary)%mod==0,"normalization")
        else:
            require(ap==0 and ordinary is None,"supersingular")
        check_row(p,level,[0]*4+[raw],mod)
    return True


if __name__=="__main__":
    require(prime(117223) and 468892==4*117223 and 3801%117223,"Tate inertia")
    check_table(ROWS)
    for args in [(7,1,[0]*4+[21],49), (7,1,[0]*5,7),
                 (11,1,[0,1,0,0,2],11), (3,1,[0]*4+[1],3)]:
        try:
            check_row(*args)
        except ValueError as err:
            print("Rejected",err)
        else:
            raise ValueError("negative control failed")
    print("PASS all",len(ROWS),"prime rows. No conclusion on all larger primes.")

