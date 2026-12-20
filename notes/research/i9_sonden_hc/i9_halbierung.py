"""I9: Zeit- und Sondensymmetrie bei endlichem Puls; bedingte Zeigermodelle."""
import numpy as np
import sympy as s
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace

t=s.symbols('t',real=True)
width,angle=s.symbols('width angle',positive=True)
pulse=angle*width/(s.pi*(t*t+width**2))
half=s.integrate(pulse,(t,-s.oo,0))
full=s.integrate(pulse,(t,-s.oo,s.oo))
assert 2*half==full==angle
print('even pulse per detector: at centre',half,'after pulse',full)
a=s.symbols('a',real=True)
for label,expr in [('independent',s.cos(2*a)**2),('shared equal',s.cos(4*a)),('shared opposite',s.Integer(1))]:
    print(label,'zeros in [0,pi/4]',s.solveset(expr,a,domain=s.Interval(0,s.pi/4)))
    for deg in (15,22.5,30,45):
        theta=s.Rational(str(deg))*s.pi/180
        qc=QuantumCircuit(3)
        qc.h(0)
        for probe,sign in [(1,1),(2 if label=='independent' else 1,-1 if label=='shared opposite' else 1)]:
            qc.ry(2*sign*float(theta),probe)
            qc.cry(-4*sign*float(theta),0,probe)
        measured=2*partial_trace(Statevector.from_instruction(qc),[1,2]).data[0,1]
        r=expr.subs(a,theta)
        assert np.isclose(measured,float(r))
        print(deg,'signed coherence',r)
print('at pi/8, independent: half log ratio',s.log((1+s.cos(s.pi/4)**2)/(1-s.cos(s.pi/4)**2))/2)
