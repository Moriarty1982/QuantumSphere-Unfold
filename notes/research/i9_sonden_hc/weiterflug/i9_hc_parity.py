"""I9 local exploration at 32a6bf22. From repository root: python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_parity.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import V,W,K,L,I,Z,U,D,s,a,b,avg
 from hc_halo import B,P,T
k=s.kronecker_product
E=V.row_join(W)
u=E.T*U*E
d=E.T*D*E
b0=E.T*B*E
assert E.T*E==s.eye(4) and U*E==E*u and D*E==E*d and B*E==E*b0
assert b0==s.diag(1,-1,-1,1) and u**3==-s.eye(4)
v1,v2,w1,w2=[s.eye(4)[:,i] for i in range(4)]
f=(v1+v2)/s.sqrt(2)
assert E*f==(I[:,2]+I[:,9])/s.sqrt(2) and d*f==f
e=s.eye(16)
S=s.zeros(16)
for i in range(4):
 for j in range(4): S[4*i+j,4*j+i]=1
sym=(e+S)/2
odd=(e-k(b0,b0))/2
assert odd**2==odd and sym*odd==odd*sym
def bell(x,y):return (k(x,y)+k(y,x))/s.sqrt(2)
light=bell(v1,v2)
rotated=bell(w1,w2)
assert odd*k(f,f)==light/s.sqrt(2)
for sign in [1,-1]:
 g=k(d,s.eye(4))+sign*k(s.eye(4),d)
 assert g*k(f,f)==(1+sign)*k(f,f)
 assert (g*odd-odd*g).rank()>0
def expect(v,A):return s.simplify((v.H*A*v)[0])
for j in [1,-1]:
 F=k(u,u**j)
 H=-F
 assert F**3==e and H**3==-e
 R=(e-H+H**2)/3
 assert R==R.T and R**2==R and H*R==-R and R*odd==odd*R
 assert R*light==(light+j*rotated)/2
 assert expect(light,R)==s.S.Half and expect(light,F)==s.Rational(1,4)
 assert expect(light,H)==-s.Rational(1,4)
 r=bell(v1,w1)
 assert odd*r==r and expect(r,R)==s.Rational(1-j,2)
 print('orientation',j,'weight -1 on HC light Bell and wall Bell',expect(light,R),expect(r,R))
 if j==1:
  print('symmetric odd rank, intersection with -1', (sym*odd).rank(),(sym*odd*R).rank())
  assert (sym*odd*R).rank()==1
  assert R*(light+rotated)==light+rotated and R*(light-rotated)==s.zeros(16,1)
  pure=(light-rotated)/s.sqrt(2)
  assert expect(pure,H)==s.S.Half and expect(r,H)==s.S.Half
  for state in [r,light,pure]:
   for step in range(3):assert (H**step*state).reshape(4,4).rank()==state.reshape(4,4).rank()
  for A in [a,b]:assert E.T*avg(A,A)*E==s.eye(4)/8
x,y=s.symbols('x y',real=True)
v=x*v1+y*v2
assert odd*k(v,v)==s.sqrt(2)*x*y*light
assert s.simplify(2*s.cos(s.pi/8)**2*s.sin(s.pi/8)**2)==s.Rational(1,4)
print('target odd probability 1/4, balanced 1/2')
print('PASS')

# What a common 45 degree core contact actually does on the incoming V pair.
for A in [a,b]:
 x,y=s.symbols('c h',real=True)
 contact=A*(x*I+s.I*y*D)*E
 assert contact[:,:2].rank()==1
 signal=k(contact,contact)*light
 assert signal.reshape(2,2).rank()==1
 assert s.simplify(signal.dot(signal.conjugate()))==x*x*y*y/8
 assert k(contact,contact)*(light+rotated)!=s.zeros(4,1)
 print('same-wall light pair: generic output rank one, squared norm c^2 h^2/8')
# Opposite wall labels for V at zero transport phase are complementary HC filters.
assert V.T*a.T*a*V==s.diag(0,1)/4
assert V.T*b.T*b*V==s.diag(1,0)/4
print('all checks passed')
