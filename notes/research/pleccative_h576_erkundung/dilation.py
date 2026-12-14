"""Run python dilation.py here. Core in indices 0,8. Other indices flag failure."""
from pathlib import Path
from scipy.linalg import expm
from qiskit.quantum_info import Operator, Statevector, partial_trace
import numpy as np
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
K=I-S
assert all(g*K==K*g for g in (H,L,R,C,B,J,X))
TT=ns['TT']
E=np.eye(16)
T={}
for r in range(1,16):
    t=(exact(TT[r].T)+exact(TT[:,r,:].T))/2
    assert t==I[:,r]*I[:,0].T-I[:,0]*I[:,r].T
    T[r]=np.array(t,float)
print('G and stock generators preserve K; 15 plane generators verified')
F=E[:,[0,8]]
def rot(U): return expm(np.arctan2(U[1,0],U[0,0])*T[8])
def check(p,q): assert np.allclose(p,q,rtol=0,atol=2e-12)
def build(a,s,r):
    M=np.eye(2)+a*np.array([[1,s],[-s,-1]])
    left,d,right=np.linalg.svd(M)
    if np.linalg.det(left)<0:
        left[:,1]*=-1
        right[1,:]*=-1
    assert np.linalg.det(right)>0
    check(d,[sqrt(1+a*a)+a,sqrt(1+a*a)-a])
    P=np.array([[0,-1],[1,0]])
    U=rot(left@P)@expm(np.arccos(d[1]/d[0])*T[r])@rot(P.T@right)
    assert Operator(U).is_unitary()
    check(F.T@U@F,M/d[0])
    return U,M,d[0]
for a in [.03536977031292,.03958848376825]:
    for s in [1,-1]:
        v=np.array([1,-s])/sqrt(2)
        w=np.array([1,s])/sqrt(2)
        for r in T:
            if r==8: continue
            U,M,h=build(a,s,r)
            V,_,h1=build(a/98,s,r)
            check(np.linalg.matrix_power(F.T@V@F,98),M/h1**98)
            inputs=np.column_stack((v,w))
            data=U@F@inputs
            check(data.T@data,np.eye(2))
            out=F.T@data
            probs=np.sum(out**2,axis=0)
            check(probs,[1/h**2,(1+4*a*a)/h**2])
            psi=Statevector(out.T.flatten()/np.linalg.norm(out))
            j,k=[psi.expectation_value(Operator.from_label(op)).real for op in ('XZ','XX')]
            check(-k/(2*j),s*a)
            full=Statevector(data.T.flatten()/sqrt(2))
            check(partial_trace(full,[0,1,2,3]).data,np.eye(2)/2)
        print('a,s',a,s,'p(v),p(w)',probs,'joint',probs.mean(),'98 filters joint',(1+2*a*a)/h1**196,'q',-k/(2*j))
print('OK')
# Post hoc: high qubit is the core coordinate, low three are the environment.
assert (I+J)/2==K
from qiskit.quantum_info import DensityMatrix,Kraus
p=np.array(K,float)
channel=Kraus([p,E-p])
for s in (1,-1):
    for r in T:
        if r==8: continue
        U,M,h=build(.03958848376825,s,r)
        for x in [np.array([1.,-s])/sqrt(2),np.array([1.,s])/sqrt(2)]:
            rho=DensityMatrix(U@F@x)
            mixed=partial_trace(rho,[0,1,2]).data
            check(partial_trace(rho.evolve(channel),[0,1,2]).data,mixed)
            y=M@x/h
            flag=np.eye(2)[r//8]
            check(mixed,np.outer(y,y)+(1-y@y)*np.outer(flag,flag))
            assert np.trace(mixed@mixed).real<1-1e-8
print('K=(I+JL)/2, unconditioned outputs mixed: 56 checks OK')
