"""Normal sphere only. Radians, vector holonomy. Run python transport.py."""
from math import pi, acos, atan, atan2, cos, sin, sqrt, exp, remainder
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from qiskit.quantum_info import DensityMatrix,Statevector

iso=acos(1/sqrt(3))
goal=.0395773
tau=2*pi
def frame(t,a):
    c,s=cos(t),sin(t)
    return np.array([[c*cos(a),-sin(a),s*cos(a)],
                     [c*sin(a), cos(a),s*sin(a)],[-s,0,c]])

def along(t,L):
    # v' = -(v dot n') n in ambient R3
    def rhs(a,v):
        f=frame(t,a)
        return -sin(t)*(v@f[:,1])*f[:,2]
    sol=solve_ivp(rhs,[0,L],frame(t,0)[:,0],method='DOP853',rtol=2e-13,atol=2e-14)
    assert sol.success
    u,v,w=frame(t,L).T@sol.y[:,-1]
    assert abs(w)<1e-10
    return atan2(v,u)

def difference(p):
    def projector(a):
        return DensityMatrix(Statevector([cos(a),sin(a)])).data
    a=pi/2-6*p
    delta=projector(a)-projector(-a)
    assert np.allclose(delta,sin(12*p)*np.array([[0,1],[1,0]]),atol=1e-13)
    return delta[0,1].real

print('target rad, X',goal,difference(goal))
for name,b in [('register',.5494056410),('k4',2/(4-atan(3/sqrt(2))/pi))]:
    t=acos(exp(-b))
    x=t-iso
    A,B=frame(iso,pi/4),frame(t,pi/4)
    minimal=B@A.T
    assert abs(Rotation.from_matrix(minimal).magnitude()-x)<1e-12
    for p in (0,goal,-goal):
        R=Rotation.from_rotvec(p*B[:,2]).as_matrix()@minimal
        assert np.allclose(R@A[:,2],B[:,2])
        M=B.T@R@A
        assert abs(atan2(M[1,0],M[0,0])-p)<1e-13
    print(name,'tilt',x,'same endpoint twists',0,goal,-goal)
    for turns in (1/3,1,4):
        L=tau*turns
        small=2*L*sin(x/2)**2
        absolute=L*(1-cos(t))
        strip=L*(cos(iso)-cos(t))
        # wedge closed via pole, strip via meridians, zero meridian spin
        for sign in (-1,1):
            outer=along(t,sign*L)
            inner=along(iso,sign*L)
            cap=along(x,sign*L)
            for err in (outer+sign*L-sign*absolute,outer-inner-sign*strip,cap+sign*L-sign*small):
                assert abs(remainder(err,tau))<1e-10
        print('turns',turns,'cap, absolute mod 2pi, strip, X(strip)',small,remainder(absolute,tau),strip,difference(strip))
    print('strip turns required (inverse)',goal/(tau*(cos(iso)-cos(t))))
print('ODE and projector checks passed')
