"""I9 exploration on 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_regularity_pair.py"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_dual_pair import F,l,hc,D,I,U,P,Q,s,target,k,pair
 from hc_halo import T
assert T.T*T==15*I and D*hc==-hc*D
tau=list(D.diagonal())
assert [tau.count(j) for j in [1,-1,0]]==[7,7,2]
# Two-particle sector represented by symmetric coefficient matrices.
def charge(M):return D*M+M*D.T
def flip(M):return hc*M*hc.T
M=target.reshape(16,16)
assert charge(M)==s.zeros(16) and (M.T*flip(M)).trace()==0
for sign in [1,-1]:
 y=(M+sign*flip(M))/s.sqrt(2)
 assert flip(y)==sign*y and charge(y)==s.zeros(16)
 assert s.simplify((y.T*y).trace())==1
 assert s.simplify((y.T*M).trace()**2)==s.S.Half
assert P*M*P.T!=s.zeros(16) and charge(P*M*P.T)!=s.zeros(16)
# Count the complete bosonic neutral subspace and restrict Gamma(B).
basis=[(i,j) for i in range(16) for j in range(i,16) if tau[i]+tau[j]==0]
R=s.zeros(len(basis))
for col,(i,j) in enumerate(basis):
 row=basis.index(tuple(sorted((i^8,j^8))))
 R[row,col]=hc[i^8,i]*hc[j^8,j]
assert R**2==s.eye(52)
print('N=2 neutral, Gamma(B)+, Gamma(B)-:',len(basis),(s.eye(52)+R).rank(),(s.eye(52)-R).rank())
assert [(s.eye(52)+R).rank(),(s.eye(52)-R).rank()]==[30,22]
cat=(F*F.T+l*l.T)/s.sqrt(2)
assert (cat.T*charge(cat)).trace()==0 and (charge(cat).T*charge(cat)).trace()==4
t=s.symbols('t',real=True,nonzero=True)
q=s.symbols('q',real=True)
phase=s.exp(s.I*q/(8*t**2))
assert s.simplify(s.I*phase.diff(t)-q*phase/(4*t**3))==0
assert s.simplify((1/(8*t**2)).subs(t,-t)-1/(8*t**2))==0
# Coefficients of |n,n> after the H571 rotation.
x,y=s.symbols('x y')
a,b=s.S.Half,s.sqrt(3)/2
assert U*F==a*F+b*l and U*l==-b*F+a*l
for n in range(5):
 r=s.expand(((a*x+b*y)*(-b*x+a*y))**n).coeff(x,n).coeff(y,n)
 assert r==s.legendre(n,-s.S.Half)
 print('n',n,'charge',n-n,'raw H571 overlap',r)
print('PASS')
for i,j in [(2,10),(9,10),(2,11)]:
 m=pair(I[:,i],I[:,j]).reshape(16,16)
 v=m+flip(m)
 v=v/s.sqrt((v.T*v).trace())
 assert flip(v)==v and charge(v)==s.zeros(16)
 print('shell HC+, seed',i,j,'overlap',s.simplify((v.T*U*v*U.T).trace()))
