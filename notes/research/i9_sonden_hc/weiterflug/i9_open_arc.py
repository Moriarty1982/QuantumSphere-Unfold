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
 return abs(np.vdot(x,y))/(np.linalg.norm(x)*np.linalg.norm(y))
def report(tag,x,y):
 print(tag,np.round([compare(x,y),compare(x,J@y),compare(P@x,P@y),compare(P@x,J@P@y),abs(np.vdot(r,x))**2,abs(np.vdot(p,y))**2],9))
print('common, J aligned, contact, contact J, right and left matched probabilities')
for eps in [.0125,.00625,.003125]:
 for t,a,b in transport(eps):
  S0=a@b.conj().T
  x=S0@p
  y=S0.conj().T@r
  report((eps,t),x,y)
  if t==1:
   report('same time',x,S0@r)
   report('mirror J',x,J@S0@J.T@r)
   report('conjugate reverse',x,S0.T@r)
   for name,h in [('C16',C),('B',B),('L',L)]:
    O=np.array(h,float)
    report(name+' K reverse',x,O@S0.T@O.T@r)
   assert abs(compare(x,S0@r))<1e-8
   assert abs(compare(x,J@J@S0@J.T@r)-1)<1e-8
   assert abs(np.vdot(r,x)-np.vdot(p,y).conjugate())<1e-8
   near=compare(P@x,P@S0.T@r)
   assert .5012<near<.5015
   # Two labelled arms, conditioning on zero total D at the centre.
   z=np.outer(b.conj().T@p,a.conj().T@r)*(d[:,None]+d==0)
   z/=np.linalg.norm(z)
   out=a@z@b.T
   print('neutral postselection swap, matched joint probability',np.vdot(out,out.T),abs(r@out@p)**2)
   print('input neutral weight at center',sum(np.linalg.norm((b.conj().T@p)[d==k])**2*np.linalg.norm((a.conj().T@r)[d==-k])**2 for k in [-1,0,1]))
   for phase in [np.pi/2,np.pi]:
    S1=(a*np.exp(1j*phase*d))@b.conj().T
    report(('phase',phase),S1@p,S1.conj().T@r)
