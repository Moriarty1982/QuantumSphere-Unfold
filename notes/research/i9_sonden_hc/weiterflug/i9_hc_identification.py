"""I9 exploration on 32a6bf22. Run python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_identification.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import V,W,K,L,I,Z,U,D,s,a,b,avg
 from hc_halo import B,P,T
C=s.diag(*([1]*8+[-1]*8))
X=s.Matrix([[0,1],[1,0]])
z=s.diag(1,-1)
e=s.eye(2)
def R(t):return s.Matrix([[s.cos(t),-s.sin(t)],[s.sin(t),s.cos(t)]])
def zero(M):return all(s.simplify(s.expand_trig(x))==0 for x in M)
Bc=K.T*B*K
Cc=K.T*C*K
assert Bc==X and Cc==z and K.T*U*K==-e
for j,A in [(0,b),(1,a)]:
 g=(-1)**j
 E=V[:,j].row_join(W[:,j])
 Bi=E.T*B*E
 Ci=E.T*C*E
 O=2*A*E
 assert Bi==g*z and Ci==-g*X
 assert O.T*O==e and Bc*O==-O*Bi and Cc*O==O*Ci
 J=R(g*s.pi/4)
 assert J.T*J==e and Bc*J==J*Bi and Cc*J==J*Ci
 M=s.Matrix(2,2,s.symbols('m:4',real=True))
 def rank(*eq):return s.Matrix.vstack(*eq).reshape(4*len(eq),1).jacobian(list(M)).rank()
 assert rank(Bc*M-M*Bi)==2 and rank(Bc*M-M*Bi,Cc*M-M*Ci)==3
 assert J.T*O==-X
 assert K.T*D*K==s.zeros(2) and (D*E).rank()==2
 Ui=E.T*U*E
 assert Ui==R(s.pi/3) and U*E==E*Ui
 assert rank(-M-M*Ui)==4
 print('port',j,'J = R',g*45,'aligned contact',J.T*O,'H571 intertwiners 0')
# Vectors represented by coefficient matrices. Choi convention normalized.
bell=-X/s.sqrt(2)
assert bell*bell.H==e/2 and z*bell*z==-bell
p0=e[:,0]*e[:,0].T
assert s.trace(p0*bell)==0 and (p0+bell).det()==-s.S.Half
x,y=s.symbols('x y',real=True)
v=s.Matrix([x,y]);p=v*v.T
assert s.simplify((p+bell).det()-s.sqrt(2)*x*y+s.S.Half)==0
for angle in [s.pi/8,3*s.pi/8]:
 v=R(angle)[:,0];w=z*v
 p=v*v.T;q=w*w.T
 assert zero(q-p-bell)
 assert s.simplify(s.trace(p*q))==s.S.Half
 assert s.simplify((v.dot(w))**2)==s.S.Half
 print('product closure angle',angle,'local squared overlap',s.simplify(v.dot(w)**2))
# HC parity filter versus two resolved HC outputs
k=s.kronecker_product
Pi=(s.eye(4)-k(z,z))/2
h=s.Matrix([1,1])/s.sqrt(2)
assert Pi*k(h,h)==-bell.reshape(4,1)/s.sqrt(2)
assert Pi*k(e[:,0],e[:,0])==s.zeros(4,1)
assert Pi*k(e[:,0],e[:,1])==k(e[:,0],e[:,1])
# Balanced product after coherent parity projection vs independent projections.
assert s.trace((Pi/2)**2)==s.S.Half
assert s.simplify(s.atanh(s.S.Half).rewrite(s.log)-s.log(3)/2)==0
print('PASS')
# A signed collective cycle with the same Bell state and two symmetric products.
p=e0=s.eye(4)[:,0]
q=s.eye(4)[:,3]
u=bell.reshape(4,1)
S=s.eye(4)[:,[0,2,1,3]]
H=q*p.T+u*q.T-p*u.T-(s.eye(4)-p*p.T-q*q.T-u*u.T)
assert H.T*H==s.eye(4) and H*S==S*H and H**3==-s.eye(4)
assert H*p==q and H*q==u and H*u==-p and p.dot(q)==0
print('Counterexample: same Bell state, symmetric signed cycle, overlap 0. PASS')
