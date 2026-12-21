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
  if t==1: yield a,b
from scipy.linalg import schur
eye=np.eye(16)
ij=[(i,j) for i in range(16) for j in range(i,16)]
S=np.stack([(np.outer(eye[i],eye[j])+np.outer(eye[j],eye[i])).ravel()/np.sqrt(2+2*(i==j)) for i,j in ij],axis=1)
charge=np.array([d[i]+d[j] for i,j in ij])
def lift(u):return S.T@np.kron(u,u)@S
Pwall=lift(np.array(Proj,float))
target=Pwall@S.T@v
target/=np.linalg.norm(target)
step=lift(np.array(U,float))
sv=lambda x:np.linalg.svd(x,compute_uv=False)
for eps in [.0125,.00625]:
 a,b=next(transport(eps))
 h=lift(a.conj().T@np.array(L,float)@b)
 lam,V0=schur(h,output='complex')
 print(eps,'unitary error',np.linalg.norm(h.conj().T@h-np.eye(136)),'min +,-',*[sv(h-sign*np.eye(136))[-1] for sign in [1,-1]])
 print('phase clusters',len(np.unique(np.round(np.diag(lam),6))))
 for c in range(-2,3):
  n=charge==c
  H=np.eye(136)[:,n]
  R=[]
  for k in range(3):
   H=h@H
   R.append(H[~n])
  print(c,n.sum(),sv(R[0])[-3:],sv(np.vstack(R))[-3:])
 W0=Pwall@V0
 print('formal wall rank',np.linalg.matrix_rank(W0,tol=1e-7))
 for i in np.argsort(np.linalg.norm(W0,axis=0))[-3:]:
  z=W0[:,i]/np.linalg.norm(W0[:,i])
  print('phase,wall, fidelity,H571',np.angle(lam[i,i]),np.linalg.norm(W0[:,i]),abs(target.conj()@z)**2,z.conj()@step@z)
neutral=[I[:,i]*I[:,j].T+I[:,j]*I[:,i].T for (i,j),c in zip(ij,charge) if c==0]
for sign in [1,-1]:
 ns=cols([T*u+u*T.T for u in neutral]).col_join(cols([L*u*L.T-sign*u for u in neutral])).nullspace()
 print('exact',sign,len(ns))
 for coeff in ns:
  u=(cols(neutral)*coeff).reshape(16,16)
  w=Proj*u*Proj
  print('rank',u.rank(),'wall norm',dot(w,w),'return',ret(w) if w!=s.zeros(16) else None)
n=charge==0
Z0=np.eye(136)[:,n]@np.linalg.svd(h[~n][:,n])[2].conj().T[:,-2:]
print('closure',Z0.conj().T@h@Z0)
for label,o in [('wall',Pwall),('end+',Pwall@lift(a)),('end-',Pwall@lift(b))]:
 y=o@Z0
 print(label,sv(y),np.linalg.norm(target.conj()@y),y.conj().T@step@y)
print('direct closure',np.linalg.norm(lift(a)@Z0-lift(np.array(L,float))@lift(b)@Z0))
ns=cols([T*u+u*T.T for u in neutral]).col_join(cols([L*u*L.T-u for u in neutral])).nullspace()
assert len(ns)==2
for coeff in ns:
 u=(cols(neutral)*coeff).reshape(16,16)
 assert D*u+u*D.T==T*u+u*T.T==Proj*u*Proj==s.zeros(16)
 assert L*u*L.T==u
 print('single wall',dot(Proj*u,Proj*u)/dot(u,u),'raw H571',ret(u),'joint source',dot(pair(f,l),u),'core',u[0,0],u[8,8])
assert np.linalg.norm(lift(a)@Z0-lift(np.array(L,float))@lift(b)@Z0)<1e-8
assert sv(h[~n][:,n])[-3]>.23
print('PASS')
modes=[(cols(neutral)*c).reshape(16,16) for c in ns]
for u in modes:
 assert U*u*U.T==u
for x in modes:
 for y in modes:
  print('grams',dot(x,y),dot(Proj*x,Proj*y),dot(f.T*x,f.T*y),dot(l.T*x,l.T*y))
