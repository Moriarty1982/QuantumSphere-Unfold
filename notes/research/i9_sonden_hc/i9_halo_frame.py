"""I9: compare the specific leaked plane with H512 and H561. Common basis as in i9_spinlift."""
from hc_halo import I,K,T,D,B,P,Q,s,closure
C=s.diag(*([1]*8+[-1]*8))
L=B*C
Z=K*K.T
G=L*(I-4*Z)/2
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
W=L*V
PW=W*W.T
assert Q*W==W and W.T*W==s.eye(2)
print('dark HC ranks', (P*Q).rank(),((I-P)*Q).rank(),'selected by HC within W',(P*W).rank(),((I-P)*W).rank())
print('leak out of W ranks T,D,B,G',*[((I-PW)*g*W).rank() for g in (T,D,B,G)])
print('H512 closure dimension',closure(W,[T,D]).cols)
assert G*W==-V/2 and L*W==-V
# k830 H561: wall term L L_n G. Use exact signed basis product.
def prod(i,j,n=16):
    if n==1: return 1
    m=n//2
    if i<m and j<m: return prod(i,j,m)
    if i<m: return prod(j-m,i,m)
    if j<m: return (1 if j==0 else -1)*prod(i-m,j,m)
    return (-1 if j==m else 1)*prod(j-m,i-m,m)
def left(i):
    return s.Matrix.hstack(*[prod(i,j)*I[:,i^j] for j in range(16)])
assert left(8)==L
for n in [1,2,3]:
    F=L*left(n)*G
    print('H561 axis',n,'core contact rank', (K.T*F*W).rank())
# Frame projection on retained B light pair, zero energy on vacuum.
EE=(I+C)/2
assert V.T*EE*V==s.eye(2)/2
print('E restriction',V.T*EE*V)
print('E vs B normalized surviving',f.dot(EE*f),f.dot((I-EE)*f))
beta=s.Float('0.549405640974529')
print('M fractions',1/(1+beta**2),beta**2/(1+beta**2))
print('trace all dark',s.simplify(V.T*((I-Z)/2-s.sqrt(3)*L/2)*(I-Q)*((I-Z)/2+s.sqrt(3)*L/2)*V))
# H561 Pparts at omega=0, |k|=1. Compare wall split with H512.
for sign in [1,-1]:
    N=(left(1)+sign*left(2))/s.sqrt(2)
    F=L*N*G
    PR=(F**2+I/4)**16
    assert PR**2==PR and PR.rank()==4
    print('H561 axis 1 sign',sign,'2: rank contact', (K.T*F*W).rank(),'PR=core+W',PR==Z+PW,'PR W rank',(PR*W).rank())
a,b=s.symbols('a b',real=True)
F=L*(a*left(1)+b*left(2))*G
print('contact general',K.T*F*W,'det',s.factor((K.T*F*W).det()))
assert all(K.T*L*left(i)*G*W==s.zeros(2) for i in range(3,8))
assert W[:8,:].rank()==2
print('rank of W projected on first 8',W[:8,:].rank())
