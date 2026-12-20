"""I9: relative wall maps, H561 D1. Spatial propagation, no detector dynamics assumed."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, norm, svdvals
from scipy.special import erf

I = np.eye(2,dtype=complex)
def S(angle):
    return np.diag(np.exp(np.array([-1j,1j])*angle/2))

def run(profile,width,k2):
    h=np.sqrt(k2)/2
    M=np.array([[1,h],[-h,-1]])
    delta=np.pi/2
    length=width*(18 if profile=='P3' else 6.6)
    def transfer(start,end,sign=1,rotating=False):
        def rhs(x,y):
            z=x/width
            if profile=='P3':
                step,rate=np.tanh(z),1/np.cosh(z)**2
            else:
                step,rate=erf(z),2*np.exp(-z*z)/np.sqrt(np.pi)
            angle=sign*delta*(1+step)/2
            if rotating:
                G=M+np.diag([1j,-1j])*sign*delta*rate/(4*width)
            else:
                G=S(angle)@M@S(-angle)
            return (G@y.reshape(2,2)).ravel()
        sol=solve_ivp(rhs,(start,end),I.ravel(),method='DOP853',rtol=3e-13,atol=2e-15)
        assert sol.success
        return sol.y[:,-1].reshape(2,2)

    F=expm(-length*M)
    free_right=S(delta)@F@S(-delta)
    left=transfer(-length,0)@F
    right=transfer(length,0)@np.linalg.inv(free_right)
    mid=np.linalg.solve(right,left)
    forward=S(delta)@F@transfer(-length,length,rotating=True)@F
    backward=np.linalg.inv(F)@transfer(length,-length)@np.linalg.inv(free_right)
    full=np.linalg.solve(backward,forward)
    mirror=S(-delta)@F@transfer(-length,length,-1,True)@F
    opposed=np.linalg.solve(mirror,forward)
    error=max(norm(mid-forward),norm(full-forward@forward),norm(mirror-forward.conj()))
    assert error<1e-8
    print(profile,round(width,6),k2,'max identity error %.3g'%error)
    for label,U in [('mid',mid),('full',full),('opposite twist',opposed)]:
        assert abs(np.linalg.det(U)-1)<1e-8
        print(label,'singular values',svdvals(U),'unitarity residual %.8g'%norm(U.conj().T@U-I))
for profile in ('P3','P4'):
    for width in (1,np.log(3)/2):
        for k2 in (5,8):
            run(profile,width,k2)
