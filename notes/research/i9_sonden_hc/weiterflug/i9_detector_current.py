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
def obs(t):
 h=s.I*T/s.sqrt(15)+D/(4*t**3)
 j=s.I*(h*B-B*h)
 assert j.H==j and B*j+j*B==s.zeros(16)
 assert j*Q==Q*j and j*Q!=D*Q
 return np.array(j,complex)
jr,jl=obs(1),obs(-1)
assert B*D==-D*B and B**2==I
assert B*f!=l and f.dot(B*l)==0
print('columns: eps arm phase |diff| |diff J| |Pdiff| |Pdiff J| |j arrivals| |j diff| |Pj arrivals| cross Right Left (complex) current change R L')
for eps in [.0125,.00625,.003125]:
 for t,a,b in transport(eps):
  if t!=1:continue
  S0=a@b.conj().T
  x=S0@p
  c=np.array(C,float)
  for tag,y in [('inverse',S0.conj().T@r),('transpose',S0.T@r),('C16',c@S0.T@c@r),('mirror',J@S0@p)]:
   for phase in ([1,1j,-1] if tag=='inverse' else [1]):
    u=x-phase*r; w=y-phase*p
    if tag=='inverse':
     assert abs(np.vdot(r,x)-np.vdot(y,p))<1e-8
    sig=[compare(u,w),compare(u,J@w),compare(P@u,P@w),compare(P@u,J@P@w),compare(jr@x,jl@y),compare(jr@u,jl@w),compare(P@jr@x,P@jl@y)]
    cross=[np.vdot(phase*r,jr@x),np.vdot(phase*p,jl@y)]
    val=[np.vdot(z,j@z).real-np.vdot(ref,j@ref).real for z,j,ref in [(x,jr,r),(y,jl,p)]]
    print(eps,tag,phase,*['%.8f'%abs(vv) for vv in sig],*np.round(cross,7),*np.round(val,7))
# x - r versus J y - r. Separate the shared reference.
y=S0.conj().T@r
terms=[np.vdot(x,J@y),-np.vdot(x,r),-np.vdot(r,J@y),np.vdot(r,r)]
den=np.linalg.norm(x-r)*np.linalg.norm(J@y-r)
assert abs(sum(terms)/den-compare(x-r,J@y-r))<1e-10
print('terms',np.round(terms,9),'den',den,'complex',sum(terms)/den)
print('conditional angle eta',np.rad2deg(np.arccos(np.sqrt(abs(sum(terms)/den))))/2,np.arctanh(abs(sum(terms)/den)))
