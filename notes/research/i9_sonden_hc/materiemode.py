"""Erkundung: notwendige ODE einer k804-Paarkoordinate gegen OP5."""
import ast
from pathlib import Path
import sympy as s
t = s.symbols('t',positive=True)
A,B = s.symbols('A B')
def check(M,C,u):
    H = M+C/t**3
    rho = u*u.H
    jets = []
    for n in range(7):
        jets.append(s.simplify(s.trace(C*rho)))
        if n==0:
            derivs = [rho]
        next_rho = s.zeros(M.rows)
        for r in range(n+1):
            Hr = H.diff(t,r).subs(t,s.Rational(1,2))
            prev = derivs[n-r]
            next_rho += -s.I*s.binomial(n,r)*(Hr*prev-prev*Hr)
        rho=next_rho.applyfunc(s.expand)
        derivs.append(rho)
    print("J derivatives 0..6",jets)
    residuals=[jets[n+4]+A*jets[n+2]+B*jets[n] for n in range(3)]
    fit=s.solve(residuals[:2],(A,B),dict=True)[0]
    print("necessary coefficients",fit,"sixth-order residual",s.simplify(residuals[2].subs(fit)))
    assert not s.solve(residuals,(A,B))
    return jets
u=s.Matrix([[2,-1+s.I,0],[0,0,s.sqrt(6)]]).T/s.sqrt(6)
jets=check(s.diag(s.Matrix([[0,-s.I],[s.I,0]]),0),s.diag(1,-1,0)/4,u)
assert jets[:3]==[s.Rational(1,12),s.Rational(1,3),1]
lines=Path("notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/k743b_gegenprobe.wl").read_text(encoding="utf-8").splitlines()
def read(name):
    value=next(line for line in lines if line.startswith(name+"=")).split("=")[1].split(";")[0]
    return ast.literal_eval(value.replace("{","[").replace("}","]"))
E=s.eye(16)
v=(2*E[:,2]+(-1+s.I)*E[:,1])/s.sqrt(6)
check(s.I*s.Matrix(read("Tm"))/s.sqrt(15),s.diag(*read("tau"))/4,v.row_join(E[:,0]))
