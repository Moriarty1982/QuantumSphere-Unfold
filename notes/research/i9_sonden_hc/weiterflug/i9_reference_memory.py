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
# Fixed reference ray requires invariance under both T and D.
for name,u in [('f',f),('Lf',l)]:
 assert u.dot(u)==1 and u.dot(T*u)==0 and (T*u).dot(T*u)==15
 print(name,'Q weight',u.dot(Q*u))
 for sign in [1,-1]:
  H=(I+sign*B)/2
  assert H*H==H and H.T==H and u.dot(H*u)==s.S.Half
  v0=H*u
  assert H*D*v0==s.zeros(16,1) and (D*v0).dot(D*v0)==s.S.Half
  assert (I-H)*D*v0==D*v0
  print(name,sign,'weight',u.dot(v0),'T ray residual squared', (T*v0).dot(T*v0)/v0.dot(v0))
assert B*L==-L*B
for eps in [.0125,.00625,.003125]:
 for t,a,b in transport(eps):
  if t!=1:continue
  S0=a@b.conj().T
  x=S0@p; y=J@S0.conj().T@r
  print('eps',eps)
  for tag,O in [('full',np.eye(16)),('contact',P),('HC+',np.array((I+B)/2,float)),('HC-',np.array((I-B)/2,float))]:
   X,Y,R=O@x,O@y,O@r
   pairs=[compare(X,R),compare(Y,R),compare(X,Y)]
   print(tag,'moduli',np.round(np.abs(pairs),9),'diff',round(abs(compare(X-R,Y-R)),9))
   if tag=='full':
    print('complex',np.round(pairs,9))
    assert min(np.abs(pairs))>.09
    assert abs(abs(compare(X-R,Y-R))-.503052)<2e-6
  print('survival f,l',abs(compare(p,S0@p)),abs(compare(r,S0.conj().T@r)))
  for sign in [1,-1]:
   O=np.array((I+sign*B)/2,float)
   print('stored HC mode survival',sign,abs(compare(O@p,S0@O@p)),abs(compare(O@r,S0.conj().T@O@r)))
# Explicit labels for two output arms and one or two memory cells.
X,Y,R1,R2=np.eye(4)
assert compare(X-R1,Y-R2)==0 and np.isclose(compare(X-R1,Y-R1),.5)
print('orthogonal arms and memories: separate 0, shared 1/2')
print('orthogonal reference only, unlabelled arms',abs(1+compare(x,y))/2)
print('PASS')
# Hypothetical bypass. Choose HC port signs at the two sources independently.
for i in [1,-1]:
 for j in [1,-1]:
  A0=np.array((I+i*B)/2,float); B0=np.array((I+j*B)/2,float)
  ra=J@A0@p; rb=B0@r
  xa=S0@(p-A0@p); yb=J@S0.conj().T@(r-B0@r)
  assert np.allclose([np.vdot(z,z) for z in [ra,rb,xa,yb]],.5)
  assert np.isclose(abs(compare(ra,rb)),float(i==-j))
  print('bypass ports',i,j,'reference, flights, separate time bin diff, same mode diff',np.round([abs(compare(ra,rb)),abs(compare(xa,yb)),abs(np.vdot(xa,yb)+np.vdot(ra,rb)),abs(compare(xa-rb,yb-ra))],9))
