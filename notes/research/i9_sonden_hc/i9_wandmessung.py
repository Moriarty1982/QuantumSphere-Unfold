"""I9: two identical independent pointers. H561 profiles mapped to pulse area."""
import sympy as s
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import partial_trace, Statevector
from qiskit.circuit.library import UnitaryGate

t=s.symbols('t',real=True)
v,w=s.symbols('v w',positive=True)
for name,F in [('P3',(1+s.tanh(v*t/w))/2),('P4',(1+s.erf(v*t/w))/2)]:
    pulse=s.diff(F,t)
    assert s.simplify(pulse.subs(t,-t)-pulse)==0
    assert (s.limit(F,t,-s.oo), F.subs(t,0),s.limit(F,t,s.oo))==(0,s.Rational(1,2),1)
    print(name,pulse,'integrated fractions 0,1/2,1')
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
Z=s.diag(1,-1)
def rotation(model,sign,f):
    axis,angle=(sign*Y,s.pi*f/4) if model=='A' else ((Z+sign*X)/s.sqrt(2),s.pi*f/2)
    return s.eye(2)*s.cos(angle)-s.I*axis*s.sin(angle)
f=s.symbols('f',real=True)
for model in ['A','B']:
    U,V=[rotation(model,sign,f) for sign in [1,-1]]
    overlap=s.trigsimp((V.H*U)[0,0])
    print(model,'one pointer overlap',overlap)
    for fraction in [0,s.Rational(1,2),1]:
        circuit=QuantumCircuit(3)
        circuit.h(0)
        for q in [1,2]:
            for ctrl,op in enumerate([U,V]):
                gate=UnitaryGate(np.array(op.subs(f,fraction),complex))
                circuit.append(gate.control(1,ctrl_state=ctrl),[0,q])
        rho=partial_trace(Statevector.from_instruction(circuit),[1,2]).data
        r=s.simplify(overlap.subs(f,fraction)**2)
        assert np.allclose(2*rho[0,1],complex(r))
        print('fraction',fraction,'coherence',r,'backward',(1-r)/2)
    for sign,op in [(1,U),(-1,V)]:
        state=op.subs(f,1)[:,0]
        assert s.simplify(state*state.H-(s.eye(2)+sign*X)/2)==s.zeros(2)
    print('same final pointer projectors verified')
