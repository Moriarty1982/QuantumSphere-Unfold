"""Independent numerical check using k743b, SVD, and a 5-qubit HC readout."""
import ast
from pathlib import Path
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
lines=Path('notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/k743b_gegenprobe.wl').read_text(encoding="utf-8").splitlines()
def raw(name):
    t=next(l for l in lines if l.startswith(name+'=')).split('=')[1].split(';')[0]
    return np.array(ast.literal_eval(t.replace('{','[').replace('}',']')),float)
T=raw('Tm')
D=np.diag(raw('tau'))
E=np.eye(16)
K=E[:,[0,8]]
B=E[:,np.arange(16)^8]@(2*K@K.T-E)
def basis(M):
    u,d,_=np.linalg.svd(M,full_matrices=False)
    return u[:,d>1e-8]
def close(M):
    A=basis(M)
    for _ in range(16):
        N=basis(np.column_stack([A,T@A,D@A,B@A]))
        if N.shape==A.shape:return N
        A=N
    raise AssertionError
A=close(K)
Q=E-A@A.T
assert A.shape==(16,4)
# Use the explicit four nonzero coordinates of the unprojected wall sources.
def marks(j):
    high=E[1]+j*E[2]
    low=E[9]+j*E[10]
    return .75*Q@np.column_stack([high-low,-high-low])
X,Z=marks(1),marks(-1)
circuit=QuantumCircuit(5)
circuit.h(4)
# B exchanges the two halves with a minus for non-core modes.
controlled=np.eye(32)
controlled[16:,16:]=B
circuit.unitary(controlled,range(5))
circuit.h(4)
def hc(x):
    return Statevector(np.r_[x,np.zeros(16)]/np.linalg.norm(x)).evolve(circuit).data.reshape(2,16)
for j in [0,1]:
    arms=[hc(w[:,j]) for w in [X,Z]]
    print('surviving port and inner product',j,np.vdot(arms[0][j],arms[1][j]))
    assert all(np.isclose(np.linalg.norm(x[j]),1) for x in arms)
    assert abs(np.vdot(arms[0][j],arms[1][j]))<1e-10
    cosines=np.linalg.svd(close(X[:,[j]]).T@close(Z[:,[j]]),compute_uv=False)
    print('squared principal cosines',cosines**2)
    assert np.allclose(cosines**2,.2)
# For active T K, construct the left actions with doubled quaternion blocks.
def cd(x,y):
    if len(x)==1:return x*y
    a,b=np.split(x,2);c,d=np.split(y,2)
    conj=lambda v:np.r_[v[0],-v[1:]]
    return np.r_[cd(a,c)-cd(conj(d),b),cd(d,a)+cd(b,conj(c))]
def left(v):return np.stack([cd(v,e) for e in E],axis=1)
L=left(E[8])
G=-L/2-np.stack([cd(e,E[8]) for e in E],axis=1)
a,b=[L@left((E[1]+j*E[2])/np.sqrt(2))@G for j in [1,-1]]
Y=K@np.array([[-1,1],[1,1]])/np.sqrt(2)
assert np.allclose(Q@a@Y,X) and np.allclose(Q@b@Y,Z)
cosines=np.linalg.svd(basis(Q@a@A).T@basis(Q@b@A),compute_uv=False)
assert np.allclose(cosines**2,5/33)
print('pretransport squared principal cosines',cosines**2)
f=(E[2]+E[9])/np.sqrt(2)
l=L@f
# Orthogonal external path labels, conditioned on the halo contact.
def readout(x,y):
    return np.stack([hc(x)*np.linalg.norm(x),hc(y)*np.linalg.norm(y)],axis=1)/np.hypot(np.linalg.norm(x),np.linalg.norm(y))
F=readout(Q@b@f,Q@a@f)
H=readout(Q@a@l,Q@b@l)
for i in [0,1]:
    w=np.linalg.norm(F[i])**2
    z=np.vdot(F[i],H[i])/np.sqrt(w)/np.linalg.norm(H[i])
    print('port, probability, conditional overlap',i,w,z)
    assert np.isclose(w,.5) and np.isclose(z,2*i-1)
assert abs(np.vdot(F,H))<1e-10
print('PASS')
