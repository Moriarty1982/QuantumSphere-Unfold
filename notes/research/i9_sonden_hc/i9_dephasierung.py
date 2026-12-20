"""I9: conditional two-probe pulse in HC basis; not a native OP5 action."""
import numpy as np
import sympy as s
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace

a,b=s.symbols('a b',real=True)
def pointer(x):
    return s.Matrix([s.cos(x),s.sin(x)])
def branch(sign):
    return s.kronecker_product(pointer(sign*a),pointer(sign*b))
overlap=s.trigsimp(branch(1).dot(branch(-1)))
assert s.trigsimp(overlap-s.cos(2*a)*s.cos(2*b))==0
print("SymPy independent probes",overlap)

def simulate(x,y,axis='B',initial='plus',shared=False):
    # HC exchange B=Z, selector D=X. exp(-i*x*Z*Y) = RZY(2*x).
    qc=QuantumCircuit(3)
    if initial=='plus':
        qc.h(0)
    if axis=='D':
        qc.h(0)
    for probe,angle in [(1,x),(1 if shared else 2,y)]:
        qc.ry(2*angle,probe)
        qc.cry(-4*angle,0,probe)
    if axis=='D':
        qc.h(0)
    return partial_trace(Statevector.from_instruction(qc),[1,2]).data

for deg in [0,15,22.5,30,45]:
    x=np.deg2rad(deg)
    for sign in [-1,1]:
        rho=simulate(x,sign*x)
        assert np.allclose(rho,[[.5,.5*np.cos(2*x)**2],[.5*np.cos(2*x)**2,.5]])
    print('pulse area per probe (deg), coherence, backward weight',deg,round(2*rho[0,1].real,10),round(.5-rho[0,1].real,10))
x=np.pi/8
for name,rho in [('common pointer opposite signs',simulate(x,-x,shared=True)),('D coupling equal HC superposition',simulate(x,x,'D')),('D coupling initial HC plus port',simulate(x,x,'D','port'))]:
    print(name,np.round(rho.real,8))
w,g=s.symbols('omega Gamma',positive=True)
A=s.Matrix([[0,-2*w],[2*w,-g]])
print('H312 discriminant',s.factor(s.trace(A)**2-4*A.det()))
