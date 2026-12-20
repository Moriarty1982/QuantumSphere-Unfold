"""I9: H349 holonomy and H561 physical transfer. Delta=pi/2 imposed for comparison."""
import sympy as s
import numpy as np
from scipy.linalg import expm, norm
from scipy.integrate import solve_ivp
from scipy.special import erf
d,u,om,h=s.symbols('Delta u omega h',real=True)
Z=s.diag(1,-1)
def S(angle):
    return s.diag(s.exp(-s.I*angle/2),s.exp(s.I*angle/2))
M0=om*Z+h*s.Matrix([[0,1],[-1,0]])
field=s.simplify(u*S(d).diff(d)*S(-d)+S(d)*(M0+s.I*u*Z/2)*S(-d))
assert s.simplify(field-S(d)*M0*S(-d))==s.zeros(2)
print("f generator",field)
print("sharp transfer",s.simplify(S(d)*S(-d)))
print("S(pi/2)^2",s.simplify(S(s.pi/2)**2))
# H561 centred transfer through symmetric interval, calculate both field bases.
D=np.pi/2
def rot(x):
    return np.diag(np.exp(np.array([-1j,1j])*x/2))
def base(a):
    return np.array([[1.,a/2],[-a/2,-1.]])
def check(kind,w,a):
    length=(18 if kind=='P3' else 6.6)*w
    def profile(x):
        r=x/w
        if kind=='P3':
            return D*(1+np.tanh(r))/2,D/(2*w*np.cosh(r)**2)
        return D*(1+erf(r))/2,D*np.exp(-r*r)/(w*np.sqrt(np.pi))
    M=base(a)
    F=expm(-length*M)
    def integrate(direct):
        def rhs(x,y):
            angle,rate=profile(x)
            G=rot(angle)@M@rot(-angle) if direct else M+np.diag([1j,-1j])*rate/2
            return (G@y.reshape(2,2)).ravel()
        sol=solve_ivp(rhs,(-length,length),np.eye(2,dtype=complex).ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
        assert sol.success
        U=sol.y[:,-1].reshape(2,2)
        if direct:
            return rot(D)@F@rot(-D)@U@F
        return rot(D)@F@U@F
    A,B=integrate(True),integrate(False)
    assert norm(A-B)<1e-8 and abs(np.linalg.det(A)-1)<1e-8
    print(kind,round(w,6),round(a*a), 'basis error %.2g'%norm(A-B),'singular values', np.linalg.svd(A,compute_uv=False))
for k in ('P3','P4'):
    for width in (1,np.log(3)/2):
        for kap in (np.sqrt(5),np.sqrt(8)):
            check(k,width,kap)
