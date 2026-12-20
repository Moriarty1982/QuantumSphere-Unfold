"""Compare H571 phase step on H512 with relative, mirrored H275 ports."""
from hc_halo import I,K,T,D,B,P,s
C=s.diag(*([1]*8+[-1]*8))
L=B*C
Z=K*K.T
Q=I-Z
R=L*(Z-Q)
G=-L/2-R
assert G*Z==-3*L*Z/2 and G*Q==L*Q/2 and L**2==-I
U=-Z+(I+s.sqrt(3)*L)*Q/2 # exp(2 pi G/3)
psi=-U
assert U**3==-I and psi**3==I
X=s.Matrix([[0,1],[1,0]])
S=s.Matrix([[1,s.sqrt(3)],[s.sqrt(3),-1]])/2
rel=S.T*X*S*X
print('relative at r=1/2',rel,'kernel',K.T*U*K)
for i in range(1,8):
    E=I[:,[i,i+8]]
    assert U*E==E*rel
    F=s.sqrt(2)*(P*I[:,i]).row_join((I-P)*I[:,i])
    assert U*F==F*rel
print('all 7 shell pairs: match in HC basis')
# Induced rotation of (x^2-y^2, 2xy)
x,y=s.symbols('x y',real=True)
def bil(v): return s.Matrix([v[0]**2-v[1]**2,2*v[0]*v[1]])
v=s.Matrix([x,y])
assert s.simplify(bil(rel*v)-rel**2*bil(v))==s.zeros(2,1)
print('bilinear',rel**2,'psi on shell',-rel)
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
leak=(I-V*V.T)*U*V
print('light B compression',V.T*U*V,'outside Gram',leak.T*leak)
print('commutator ranks D,T',(U*D-D*U).rank(),(U*T-T*U).rank())
print('intertwiner nullity kernel vs relative',2*(2-(rel+s.eye(2)).rank()))
assert (rel+s.eye(2)).det()!=0
assert leak.T*leak==3*s.eye(2)/4
# Independent H571 Cayley-Dickson basis product.
import numpy as np
from scipy.linalg import expm
def conj(a): return np.r_[a[0],-a[1:]]
def mul(x,y):
    if len(x)==1: return x*y
    a,b=np.split(x,2)
    c,d=np.split(y,2)
    return np.r_[mul(a,c)-mul(conj(d),b),mul(d,a)+mul(b,conj(c))]
basis=np.eye(16)
l8=np.array([mul(basis[8],e) for e in basis]).T
r8=np.array([mul(e,basis[8]) for e in basis]).T
error=np.max(np.abs(expm(2*np.pi*(-l8/2-r8)/3)-np.array(U,float)))
assert error<1e-12
print('H571 numerical check max error',error)
r=s.symbols('r',positive=True)
assert s.solve(1-2*r**2-rel[0,0],r)==[s.S.Half]
print('conditional r=1/2, effective theta',s.acos(s.sqrt(s.S.Half))/2,'transfer eta',s.log(3)/2)
