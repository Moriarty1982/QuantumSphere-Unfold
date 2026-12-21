import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_pair_casimir import *
R=I-Q
P=(I+B)/2
print('commutator rank',(B*Q-Q*B).rank())
for h in (P,I-P):
 print('port',h.rank(),(Q*h).rank(),(R*h).rank())
x=pair(P*f,(I-P)*f)
def mix(x):return Q*x*R+R*x*Q
for y in [Q*x*Q,mix(x),R*x*R]:
 print('port pair weight',dot(y,y)/dot(x,x))
basis=[]
for sign in [1,-1]:
 d=(D**2+sign*D)/2
 for u in (R*d).columnspace():
  for v in (Q*(D**2-d)).columnspace():
   basis.append(pair(u,v))
def cols(ms):return s.Matrix.hstack(*(m.reshape(m.rows*m.cols,1) for m in ms))
A=cols(basis)
assert A.rank()==len(basis)==12
for O in [a,b,F,Proj]:
 Y=cols([O*m*O.T for m in basis])
 print('wall',O.rows,Y.rank(),( (A.T*A).inv()*Y.T*Y ).eigenvals())
z=parts[1]
print('efficiency',dot(z,Proj*z*Proj)/dot(z,z))
print('target eigen',A.T*cols([Proj*z*Proj-2*z/7])==s.zeros(12,1))
assert B*Q==Q*B and P**2==P
assert [dot(y,y)/dot(x,x) for y in [Q*x*Q,mix(x),R*x*R]]==[s.Rational(k,49) for k in (25,20,4)]
assert A.T*cols([x])==s.zeros(12,1)
K=(A.T*A).inv()*Y.T*Y
assert K.eigenvals()=={0:9,s.Rational(2,7):2,s.Rational(20,49):1}
for m in [z,alt,pair(R*B*f,Q*f)]:
 w=Proj*m*Proj
 print('gain',dot(w,w)/dot(m,m),'return',ret(w),'maximum',A.T*cols([w-20*m/49])==s.zeros(12,1))
v=A*(K-20*s.eye(12)/49).nullspace()[0]
w=Proj*v.reshape(16,16)*Proj
print('max return',ret(w))
Z=[Proj*(A*v).reshape(16,16)*Proj for v in (K-2*s.eye(12)/7).nullspace()]
print('doublet',s.simplify((cols(Z).T*cols(Z)).inv()*cols(Z).T*cols([U*m*U.T for m in Z])))
print('B parity max',B*w*B.T==w,B*w*B.T==-w)
