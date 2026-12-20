"""H512 with optional one-excitation mode embedding. No detector tensor factor assumed."""
from hc_halo import s,I,K,T,D,P,Q
import numpy as np
from scipy.integrate import solve_ivp
S=I-K*K.T
assert S.rank()==14 and K.rank()==2
assert Q*T==T*Q and Q*D==D*Q and K.T*Q==s.zeros(2,16)
f=(I[:,2]+I[:,9])/s.sqrt(2) # i9_fluss, E=e2, B=-e1
U=s.sqrt(2)*(P*f).row_join((I-P)*f)
assert U.T*Q*U==s.eye(2)*s.Rational(5,7)
print('dark fraction light B',U.T*Q*U)
# shell vacuum plus 14 modes, core vacuum plus 2 modes
V=np.zeros((15,3,16),complex)
for j,k in enumerate([i for i in range(16) if i not in (0,8)]): V[j+1,0,k]=1
V[0,1,0]=V[0,2,8]=1
V=V.reshape(45,16)
assert np.allclose(V.T@V,np.eye(16))
M=np.array(T,float)/np.sqrt(15)
d=np.array(D.diagonal(),float).ravel()
def test(Y,report):
    for name,r in [('balanced',np.ones((2,2))/2),('mixed',np.eye(2)/2)]:
        rho=Y@r@Y.conj().T
        red=np.trace((V@rho@V.T).reshape(15,3,15,3),axis1=1,axis2=3)
        idx=[i for i in range(16) if i not in (0,8)]
        F=Y[idx,:]
        p=np.trace(red[1:,1:]).real
        assert np.allclose(red[1:,1:],F@r@F.conj().T)
        assert np.isclose(red[0,0],1-p) and p>=5/7-1e-9
        # polar decomposition F = isometry * H, retained two-mode basis
        u,w,vh=np.linalg.svd(F,full_matrices=False)
        J=u@vh
        R=J.conj().T@red[1:,1:]@J/p
        vis=abs(R[0,1])/np.sqrt((R[0,0]*R[1,1]).real)
        if name=='balanced': assert np.isclose(vis,1)
        if report: print(name,'shell %.9f purity %.9f visibility %.9f'%(p,np.trace(R@R).real,vis))
Y=np.array(U,complex)
for side in [1,-1]:
    def rhs(t,y):
        Z=y.reshape(16,2)
        return (M@Z-1j*d[:,None]*Z/(4*t**3)).ravel()
    sol=solve_ivp(rhs,(side*.5,side*.1),Y.ravel(),method='DOP853',rtol=1e-11,atol=1e-13)
    assert sol.success
    print('formal test',side*.5,'to',side*.1)
    test(sol.y[:,-1].reshape(16,2),True)
# Orthogonal core tags give zero in an additional controlled measurement.
tags=K.T*T*U
assert tags.T*tags==4*s.eye(2)
print('normalized tag overlap',tags[:,0].dot(tags[:,1])/4)
