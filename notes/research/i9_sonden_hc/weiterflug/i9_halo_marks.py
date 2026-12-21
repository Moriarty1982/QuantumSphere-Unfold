"""Run from root: python -B notes/research/i9_sonden_hc/weiterflug/i9_halo_marks.py"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import K,L,G,D,I,s,left
 from i9_halo_frame import Q,T,B
R=s.Matrix([-1,1])/s.sqrt(2); V=s.Matrix([1,1])/s.sqrt(2)
Y=K*R.row_join(V)
assert Q.rank()==12 and Q==Q.T==Q*Q and Q*Y==s.zeros(16,2)
assert all(h*Q==Q*h for h in [D,T,B])
def wall(i):return L*left(i)*G
U,W=wall(1),wall(2)
a,b=(U+W)/s.sqrt(2),(U-W)/s.sqrt(2)
for k,h in [('forward',lambda o:Q*o*Y),('adjoint',lambda o:Q*o.T*Y)]:
 x,y=h(a),h(b)
 print(k,'AA BB AB',x.T*x,y.T*y,x.T*y)
print('frequency',Y.T*L.T*Q*L*Y,'gradient',Y.T*G.T*Q*G*Y)
for h in [a,b]:
 print('comm B',B*h==-h*B,'square',h*h*Y==3*Y/4)
 print('blocks',Y.T*h.T*Q*h*Y,Y.T*h.T*(I-Q)*h*Y)
for h in [a,b]:
 Z=Y.row_join(h*Y)
 print('closure',Z.rank(),*[Z.row_join(m*Z).rank() for m in (G,L,h)])
print('cross for general wall', (Q*U*Y).T*Q*W*Y)
for col in range(2):
 print('halo axes',s.Matrix.hstack(*[Q*wall(i)*Y[:,col] for i in range(1,8)]).rank())
print('T on halo cross',(a*Y).T*Q*T*Q*b*Y)
print('D on halo cross',(a*Y).T*Q*D*Q*b*Y)
Z=Y.row_join(T*Y)
assert (I-Q).rank()==Z.rank()==4 and Q*Z==s.zeros(16,4)
for h in [a,b]:
 print('active halo rank',(Q*h*Z).rank(),'active T',s.simplify((Q*h*Z).T*Q*h*Z))
print('active cross',(Q*a*Z).T*Q*b*Z)
from i9_halo_frame import f
l=L*f
for x,y in [(a*f,b*l),(b*f,a*l),(a*f,a*l),(b*f,b*l)]:
 print('direct wall halo',(x.T*Q*x)[0],(y.T*Q*y)[0],(x.T*Q*y)[0])
assert Q*a*f==Q*b*l and Q*b*f==-Q*a*l
print('raw wall differences',a*f==b*l,b*f==-a*l)
assert (Q*a*Y).T*Q*b*Y==s.zeros(2)
assert (Q*a*Y).T*Q*a*Y==s.diag(s.Rational(9,4),s.Rational(45,28))
assert (Q*b*Y).T*Q*b*Y==s.diag(s.Rational(45,28),s.Rational(9,4))
for h in [a,b]:
 M=Y.row_join(h*Y)
 assert all(M.row_join(op*M).rank()==4 for op in [L,G,h])
 assert (Q*h*Z).rank()==4
 assert Q*h.T*Y==Q*h*Y/3 or Q*h.T*Y==-Q*h*Y/3
print('direct full inner', (a*f).dot(b*l),(b*f).dot(a*l))
print('pair gram signs', (Q*a*f).dot(Q*b*f))
print('PASS')
# One H512 segment before contact, actual full noncore contribution retained.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
d=np.array(D.diagonal(),float).ravel()
g=np.array(T,float)/np.sqrt(15)
g0=g*(d[:,None]==d)
def transport(e):
 def rhs(t,y):
  p=np.exp(1j*d/(8*t*t))
  h=p.conj()[:,None]*g*p
  return (np.array([h,-h])@y.reshape(2,16,16)).ravel()
 times=[.25,.5,1.,2.]
 init=np.array([expm(sign*e*g0) for sign in [1,-1]],complex)
 sol=solve_ivp(rhs,(e,2),init.ravel(),method='DOP853',rtol=2e-10,atol=2e-12,t_eval=times)
 assert sol.success
 for t,y in zip(times,sol.y.T):
  a,b=np.exp(1j*d/(8*t*t))[:,None]*y.reshape(2,16,16)
  assert max(np.linalg.norm(u.conj().T@u-np.eye(16)) for u in (a,b))<1e-8
  yield t,a,b
for eps in [.0125,.00625]:
 for t,up,um in transport(eps):
  if t!=1:continue
  for i in [0,1]:
   z=up@np.array(Y[:,i],complex).ravel()
   x,y=[np.array(Q*op,complex)@z for op in [a,b]]
   print('H512 then spatial contact',eps,i,abs(np.vdot(x,y))/np.linalg.norm(x)/np.linalg.norm(y))
print('end')
