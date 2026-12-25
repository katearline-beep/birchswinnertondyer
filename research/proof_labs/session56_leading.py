"""Bound the fourth Taylor coefficient conditionally on order >= 4."""
from fractions import Fraction
from pathlib import Path
from runpy import run_path

here = Path(__file__).resolve().parent
m = run_path(str(here / "session54_mellin.py"))
b = run_path(str(here / "session54_endpoints.py"))
F, S = b["F"], m["S"]
lo, hi, root = b["pi0"], b["pi1"], b["r"]
expbounds, ceil, D = b["expbounds"], b["ceil"], m["D"]
steps = 1024
if F % steps or S != b["S"]:
    raise ValueError("incompatible scale")
for i in range(8*steps+1):
    u = i*F//steps
    l,h = expbounds(u,u)
    q0,q1 = expbounds(-ceil(2*hi*h,root), -2*lo*l//(root+1)+1)
    w0,w1 = l*i**4//steps**4, ceil(h*i**4,steps**4)
    z = D(i)/steps
    t = z.exp()
    q = (-D(2)*D("3.141592653589793238462643383279502884197")*t/D(234446).sqrt()).exp()
    for a,c,value in [(q0,q1,q),(w0,w1,t*z**4)]:
        if not (int(value*S)-2)*F <= a*S <= c*S <= (int(value*S)+2)*F:
            raise ArithmeticError(f"endpoint {i}")
L,U = m["moment"](m["coefficients"](),steps)
print("Completed fourth derivative", L,U)
# If ord L >= 4, the completion contributes only its constant factor.
lower = Fraction(2*lo*L,24*(root+1))
upper = Fraction(2*hi*U,24*root)
print("Outward thousandths",lower*1000//1, -((-upper*1000)//1))
if not Fraction(881,100) < lower <= upper < Fraction(908,100):
    raise ArithmeticError("coefficient outside stated interval")
print("Conditional on order >= 4, 8.81 < L^(4)(1)/24 < 9.08")
