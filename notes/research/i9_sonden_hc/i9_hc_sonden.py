"""I9 exploration: real HC split and an explicitly assumed two-mode encoding."""
import numpy as np
import sympy as s
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
a=s.symbols('a',real=True)
E=s.Matrix([s.cos(a),s.sin(a),0])
B=s.Matrix([s.sin(a),-s.cos(a),0])
u,v=(E+B)/2,(E-B)/2
print("field norms squared (electric parts), cross",*[s.trigsimp(x) for x in (u.dot(u),v.dot(v),u.dot(v))])
assert all(s.trigsimp(x)==0 for x in (u.dot(u)-s.Rational(1,2),v.dot(v)-s.Rational(1,2),u.dot(v)))
# q0 is an extra control only for the conditional-coupling comparison.
for prep in ('single photon','independent pointers'):
    qc=QuantumCircuit(3)
    qc.h(1)
    if prep=='single photon':
        qc.cx(1,2)
        qc.x(2)
    else:
        qc.h(2)
    initial=Statevector.from_instruction(qc)
    print(prep,'occupations 00 01 10 11',initial.probabilities([1,2]).round(6))
    for n in (1,2):
        one=partial_trace(initial,[0,3-n])
        print(n,'purity',round(one.purity().real,8),'coherence',round(2*abs(one.data[0,1]),8))
    for sign in (-1,1):
        test=qc.copy()
        test.h(0)
        for q,d in [(1,1),(2,sign)]:
            test.rz(d*np.pi/4,q)
            test.crz(-d*np.pi/2,0,q)
        rho=partial_trace(Statevector.from_instruction(test),[1,2])
        r=2*rho.data[0,1]
        expect=0.5 if prep=='independent pointers' else (1+sign)/2
        assert np.isclose(r,expect)
        print('extra control, relative sign',sign,'r',round(r.real,8))
# Moment at a fixed time: same common pulse and opposite instantaneous directions.
z=s.symbols('z',real=True)
for sign in (-1,1):
    overlap=s.simplify(s.cos(2*z*(1-sign)))
    print('single excitation overlap',sign,overlap)
