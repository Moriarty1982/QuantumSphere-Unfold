"""I9: oriented SU(2) axes in the fixed H561 field basis."""
import numpy as np
from scipy.linalg import polar, norm
from i9_polar import run, S

X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
pauli=np.array([X,Y,Z])
W=S(np.pi/4)@X@S(-np.pi/4)
axis=np.array([1.,1.,0.])/np.sqrt(2)
def extract(U):
    v=np.array([(0.5j*np.trace(p@U)).real for p in pauli])
    sn=norm(v)
    assert sn>1e-8
    assert norm(U-(U.trace().real/2*np.eye(2)-1j*np.tensordot(v,pauli,1)))<1e-9
    return v/sn,sn
def flip(U,p):
    proj=(np.eye(2)+p)/2
    return np.trace((np.eye(2)-proj)@U@proj@U.conj().T).real
print("profile w k2 nA dot angle_deg flipB-A local_diff overlap_U relative_axis_error")
for profile in ('P3','P4'):
    for width in (1,np.log(3)/2):
        for k2 in (5,8):
            left,right=run(profile,width,k2)[3:]
            assert norm(right-W@left@W)<1e-9
            a,b=[polar(mat)[0] for mat in (left,right)]
            n,sn=extract(a)
            m,sm=extract(b)
            error=norm(m-(2*axis.dot(n)*axis-n))
            dot=n@m
            diff=flip(b,X)-flip(a,X)
            overlap=np.trace(a.conj().T@b).real/2
            assert error<1e-9 and abs(sn-sm)<1e-9
            assert abs(diff-sn**2*(n[0]**2-n[1]**2))<1e-9
            assert abs(overlap-(1-sn**2*(1-dot)))<1e-9
            assert abs(flip(b,W)-flip(a,W))<1e-9
            print(profile,round(width,5),k2,n.round(6),round(dot,7),round(np.degrees(np.arccos(dot)),4),round(diff,7),round(flip(b,W)-flip(a,W),9),round(overlap,7),error)
