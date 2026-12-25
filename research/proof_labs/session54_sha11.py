"""AI-assisted. A candidate bound only, pending source and hypothesis review."""
from sage.all import EllipticCurve, ZZ, proof
proof.all(True)
p = ZZ(11)
E = EllipticCurve([1, -1, 0, -79, 289])
print("INPUT", E, E.conductor(), E.root_number(), E.ap(p), E.discriminant(), flush=True)
if (E.conductor(), E.root_number(), E.ap(p)) != (234446, 1, -6):
    raise ValueError("wrong curve data")
control = EllipticCurve("389a1").sha().p_primary_bound(p)
print("CONTROL 389a1", control, flush=True)
if control != 0:
    raise ValueError("control failed")
print("SURJECTIVE", E.galois_representation().is_surjective(p), flush=True)
print("BOUND EXPONENT", E.sha().p_primary_bound(p), flush=True)
