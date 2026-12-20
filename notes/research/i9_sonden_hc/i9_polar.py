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
    return mid,full,opposed,left,right

from scipy.linalg import polar
X=np.array([[0,1],[1,0]])
def angle(U):
    return np.degrees(np.arccos(np.clip(np.trace(U).real/2,-1,1)))
def comm(A,B):
    return norm(A@B-B@A)
print("profile width k2 path eigenphase_deg log_sigma comm_X_U comm_X_H comm_U_H comm_midaxis_U comm_midaxis_H")
for profile in ('P3','P4'):
    for width in (1,np.log(3)/2):
        for k2 in (5,8):
            maps=run(profile,width,k2)
            for path,T in zip(('mid','full','twist','left','right'),maps):
                U,H=polar(T)
                assert norm(U@H-T)<1e-10 and norm(U.conj().T@U-I)<1e-10
                assert abs(np.linalg.det(T)-1)<1e-8
                assert norm(U-(T+np.linalg.inv(T).conj().T)/sum(svdvals(T)))<1e-8
                B=S(np.pi/4)@X@S(-np.pi/4)
                row=[angle(U),np.log(svdvals(T)[0]),comm(X,U),comm(X,H),comm(U,H),comm(B,U),comm(B,H)]
                print(profile,round(width,5),k2,path,*[round(x,7) for x in row])
            L,R=[polar(A)[0] for A in maps[3:]]
            print("relative after separate projection",angle(R.conj().T@L))
# Check the HC representation on the actual H561 sector U.
def product(x,y):
    if len(x)==1:
        return x*y
    def bar(v):
        return np.r_[v[0],-v[1:]]
    a,b=np.split(x,2)
    c,d=np.split(y,2)
    return np.r_[product(a,c)-product(bar(d),b), product(d,a)+product(b,bar(c))]
E=np.eye(16)
L=np.array([[product(a,b) for b in E] for a in E]).transpose(0,2,1)
R8=np.array([product(a,E[8]) for a in E]).T
G=-L[8]/2-R8
JB=L[8]@np.diag([1]*8+[-1]*8)
Jm=1j*L[8]
for pair in ((2,1),(2,2)):
    kap=np.linalg.norm(pair)
    W=L[8]@(pair[0]*L[1]+pair[1]*L[2])@G
    M=Jm+W
    Q=E-np.linalg.matrix_power((M@M-(1-kap**2/4)*E)/kap**2,16)
    assert abs(Q.trace()-12)<1e-8
    print("HC checks",pair,comm(JB,Q),norm((JB@Jm+Jm@JB)@Q),norm((JB@W+W@JB)@Q))
# Equal HC input, conditional U/U dagger as a comparison only.
p=np.array([1.,1.])/np.sqrt(2)
m=np.array([1.,-1.])/np.sqrt(2)
for profile in ('P3','P4'):
    for width in (1,np.log(3)/2):
        for k2 in (5,8):
            left,right=run(profile,width,k2)[3:]
            ul,ur=polar(left)[0],polar(right)[0]
            print("arms",profile,width,k2,"phases",angle(ul),angle(ur),"HC flip",abs(m@ul@p)**2,abs(m@ur@p)**2)
