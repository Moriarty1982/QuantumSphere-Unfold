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
  for name,j in [('L',L),('B',B)]:
   r=a.conj().T@np.array(j,float)@b
   h=np.kron(r,r)
   z=h@q
   sv=lambda x:np.linalg.svd(x,compute_uv=False)[-1]
   print(e,t,name,'target overlap',round(abs(v@h@v),10),'min leak,+,-',*[round(sv(x),9) for x in [z-q@(q.T@z),z-q,z+q]],flush=True)
for eps in [.025,.0125,.00625]:transport(eps)
# Independent piecewise constant interaction generator; no inner transport.
e=.04
n=9600
step=(1-e)/n
a=b=np.eye(16)
r0=expm(step*g)
for t in e+(np.arange(n)+.5)*step:
 p=np.exp(1j*d/(8*t*t))
 u=p.conj()[:,None]*r0*p
 a,b=u@a,u.conj().T@b
p=np.exp(1j*d/8)
a,b=p[:,None]*a,p[:,None]*b
r=a.conj().T@np.array(L,float)@b
z=np.kron(r,r)@q
leak=np.linalg.svd(z-q@(q.T@z),compute_uv=False)[-1]
err=4*(e+step*(e**-2-1)/4)
print('independent leak, truncation bound, lower estimate',leak,err,leak-err)
assert leak-err>.45
