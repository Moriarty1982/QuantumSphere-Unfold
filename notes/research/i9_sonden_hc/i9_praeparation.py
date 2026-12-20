"""I9 exploration: HC instrument vs light geometry. No assumed reset."""
import sympy as s
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, DensityMatrix, partial_trace, Pauli

# HC eigenbasis on system; independent pointer axes on A,B.
Z=s.diag(1,-1)
X=s.Matrix([[0,1],[1,0]])
I=s.eye(2)
kron=s.kronecker_product
def comm(A,B):
    return A*B-B*A
probe=kron(Z,I)-kron(I,Z)
B=kron(Z,I,I)
for name,H in [('local',kron(I,probe)),('HC',kron(Z,probe)),('selector',kron(X,probe))]:
    assert comm(H,kron(I,Z,I))==comm(H,kron(I,I,Z))==s.zeros(8)
    print(name,'rank of commutator with HC:',comm(H,B).rank())
beta=s.symbols('beta',real=True)
r=s.simplify(s.cos(s.pi/4)**2+s.cos(beta)**2*s.sin(s.pi/4)**2)
print("independent identical pure pointers, opposite rotations r =",r)

def measurement(kind):
    q=QuantumCircuit(3)
    if kind=='selector':
        q.h(0)
    for i,sign in [(1,1),(2,-1)]:
        q.rz(sign*np.pi/4,i)
        if kind!='local':
            q.crz(-sign*np.pi/2,0,i)
    if kind=='selector':
        q.h(0)
    return q

for kind in ['local','HC','selector']:
    for angle in [0,np.pi/3,np.pi/2]:
        init=QuantumCircuit(3)
        init.h(0)
        init.ry(angle,[1,2])
        state=Statevector.from_instruction(init.compose(measurement(kind)))
        z=state.expectation_value(Pauli('IZI')).real
        coherence=2*partial_trace(state,[1,2]).data[0,1].real
        assert np.isclose(z,np.cos(angle))
        assert np.isclose(coherence,float(r.subs(beta,angle)) if kind=='HC' else 1)
        print(kind,round(np.degrees(angle)), 'Z_A',round(z,8),'r',round(coherence,8))
    # Can the two pointers distinguish the HC labels? Trace distance.
    for mixed in (False,True):
        pointer=np.eye(4)/4 if mixed else np.ones((4,4))/4
        outputs=[]
        for i in [0,1]:
            rho=DensityMatrix(np.kron(pointer,np.diag([1-i,i])))
            outputs.append(partial_trace(rho.evolve(measurement(kind)),[0]).data)
        distance=np.linalg.norm(outputs[0]-outputs[1],ord='nuc')/2
        assert np.isclose(distance,np.sqrt(3)/2 if kind=='HC' and not mixed else 0)
        print(kind,'mixed' if mixed else 'equatorial pure','record distance',round(distance,8))
