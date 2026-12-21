import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import a,b,K,L,G,D,I,s,left
 from i9_halo_frame import f,Q,T,B
l=L*f
R=s.Matrix([-1,1])/s.sqrt(2)
V=s.Matrix([1,1])/s.sqrt(2)
A=K.T*T/s.sqrt(15)
print('direct',A*f,A*l)
for h in [a,b]:
 print('wall',h*f,h*l,'R,V',R.dot(h*l),V.dot(h*l))
for j in range(1,8):
 print(j,K.T*L*left(j)*G*l)
print('D',D*l==-l,'G core',K.T*G*l)
assert A*l==s.zeros(2,1) and Q*l==l
assert A*f==2*R/s.sqrt(15)
assert a*l==R/s.sqrt(8) and b*l==-V/s.sqrt(8)
assert K.T*L*l==K.T*G*l==s.zeros(2,1)
assert a*f==-V/s.sqrt(8) and b*f==-R/s.sqrt(8)
c,h=s.symbols('c h',real=True)
assert s.simplify(K.T*L*(c*left(1)+h*left(2))*G*l-s.Matrix([-c,h])/s.sqrt(8))==s.zeros(2,1)
assert all(K.T*L*left(j)*G*l==s.zeros(2,1) for j in range(3,8))
assert K.T*B*K*R==-R and K.T*B*K*V==V
print('HC branches',a*(I+B)*l/2,a*(I-B)*l/2,b*(I+B)*l/2,b*(I-B)*l/2)
print('exact PASS')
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
  z=up.conj().T@np.array(l,float).ravel()
  ref=np.array(K.T,float)@um.conj().T@np.array(f,float).ravel()
  print('eps',eps,'actual direct core R fraction',abs(np.array(R.T,float)@ref)**2/np.linalg.norm(ref)**2)
  for wall in [a,b]:
   for u in [R,V]:
    row=np.array(u.T*wall,float).ravel()
    parts=[row[d==j]@z[d==j] for j in [1,-1]]
    print('wall',wall==a,'R',u==R,'D amplitudes',np.round(parts,8),'mean square',np.linalg.norm(parts)**2)
for O in [a,b]:
 assert O*B==-K.T*B*K*O
 assert V.T*O*(I+B)==R.T*O*(I-B)==s.zeros(1,16)
assert s.simplify((a*l).dot(a*l))==s.Rational(1,8)
assert a*l==-b*f
assert a*l+b*l==s.Matrix([-s.S.Half,0])
print('all inputs: HC+ maps to R, HC- to V. PASS')
