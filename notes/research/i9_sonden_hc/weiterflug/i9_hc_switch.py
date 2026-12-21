"""I9: HC switch and branch-independent propagation to both detectors."""
from i9_full_detector import *
from math import pi
from i9_halo_frame import Z
# HC action and H512 generator
assert B*D==-D*B and D*K==s.zeros(16,2)
assert (L*G-G*L)==s.zeros(16)
for j in [1,-1]:
    P=(I+j*B)/2
    assert P*P==P and P*D*P==s.zeros(16)
    print('HC sign, ranks (other port) D P, T P, G P',j,*[((I-P)*H*P).rank() for H in (D,T,G)])
    for h in [A,C]:
        assert B*h==-h*B and P*h*P==s.zeros(16)
        assert ((I-P)*h*P).rank()==8
    print('H561 off-diagonal rank for both wall contacts',8)
assert T.T==-T and D.T==D and G.T==-G
m=s.symbols('m',real=True)
V0,W0=[s.Matrix.hstack(*((I+sign*B)/2).columnspace()) for sign in [1,-1]]
Dblock=s.factor((W0.T*(s.I*T+m*D)*V0).det(method='domain-ge'))
print('HC cross-block determinant in unnormalized bases',Dblock)
assert s.simplify(Dblock-s.I*(m-8*s.I)*(m*m-2*s.I*m-8)**3/256)==0
assert s.expand(Dblock*Dblock.conjugate()-(m*m+64)*((m*m-8)**2+4*m*m)**3/65536)==0
# At midpoint of a 90 degree wall, in physical field coordinates.
# The difference of the spatial alternatives A-C, prior to rotations,
# is invertible. Even one selected input port has no dark vector.
assert (A-C).rank()==16
assert B*G==-G*B
for Hwall in [A,C]:
    M=s.I*L+s.sqrt(8)*Hwall
    assert M.rank()==16 and M.H!=-M
    assert M*B==-B*M
print('two H561 directions: difference rank 16; no kernel after common frame rotation')
# Earlier ordered H561 output: opposite spatial contacts a,b after the two H571 alternatives.
F=f
ell=L*f
pair=(F*ell.T+ell*F.T)/s.sqrt(2)
step=-Z+(I+s.sqrt(3)*L)*(I-Z)/2
assert step.T*step==I
pair1=-step*pair*step.T
assert D*pair+pair*D==s.zeros(16) and D*pair1+pair1*D!=s.zeros(16)
def contact(x):
    return s.simplify(8*K.T*A*x*C.T*K)
def dot(x,y):
    return s.simplify(s.trace(x.H*y))
m0,m1=[contact(o) for o in (pair,pair1)]
print('normalized ordered contact',m0,m1)
assert dot(m0,m0)==dot(m1,m1)==1 and dot(m0,m1)==s.S.Half
for z in [m0,m1]:
    assert z*z.H==z.H*z==s.eye(2)/2
rot=s.Matrix([[s.sqrt(3),-1],[1,s.sqrt(3)]])/2
assert rot*m0*rot.T==m1 and rot**2*m0==m1
print('Both one-arm reductions I/2. Equivalent real decompositions 30+30 and 60+0 degrees.')
core=K.T*B*K
cp=[(s.eye(2)+j*core)/2 for j in [1,-1]]
for i in cp:
 for j in cp:
    x,y=[i*M*j.T for M in [m0,m1]]
    print('at t=0 HC weights and cross',dot(x,x),dot(y,y),dot(x,y))
def display(U,V,marks,label):
    full=[U@array(K)@array(o)@array(K).T@V.T for o in marks]
    assert np.allclose(gram(*full),[1,1,.5],atol=1e-8,rtol=0)
    total=0j
    print(label,'full',np.round(gram(*full),8))
    for j,P in enumerate(ports):
        for k,N in enumerate(ports):
            z=gram(*[P@o@N.T for o in full])
            print('+-'[j]+'+-'[k],np.round(z,7),'conditional abs',round(abs(coh(z)),7) if min(z[:2].real)>1e-12 else 'undefined')
            total+=z[-1]
    assert abs(total-.5)<1e-8
if __name__=='__main__':
    for t,up,um in halves(.003125,[1.]):
        display(up,um,[m0,m1],'p vs Hp after H561')
        print('compressed right HC+',np.round(adj(up@array(K))@ports[0]@up@array(K),7))
        print('compressed left HC+',np.round(adj(um@array(K))@ports[0]@um@array(K),7))
        R=s.Matrix([-1,1])/s.sqrt(2)
        V=s.Matrix([1,1])/s.sqrt(2)
        pointers=[s.cos(s.pi/8)*V+j*s.sin(s.pi/8)*R for j in (1,-1)]
        display(up,um,[z*z.T for z in pointers],'product model A, encoded V,R')
    print('PASS')
