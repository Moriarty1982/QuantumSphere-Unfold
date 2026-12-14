"""Run python switch.py. Row-major vectorization of the wall algebra."""
import sympy as sp
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator, Statevector, Kraus, DensityMatrix
I=sp.eye(2)
i=sp.Matrix([[0,1],[-1,0]])
j=sp.diag(1,-1)
k=j*i
E=sp.eye(4)
L=lambda x: sp.kronecker_product(x,I)
R=lambda x: sp.kronecker_product(I,x.T)
vec=lambda x: x.reshape(4,1)/sp.sqrt(2)
D=lambda x: vec(I).row_join(vec(x))
A,B=D(j),D(i)
P=(E+L(k)*R(k))/2
N=E-P
T=P+R(k)*N
U=P+L(k)*N
kap=2*vec(I)*vec(I).T-E
assert T==T.T and T*T==E and U*U==E and U.T==U
assert T*A==B and U*A==B*j and T*kap==kap*T
assert T*L(j)*T==L(j)*R(k)
assert L(j)*R(k)*B==B*k and L(i)*kap*B==B*k
assert -L(i)*B==B*i and kap*B==B*j
print('D1 to D2',B.T*T*A,'alternative',B.T*U*A)
print('direct projection',B.T*A)
a=sp.symbols('a',real=True)
for s in [1,-1]:
    u=j+s*i
    M=I+a*u
    assert (L(u)*A).rank()==2
    for side in [L,R]:
        W=B.T*side(M)*A
        print('s',s,'projection after shear',W,'det',W.det())
        assert W.det()==-s*a*a
    Q=(I+s*a*i)/sp.sqrt(1+a*a)
    assert sp.simplify(T*L(Q)*T*A-A*Q.T)==sp.zeros(4,2)
qc=QuantumCircuit(2)
qc.h([0,1])
qc.cz(0,1)
qc.h([0,1])
arr=lambda x: np.array(x,complex)
qc.x(0)
assert np.allclose(Operator(qc).data,arr(T))
dephase=Kraus([arr(P),arr(N)])
for v in [np.array([1,z])/np.sqrt(2) for z in [1,-1,1j,-1j]]:
    psi=Statevector(arr(A)@v)
    out=psi.evolve(qc)
    assert np.allclose(out.data,arr(B)@v)
    assert np.allclose(out.evolve(qc).data,psi.data)
    assert abs(DensityMatrix(psi).evolve(dephase).purity()-.5)<1e-12
print('Qiskit circuit matrix, round trips and dephasing OK')

# Post hoc: D3 null strands and time orientation on both dictionaries
for g,h in [(j,k),(k,j)]:
    A=D(g)
    P=(E+L(h)*R(h))/2
    for side in [L,R]:
        W=P+side(h)*(E-P)
        C=B.T*W*A
        assert W*W==E and W.T==W
        effective=A.T*W*(-L(i))*W*A
        assert effective==C.det()*i
        print('dictionary', 'D1' if g==j else 'D3','side',('L' if side==L else 'R'),'orientation',C.det())
    for s in [1,-1]:
        v=sp.Matrix([1,-s])
        assert ((L(j+s*i)*A*v)==sp.zeros(4,1))==(g==k)

