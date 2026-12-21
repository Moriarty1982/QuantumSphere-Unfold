"""Local exploration at 32a6bf22, run from root: python -B notes/research/i9_sonden_hc/weiterflug/i9_wall_c3.py"""
import sys,contextlib,io
sys.path.insert(0,"notes/research/i9_sonden_hc")
with contextlib.redirect_stdout(io.StringIO()):
 from i9_quaternion import orbit as E,W,K,L,left,G,D,s
 from i9_halo_frame import V,I,Z
U=-Z+(I+s.sqrt(3)*L)*(I-Z)/2
assert U**3==-I and U*V==(V+s.sqrt(3)*W)/2
assert U*W==(W-s.sqrt(3)*V)/2
assert ((I-E*E.T)*U*E).rank()==2
a,b=[K.T*L*(left(1)+j*left(2))*G/s.sqrt(2) for j in (1,-1)]
def avg(a,b):
 f=a.T*b
 return (f+D*f*D)/2
F=avg(a,b)
M=E.T*avg(a,a)*E
C=E.T*F*E
N=s.diag(s.sqrt(8),s.sqrt(8),s.sqrt(56),s.sqrt(56))
J=N*C*N
v,w=E.T*V,E.T*W
R=s.Matrix([[0,1],[-1,0]])
assert v.T*v==s.eye(2)/7 and w.T*J*v==R/s.sqrt(7)
assert M==s.diag(7,7,1,1)/56
c,h=s.symbols('c h',real=True)
for B,k in [(I,1),(E*E.T,7)]:
 O=B*(c*V+h*W)
 Y=B*(c*V-h*W)
 m=(h**2+c**2/k**2)/8
 for A in [a,b]:
  assert s.simplify(O.T*avg(A,A)*O-m*s.eye(2))==s.zeros(2)
  assert s.simplify(Y.T*avg(A,A)*Y-m*s.eye(2))==s.zeros(2)
  assert s.simplify(O.T*avg(A,A)*Y-(c**2/k**2-h**2)*s.eye(2)/8)==s.zeros(2)
 assert s.simplify(O.T*F*O)==s.zeros(2)
 assert s.simplify(O.T*F*Y-c*h*R/(4*k))==s.zeros(2)
 print('k',k,'same transport opposite walls 0; opposite transport same wall',s.factor(((c**2/k**2-h**2)/(8*m)).subs({c:s.S.Half,h:s.sqrt(3)/2})))
for alpha in [s.pi/12,5*s.pi/12]:
 z=s.tan(alpha)/s.sqrt(7)
 print('raw degrees',alpha*180/s.pi,'weighted',float(s.atan(z)*180/s.pi),'aligned overlap',float(2*z/(1+z**2)))
print('PASS')
for A in [a,b]:
 for B,k in [(I,1),(E*E.T,7)]:
  F0=B*avg(A,A)*B
  for x,y,r in [(V,U*V,1/s.sqrt(1+3*k*k)),(W,U*W,k/s.sqrt(k*k+3))]:
   q=(x.T*F0*x)[0]*(y.T*F0*y)[0]
   assert s.simplify(x.T*F0*y-r*s.sqrt(q)*s.eye(2))==s.zeros(2)
   print('single relative step k',k,'from','V' if x==V else 'W',r)
print('All checks passed')
