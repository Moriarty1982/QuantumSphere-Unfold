import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_pair_time import *
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
d=np.array(D.diagonal(),float).ravel()
g=np.array(T,float)/np.sqrt(15)
g0=g*(d[:,None]==d)
q=np.linalg.qr(np.array(A,float))[0]
v=np.array(m,float).ravel();v/=np.linalg.norm(v)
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
J=np.array(L,float)
p=np.array(f,float).ravel()
r=J@p
assert np.allclose(r,np.array(l,float).ravel())
P=np.array(Proj,float)
assert np.allclose(P@p,p) and np.allclose(P@r,r)
def compare(x,y):
 return np.vdot(x,y)/(np.linalg.norm(x)*np.linalg.norm(y))
K0=I[:,[0,8]]
H0=K0*K0.T
A0=K0.T*T/s.sqrt(15)
assert Q*Q==Q==Q.T and Q*K0==s.zeros(16,2)
assert all(Q*h==h*Q for h in [T,D,B])
assert Q*l==l and f.dot(Q*f)==s.Rational(5,7)
assert A0*l==s.zeros(2,1) and A0*f!=s.zeros(2,1)
print('direct contact f,l',A0*f,A0*l)
assert A0*(I-H0)*A0.T==14*s.eye(2)/15
for sign in [1,-1]:
 port=(I+sign*B)/2
 assert A0*port*l==s.zeros(2,1)
 print('port',sign,A0*port*f,A0*port*l)
assert (A0*(I+B)*(I-H0)).T*A0*(I-B)*(I-H0)==s.zeros(16)
print('core self',A0*K0,'shell leakage norm squared 14/15')
assert ((I-H0)*T*K0).T*((I-H0)*T*K0)==14*s.eye(2)
core=np.array(K0.T,float)
for eps in [.0125,.00625,.003125]:
 for t,a,b in transport(eps):
  x=core@b.conj().T@p; y=core@a.conj().T@r
  assert np.linalg.norm(y)<1e-10 and np.linalg.norm(x)**2<=2/7+1e-10
  print(eps,t,'center probabilities',np.linalg.norm(x)**2,np.linalg.norm(y)**2)
  if t==1:
   print('core retention squared',np.linalg.svd(core@a@core.T,compute_uv=False)**2)
   print('back arm same f instead of Lf',abs(compare(x,core@a.conj().T@p)))
print('PASS')
assert H0*L==L*H0 and L*Q!=Q*L
assert H0*T*Q==s.zeros(16) and l.T*Q==l.T
print('J restricted to core',K0.T*L*K0)
assert (K0.T*L*K0).T==-(K0.T*L*K0)
assert (A0*f).dot(K0.T*L*K0*A0*f)==0
for t,a,b in transport(.00625):
 if t==1:
  x=core@b.conj().T@p
  for side in [a,b]:
   y=core@J@side.conj().T@J.T@r
   print('mirrored generator, side',('plus' if side is a else 'minus'),'core weight, overlap',np.linalg.norm(y)**2,abs(compare(x,y)))
  assert np.linalg.norm(r@a@core.T)<1e-10
  print('preloaded core to Lf amplitude norm',np.linalg.norm(r@a@core.T))
print('mirror PASS')
