from math import acos, atan, exp, sqrt, pi, log, degrees, cos, sin
import numpy as np
from qiskit.quantum_info import Statevector, DensityMatrix

def projector(t):
    return DensityMatrix(Statevector([cos(t),sin(t)])).data

def amplitude(phi):
    a=pi/2-6*phi
    diff=projector(a)-projector(-a)
    x=sin(12*phi)
    assert np.allclose(diff,[[0,x],[x,0]],atol=1e-14,rtol=0)
    return x

iso=acos(1/sqrt(3))
b0=log(3)/2
b=.5494056410
bs=2/(4-atan(3/sqrt(2))/pi)
assert abs(bs-.549417509080936)<1e-14
phi=.0395773
target=amplitude(phi)
print('H576 phi deg, X coefficient',degrees(phi),target)
for name,v in [('iso',b0),('register',b),('k4',bs)]:
    x=acos(exp(-v))-iso
    print(name,'beta, tilt rad/deg, X, fraction',v,x,degrees(x),amplitude(x),amplitude(x)/target)
    assert abs(amplitude(-x)+amplitude(x))<1e-14
assert 0<acos(exp(-bs))-iso<pi/24
for sign in [1,-1]:
    print('inverse only: beta',-log(cos(iso+sign*phi)))
def test(beta,offset):
    t=acos(exp(-beta))
    a=pi/4+offset
    n=np.array([cos(t),sin(t)*cos(a),sin(t)*sin(a)])
    P=np.eye(3)-np.outer(n,n)
    U=P/np.linalg.norm(P,axis=0)
    gaps=np.degrees(np.arccos((U.T@U)[[0,1,2],[1,2,0]]))
    d=P@np.ones(3)
    print('az offset, angles, |Pd|, signed component',offset,gaps,np.linalg.norm(d),(d[1]-d[2])/sqrt(2))
    assert abs(-log(n[0])-beta)<1e-14
    assert np.allclose(gaps,120,rtol=0,atol=1e-9)==(beta==b0)
    return d
test(b0,0)
test(b,0)
x=acos(exp(-b))-iso
assert np.allclose(test(b,x),test(b,-x)[[0,2,1]])

# Post hoc: use positive ratios r_i = n_i / sqrt(1-n_i^2)
# for the three equal 120 degree gap equations.
import sympy as sp
r,s,t=sp.symbols('r s t')
G=sp.groebner([2*r*s-1,2*s*t-1,2*t*r-1],r,s,t)
print('equal gaps:',list(G))
for f in [r-t,s-t,2*t**2-1]:
    assert G.reduce(f)[1]==0
z=sp.symbols('z',real=True)
assert sp.simplify(sp.expand_trig(sp.cos(sp.acos(1/sp.sqrt(3))+z))-(sp.cos(z)-sp.sqrt(2)*sp.sin(z))/sp.sqrt(3))==0
print('addition formula: exact')
