"""I9: distinction between HC basis change and controlled readout."""
import sympy as s
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace

X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
I=s.eye(2)
a=s.pi/4
U=s.cos(a/2)*I-s.I*s.sin(a/2)*Z
W=s.simplify(U*X*U.H)
assert s.simplify(W-(X+Y)/s.sqrt(2))==s.zeros(2)
P=(I+X)/2
Q=(I+W)/2
p=s.simplify(s.trace(P*Q))
assert s.simplify(p-s.cos(a/2)**2)==0
print("same, flip, contrast",p,s.simplify(1-p),s.simplify(2*p-1))
assert s.simplify(s.trace(Q*U*P*U.H))==1
print("joint basis change probability",1)
for beta in [0,s.pi/3,s.pi/2]:
    psi=s.Matrix([s.cos(beta/2),s.sin(beta/2)])
    c=s.simplify((psi.H*U*U*psi)[0])
    r=s.simplify(s.expand_complex(c*s.conjugate(c)))
    for controlled in [False,True]:
        qc=QuantumCircuit(3)
        qc.h(0)
        for q,sign in [(1,1),(2,-1)]:
            qc.ry(float(beta),q)
            qc.rz(sign*np.pi/4,q)
            if controlled:
                qc.crz(-sign*np.pi/2,0,q)
        state=partial_trace(Statevector.from_instruction(qc),[1,2]).data
        expected=r if controlled else s.Integer(1)
        assert np.allclose(state,[[.5,float(expected)/2],[float(expected)/2,.5]])
        print("pointer beta",beta,"controlled",controlled,"r",expected,"purity",s.simplify((1+expected**2)/2))
print("equatorial conditional: weights",(1+r)/2,(1-r)/2,"eta",s.log((1+r)/(1-r))/2)
