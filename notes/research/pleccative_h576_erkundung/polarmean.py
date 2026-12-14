import sympy as sp
import numpy as np
from qiskit.quantum_info import DensityMatrix,Statevector,Operator,Kraus
a=sp.symbols('a',real=True)
I=sp.eye(2)
i=sp.Matrix([[0,1],[-1,0]])
j=sp.diag(1,-1)
k=j*i
def ad(g,m): return g*m*g.T
def arr(m): return np.array(m,float)
for s in (1,-1):
    M=I+a*(j+s*i)
    N=ad(i,M)
    A=(M+N)/2
    assert A==I+s*a*i and sp.simplify(A.T*A)==(1+a*a)*I
    assert (M+ad(j,M))/2==I+a*j and (M+ad(k,M))/2==I
    assert sp.simplify(N*M-M*N)==-4*s*a*a*k
    assert sp.simplify(N*M-(I+2*s*a*i-2*a*a*(I+s*k)))==sp.zeros(2)
    print('s',s,'mean',A,'sequential',sp.expand(N*M))
    for b in [.03536977031292,.03958848376825]:
        m=arr(M.subs(a,b))
        q=arr(A.subs(a,b))/np.sqrt(1+b*b)
        v=np.array([1.,-s])/np.sqrt(2)
        assert np.allclose(m@v,v)
        P=(np.eye(4)+np.kron(arr(i),arr(i)))/2
        psi=Statevector(m.flatten()/np.linalg.norm(m))
        proj=psi.evolve(Operator(P))
        prob=np.linalg.norm(proj.data)**2
        assert np.allclose(proj.data/np.sqrt(prob),q.flatten()/np.sqrt(2))
        assert abs(prob-(1+b*b)/(1+2*b*b))<1e-12
        dephase=Kraus([P,np.eye(4)-P])
        purity=DensityMatrix(psi).evolve(dephase).purity().real
        assert abs(purity-(prob**2+(1-prob)**2))<1e-12
        scale=np.sqrt(1+b*b)+b
        K=arr(A.subs(a,b))/scale
        assert np.allclose(K.T@K,(1+b*b)/scale**2*np.eye(2))
        print('a, operator projection probability, nonselective purity, scaled coherent success',b,prob,purity,(1+b*b)/scale**2)
print('OK')
