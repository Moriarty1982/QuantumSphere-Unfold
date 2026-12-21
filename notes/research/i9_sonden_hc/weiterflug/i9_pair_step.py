"""I9 local exploration at 32a6bf22. Run python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_step.py from repo root."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import V,W,K,L,I,Z,U,D,s,a,b,avg
k=s.kronecker_product
E=V.row_join(W)
u=E.T*U*E
assert U*E==E*u and u**3==-s.eye(4)
pair=k(u,u)
assert pair**3==s.eye(16)
assert s.simplify(k(V,V).T*k(U*V,U*V))==s.eye(4)/4
for A in [a,b]:
 assert E.T*avg(A,A)*E==s.eye(4)/8
# Singular phase, then actual contact, for each real HC column.
c,h=s.symbols('c h',real=True)
for j in [0,1]:
 for A in [a,b]:
  H=A*(c*I+s.I*h*D)
  x=H*V[:,j];y=H*W[:,j];z=H*U*V[:,j]
  assert (x.H*y)[0].expand()==0
  assert s.simplify(x.H*x-y.H*y)==s.zeros(1)
  assert s.simplify(z.H*z-x.H*x)==s.zeros(1)
  assert s.simplify(x.H*z-x.H*x/2)==s.zeros(1)
print('Both walls and both HC columns: single overlap 1/2 at nonzero contact; product 1/4.')
# Arbitrary complex single mode with helicity bias m, opposite rotation in second arm.
m=s.symbols('m',real=True)
r=(1+s.I*s.sqrt(3)*m)/2
assert s.expand(r*s.conjugate(r))==(1+3*m*m)/4
print('opposite-arm product 1/2 requires m =',s.solve(r*s.conjugate(r)-s.S.Half,m))
# A single collective lift of order six. Two choices, both swap invariant.
p=s.eye(4)[:,0]
swap=s.eye(4)[:,[0,2,1,3]]
q=k(s.Matrix([1,1]),s.Matrix([1,1]))/2
for name,t in [('product',q),('entangled',s.Matrix([1,0,0,s.sqrt(3)])/2)]:
 v=(2*t-p)/s.sqrt(3)
 P=p*p.T+v*v.T
 H=P/2+s.sqrt(3)*(v*p.T-p*v.T)/2-(s.eye(4)-P)
 assert H.T*H==s.eye(4) and H**3==-s.eye(4) and H*swap==swap*H
 assert H*p==t and H**2*p==t-p and p.dot(t)==s.S.Half
 print(name,'amplitude matrix determinants on orbit',*[s.factor((H**i*p).reshape(2,2).det()) for i in range(3)])
assert (q-p).reshape(2,2).det()==-s.S.Half
print('PASS')

# Additional I9 test. Local mode basis (V_j,W_j), core basis (e0,e8).
# The vectorization below imposes an input-output identification.
Z2=s.diag(1,-1)
for j,A in [(0,b),(1,a)]:
 E2=V[:,j].row_join(W[:,j])
 O=2*A*E2
 assert O.T*O==s.eye(2) and O.T==O
 assert A*D*E2==s.zeros(2)
 assert s.simplify(O-(-1)**j*s.Matrix([[1,-(-1)**j],[-(-1)**j,-1]])/s.sqrt(2))==s.zeros(2)
 target=s.Matrix([1,(-1)**j])/s.sqrt(2)
 t=k(target,target)
 third=t-p
 assert third.reshape(2,2)==(-1)**(j+1)*O/s.sqrt(2)
 assert third.reshape(2,2)*third.reshape(2,2).H==s.eye(2)/2
 assert (k(O,O)*p).reshape(2,2).det()==0
 # Coherent vectorization of normalized contact; find phase for product endpoint.
 z=s.symbols('z')
 assert s.factor((p+z*third).reshape(2,2).det())==s.factor(z*(1-z)/2)
 # Rotation of output basis alone keeps contact intensities, changes endpoints.
 assert (p.reshape(2,2)+s.Matrix([[1,-1],[1,1]])*third.reshape(2,2)/s.sqrt(2)).det().equals(0) is False
 print('bright HC',j,'O=',O,'third=',third.T,'product at relative phase +1')
print('Wall vectorization PASS')
