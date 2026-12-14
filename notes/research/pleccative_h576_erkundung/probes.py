"""Run python probes.py. H551 orientation. Ancilla coherent, noiseless."""
import sympy as sp
import numpy as np
from qiskit.quantum_info import Statevector, Operator
a=sp.symbols('a',real=True)
I=sp.eye(2)
j=sp.diag(1,-1)
i=sp.Matrix([[0,1],[-1,0]])
k=j*i
plus=sp.Matrix([1,1])/sp.sqrt(2)
V=sp.kronecker_product(plus,I)
for g in (j,k):
    assert V.T*sp.kronecker_product(k,g)*V==g
for s in (1,-1):
    v=sp.Matrix([1,-s])/sp.sqrt(2)
    w=j*v
    M=I+a*(j+s*i)
    A,B=M*v,M*w
    assert sp.simplify(A-v)==sp.zeros(2,1) and sp.simplify(B-w-2*a*v)==sp.zeros(2,1)
    raw=sp.Matrix([sp.simplify(A.dot(g*B)) for g in (I,j,k)])
    assert raw==sp.Matrix([2*a,1,-2*s*a])
    norm=sp.sqrt(1+4*a*a)
    r=raw/norm
    assert sp.simplify(-r[2]/(2*r[1])-s*a)==0
    print('s',s,'I,j,k',list(raw),'half derivative',list(raw.diff(a)/2))
    t=sp.symbols('t',real=True)
    U=sp.cos(t)*I+sp.sin(t)*i
    print('common rotation', [sp.trigsimp((U*v).dot(g*U*w)) for g in (I,j,k)])
    for val in (0,-.2,.03536977031292,.03958848376825):
        state=Statevector(np.array(A.col_join(B/norm).subs(a,val),complex).flatten()/np.sqrt(2))
        data=np.array([state.expectation_value(Operator.from_label(op)).real for op in ('XI','XZ','XX')])
        assert np.allclose(data,np.array(r.subs(a,val),float).flatten())
        phi=np.arctan(-data[2]/(2*data[1]))
        assert abs(phi-np.arctan(s*val))<1e-13
        if val>.039: print('cross',data,'phi (coefficient of i)',phi)
print('OK')

