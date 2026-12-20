"""I9 passive Fock lift dGamma(H512). Coherent amplitudes evolve by U16.
Two *alternative* coherent inputs with mean N each, not a split coherent beam.
Inward window +/-epsilon to 0. End at finite cutoff, subtract leading tail.
"""
from hc_halo import I,K,T,D,P,s
import numpy as np
from scipy.integrate import solve_ivp
A=K.T*T/s.sqrt(15)
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
Y=A*D*V
assert Y.T*Y==4*s.eye(2)/15
assert K.T*D==s.zeros(2,16)
assert K.T*T*D==-s.Matrix([[0,1],[1,0]])*K.T*T*D**2
# Exact canonical commutator [sum H_ij a_i^dag a_j, a_k^dag] = sum H_ik a_i^dag
# hence coherent product and amplitude evolution without Fock truncation.
M=np.array(T,float)/np.sqrt(15)
d=np.array(D.diagonal(),float).ravel()
V=np.array(V,complex)
k=np.array(K.T,float)
def calc(t0,ratio):
    end=t0/ratio
    def rhs(t,y):
        Z=y.reshape(16,2)
        return (M@Z-1j*d[:,None]*Z/(4*t**3)).ravel()
    sol=solve_ivp(rhs,(t0,end),V.ravel(),method='DOP853',rtol=2e-10,atol=2e-13)
    assert sol.success
    Z=sol.y[:,-1].reshape(16,2)
    assert np.linalg.norm(Z.conj().T@Z-np.eye(2))<2e-6
    core=k@Z-4j*end**3*k@M@(d[:,None]*Z)
    delta=core[:,0]-core[:,1]
    return np.vdot(delta,delta).real/(2*t0**6)
print('target coefficient',64/15,'N eps^6 for r=1/2',15*np.log(2)/64)
for eps in [.12,.06,.03]:
    for sign in [1,-1]:
        a,b=[calc(sign*eps,n) for n in (3,5)]
        print('t0',sign*eps,'coefficient cutoff /3,/5',a,b,'r tuned',np.exp(-b*15*np.log(2)/64),flush=True)
        assert abs(b-64/15)<1
