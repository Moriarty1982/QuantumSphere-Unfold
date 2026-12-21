import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_pair_selection import *
C=s.diag(*([1]*8+[-1]*8))
assert L==B*C
X=[(A*v).reshape(16,16) for g in [s.Rational(2,7),s.Rational(20,49)] for v in (K-g*s.eye(12)).nullspace()]
for h in [B,C,L]:
 print('ranks comm Q,Proj', (h*Q-Q*h).rank(),(h*Proj-Proj*h).rank())
 for ms in [X,Z+[w]]:
  J=cols(ms); N=cols([h*m*h.T for m in ms])
  R0=(J.T*J).inv()*J.T*N
  print(R0,'closed',J*R0==N)
J=cols(Z+[w])
print('transport',(J.T*J).inv()*J.T*cols([U*m*U.T for m in Z+[w]]))
for h in [B,C,L]:
 N=cols([h*m*h.T for m in basis])
 for sign in [1,-1]:
  ns=(N-sign*A).nullspace()
  print('full sector',sign,len(ns),'visible rank',(Y*s.Matrix.hstack(*ns)).rank() if ns else 0)
assert B*w*B.T==w and J.T*cols([C*w*C.T])==s.zeros(3,1)
assert C*Z[0]*C.T==-Z[1] and C*Z[1]*C.T==-Z[0]
assert C*Q!=Q*C and C*Proj==Proj*C
assert J.T*cols([U*m*U.T for m in Z+[w]])==J.T*J*s.diag(-s.S.Half,-s.S.Half,s.Rational(1,4))
print('PASS')
NC=cols([C*m*C.T for m in basis])
assert len((NC-A).nullspace())==1 and not (NC+A).nullspace()
m=(A*(NC-A).nullspace()[0]).reshape(16,16)
y=Proj*m*Proj
assert B*m*B.T==-m and ret(y)==-s.S.Half
assert D*C==C*D and (C*T*C+T).rank()==16
assert all(D*m+m*D.T==s.zeros(16) for m in basis)
print('C fixed line B odd, return',ret(y),'regular generator reversal defect rank',(C*T*C+T).rank())
