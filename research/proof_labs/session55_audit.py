"""Observe Sage's actual arithmetic inputs without replacing any Sage methods."""
import sys
import hashlib
from pathlib import Path
from sage.all import EllipticCurve, ZZ, proof
proof.all(True)
E = EllipticCurve([1,-1,0,-79,289])
p = ZZ(11)
if E.ap(p) != -6 or E.conductor() != 234446 or not E.galois_representation().is_surjective(p):
    raise ValueError("hypothesis mismatch")
print("DATA", E.discriminant(), E.tamagawa_numbers(), E.torsion_order(), E.period_lattice().real_period(), flush=True)
seen = set()
verified = False
def capture(frame, event, result):
    global verified
    if event == "return":
        if frame.f_code.co_name == "an_padic":
            a = frame.f_locals
            if (a["D"], a["r"], a["tam"], a["tors"]) != (1,4,2,1):
                raise ValueError("unexpected arithmetic branch")
            for x, residue in [(a["lstar"],2), (a["bsdp"],2), (a["eps"],9),
                               (a["reg"]/11**4,5), (result,1)]:
                if x.precision_absolute() < 1 or x.valuation() != 0 or x.residue() != residue:
                    raise ValueError("normalization or precision mismatch")
            verified = True

        name = frame.f_code.co_name
        data = {k:str(v)[:350] for k,v in frame.f_locals.items()
                if k not in ("self", "E") and type(v) not in (list, dict, set)}
        print("TRACE", name, frame.f_lineno, data, "OUT", str(result)[:550], flush=True)
    return capture

def select(frame, event, arg):
    code = frame.f_code
    if code.co_name in ("p_primary_bound","an_padic","padic_regulator","_multiple_of_real_components","series","_quotient_of_periods","_normalize","_an_padic") and "elliptic_curves" in code.co_filename:
        if code not in seen:
            seen.add(code)
            path = Path(code.co_filename)
            print("SOURCE", path.name, code.co_name, code.co_firstlineno, hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)
        frame.f_trace_lines = False
        return capture
    return None

control = EllipticCurve("389a1").sha().p_primary_bound(p)
print("CONTROL",control,flush=True)
if control != 0:
    raise ValueError("control")
sys.settrace(select)
try:
    bound = E.sha().p_primary_bound(p)
finally:
    sys.settrace(None)
print("EXPONENT",bound,flush=True)
if not verified or bound != 0 or not any(c.co_name=="p_primary_bound" for c in seen):
    raise ValueError("missing evidence or different result")
