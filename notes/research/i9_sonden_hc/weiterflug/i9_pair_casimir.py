"""I9 local exploration at 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_casimir.py"""
import contextlib,io,sys
sys.path.insert(0,"notes/research/i9_sonden_hc")
with contextlib.redirect_stdout(io.StringIO()):
 from i9_quaternion import orbit as E,gens,Q,D,L,s,I,T,B
 from i9_wall_c3 import U
f=(I[:,2]+I[:,9])/s.sqrt(2);l=L*f
def pair(a,b):return (a*b.T+b*a.T)/s.sqrt(2)
M=pair(f,l)
def act(g,m):return (g*m+m*g.T)/2
def cas(m):return -sum((act(g,act(g,m)) for g in gens),s.zeros(16))
def dot(x,y):return s.simplify(s.trace(x.H*y))
def ret(x):return s.simplify(dot(x,U*x*U.T)/dot(x,x))
assert Q.rank()==12 and Q.T==Q==Q**2 and D*Q==Q*D
assert gens[0]*gens[1]==gens[2] and gens[1]*gens[0]==-gens[2]
for g in gens:
 assert g.T==-g and g*g==-Q and g*Q==Q*g==g
assert U**3==-I and ret(M)==-s.S.Half
PE=E*E.T
assert f.dot(PE*f)==s.Rational(1,7) and PE*l==l
m=PE*M*PE
assert dot(m,m)==s.Rational(1,7) and cas(m)==2*m
print('4D carrier: squared projected norm',dot(m,m),'j=1, raw return',ret(m))
C=cas(M);C2=cas(C)
vals=[0,s.Rational(3,4),2]
parts=[]
for r in vals:
 x,y=[z for z in vals if z!=r]
 A=(C2-(x+y)*C+x*y*M)/((r-x)*(r-y))
 assert cas(A)==r*A and D*A+A*D==s.zeros(16)
 print('Casimir',r,'weight',dot(A,A),'H571 return',ret(A),'rank',A.rank())
 parts.append(A)
assert sum(parts,s.zeros(16))==M
assert [dot(A,A) for A in parts]==[s.Rational(n,7) for n in (1,2,4)]
assert parts[1]==pair((I-Q)*f,l)
assert ret(parts[1])==s.Rational(1,28)
print('U does not preserve j=1/2:',cas(U*parts[1]*U.T)!=s.Rational(3,4)*U*parts[1]*U.T)
assert (Q*U-U*Q).rank()>0
# Neutral mixed sector dimension for one active and one dark mode.
for delta in [1,-1]:
 p=(D*D+delta*D)/2
 print('charge',delta,'active',((I-Q)*p).rank(),'dark',(Q*p).rank())
assert ((I-Q)*(D*D+D)).rank()==((I-Q)*(D*D-D)).rank()==1
assert (Q*(D*D+D)).rank()==(Q*(D*D-D)).rank()==6
for n in range(5):
 N=2*n
 Jz=s.diag(*[n-j for j in range(N+1)])
 Jp=s.zeros(N+1)
 for j in range(1,N+1):Jp[j-1,j]=s.sqrt(j*(N-j+1))
 assert Jz**2+(Jp*Jp.T+Jp.T*Jp)/2==n*(n+1)*s.eye(N+1)
print('Schwinger on the two modes: j=n, N=2n. PASS')

from i9_wall_c3 import a,b,V,W
E4=V.row_join(W)
F=a.col_join(b)
print('effect matches E4',4*F.T*F==E4*E4.T)
for O in [F,a,b]:
 for i,x in enumerate([M,parts[1]]):
  y=O*x*O.T; z=O*U*x*U.T*O.T
  print('O',O.rows,i,dot(y,y),dot(z,z),dot(y,z),s.simplify(dot(y,z)/s.sqrt(dot(y,y)*dot(z,z))))
print('proj active',E4.T*(I-Q)*f,'f',E4.T*f)
Proj=E4*E4.T
assert Proj*U==U*Proj and Proj*D==D*Proj
assert 4*F.T*F==Proj and Proj*parts[1]*Proj==2*M/7
for x in parts:
 y=Proj*x*Proj
 print('contact ratio',dot(M,y),'proportional',y==dot(M,y)*M,'raw readout',ret(y) if y!=s.zeros(16) else None)
alt=pair((I-Q)*f,Q*B*f)
assert D*alt+alt*D==s.zeros(16) and cas(alt)==3*alt/4
assert Proj*alt*Proj==s.Rational(10,49)*pair(f,B*f)
assert ret(Proj*alt*Proj)==s.Rational(1,4)
print('neutral j=1/2 counterexample contact return',ret(Proj*alt*Proj))
