"""Local I9 exploration at 32a6bf22. Run python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_relative.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_wall_c3 import V,W,K,L,I,Z,U,D,s,a,b,avg
 from hc_halo import B,P,T
C16=s.diag(*([1]*8+[-1]*8))
E=V.row_join(W)
Q=I-P
f=(I[:,2]+I[:,9])/s.sqrt(2)
assert E.T*E==s.eye(4)
assert V[:,0]==s.sqrt(2)*P*f and V[:,1]==s.sqrt(2)*Q*f
assert B*U*B==C16*U*C16==U.T and U**3==-I
assert U.T*U==I and C16*V[:,0]==-W[:,0]
assert D*E==E*(E.T*D*E) and C16*D*C16==D
assert (C16*T*C16+T).rank()==16
assert (D*U-U*D).rank()==14 and (T*U-U*T).rank()==16
assert T.T*T==15*I and T.T==-T
print('Ranks [D,U], [T,U], C16 T C16 + T:',14,16,16)
for k in range(6):
 H=U**k
 S=P+H*Q
 defect=(S.T*S-I).rank()
 assert defect==(0 if k%3==0 else 14)
 print('relative step',k,'unitarity defect rank',defect)
c,h,p,q=s.symbols('c h p q',real=True)
for sign,A in [(1,a),(-1,b)]:
 assert A*C16==K.T*C16*K*A and A*B==-K.T*B*K*A
 M=avg(A,A)
 assert E.T*M*E==s.eye(4)/8
 X=c*V+h*W
 Y=p*V+q*W
 assert s.simplify(8*X.T*M*Y-(c*p+h*q)*s.eye(2))==s.zeros(2)
 assert 8*V.T*M*U*V==s.eye(2)/2
 assert (8*V[:,0].T*M*U*V[:,1])[0]==0
 assert (8*V[:,0].T*M*C16*V[:,0])[0]==0
 for n in range(6):
  for m in range(6):
   assert s.simplify(8*(U**n*V).T*M*(U**m*V)-s.cos((n-m)*s.pi/3)*s.eye(2))==s.zeros(2)
 print('wall',sign,'same mode vs U, different HC modes vs U, time reverse of V1:',s.S.Half,0,0)
assert a.T*a!=b.T*b
assert E.T*avg(a,b)*E==s.Matrix([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])/8
assert s.simplify((8*V[:,0].T*avg(a,b)*U*V[:,1])[0]+s.sqrt(3)/2)==0
print('opposite walls, V1 and U V2:',-s.sqrt(3)/2)
print('All checks passed')
