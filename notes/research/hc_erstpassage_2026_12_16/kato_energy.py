"""Exact HC replay. Python 3 + SymPy. Angles in radians unless divided by pi."""
import sympy as s

E = s.eye(16)
R = s.kronecker_product(s.Matrix([[0,-1],[1,0]]), s.eye(8))
C = s.diag(*([1]*8+[-1]*8))
L8 = R*s.diag(*(([1]+[-1]*7)*2))
G = -L8/2-R
B = L8*C
rates = [3]+[1]*7
Q = [E[:,[j,j+8]] for j in range(8)]
assert G == -R*s.diag(*(rates*2))/2
assert C*R == -R*C and B*R == -R*B

def flow(t):
    return sum(((s.cos(m*t/2)*E-s.sin(m*t/2)*R)*J*J.T
                for m,J in zip(rates,Q)), s.zeros(16))


def comm(A,B):return A*B-B*A
P=(E+C)/2
assert comm(comm(G,P),P)==G and P*G*P==s.zeros(16)
H=[]
for n in [1,3]:
 D=flow(n*s.pi/2)
 A=(D*P*D.T).applyfunc(s.expand)
 angles=[-s.Rational(n*m,4) for m in rates]
 delta=[s.floor(a+s.Rational(1,2))-a for a in angles]
 K=sum((s.pi*b*R*J*J.T for b,J in zip(delta,Q)),s.zeros(16))
 assert comm(comm(K,A),A)==K and A*K*A==s.zeros(16)
 V=sum(((s.cos(s.pi*b)*E+s.sin(s.pi*b)*R)*J*J.T for b,J in zip(delta,Q)),s.zeros(16))
 W=(V*D).applyfunc(s.expand)
 assert W*P*W.T==P
 h=W[:8,:8];H.append(h)
 print(n,'delta',delta,'H',list(h.diagonal()),'det',h.det(),'rank -1 space',8-(h+s.eye(8)).rank())
 assert h==s.sqrt(2)*D[:8,:8]
print('relative',list((H[1]*H[0].T).diagonal()))
print('common minus dimension',8-s.Matrix.vstack(*[h+s.eye(8) for h in H]).rank())
for k in range(9):
 for sign in (-1,1):
  a=s.pi*(2*k+sign)/2
  M=s.Matrix([[s.cos(a),-s.sin(a)],[s.sin(a),s.cos(a)]])
  assert M**2==-s.eye(2)
print('18 checks H551')

assert H[0]==-H[1]
from collections import Counter
import itertools
Y=s.eye(8)
L=L8.T*R
Hs=[]
for n in (1,3,5,7,9):
 D=flow(n*s.pi/2)
 A=flow(n*s.pi)*C
 angles=[-s.Rational(n*m,4) for m in rates]
 turns=[s.floor(a+s.Rational(1,2)) for a in angles]
 h=s.diag(*[(-1)**int(abs(k)) for k in turns])
 assert h==s.sqrt(2)*D[:8,:8]
 Hs.append(h)
 r=(Y-h).rank()
 print(n,'sign',1 if A==B else -1,'rank',r,'F^2',s.trace((Y-h)**2),'overlap',s.trace(h)**2/64,'mu',sum(turns))
 assert h in (L[:8,:8],-L[:8,:8])
 assert s.trace(((E+A)/2-P)**2)==8
 if n in (1,3):
  counts=Counter(sum((k+b)%2 for k,b in zip(turns,bs)) for bs in itertools.product((0,1),repeat=8))
  print(sorted(counts.items()))
assert Hs[0]==Hs[3]==-Hs[1]==-Hs[2]
assert s.kronecker_product(Hs[0],Hs[0])==s.kronecker_product(Hs[1],Hs[1])
print('pair actions identical')

def mul(i,j,n=16):
    if n==1:return 1,0
    m=n//2
    a,b=i%m,j%m
    v,k=mul(b,a,m) if j>=m else mul(a,b,m)
    if i>=m:v*=(-1 if b else 1)*(-1 if j>=m else 1)
    return v,k+m*((i>=m)!=(j>=m))
def L(i):
    M=s.zeros(16)
    for j in range(16):
        v,k=mul(i,j)
        M[k,j]=v
    return M
assert L(8)==L8
F=[L(i) for i in range(1,8)]
assert all(f*C==C*f for f in F)
from itertools import combinations
basis=[s.prod([f[:8,:8] for f in p],start=s.eye(8)) for r in range(4) for p in combinations(F,r)]
U=s.Matrix.hstack(*[a.reshape(64,1) for a in basis])
assert U.T*U==8*s.eye(64)
print('basis rank',U.rank(),'[G,Lj] ranks',[(G*f-f*G).rank() for f in F])
HS=R*G; P=(E+L8.T*R)/2
assert HS==E/2+P
w=s.symbols('w',real=True)
rho=w*P/2+(1-w)*(E-P)/14
assert all(rho*a==a*rho for a in [G,C,B,R,L8.T*R,R*C])
assert s.simplify(s.trace(HS*rho))==w+s.Rational(1,2)
print('stationary counterexamples: energy',s.simplify(s.trace(HS*rho)))

H=R*G
w=s.symbols('w',real=True)
rho=w*P/2+(1-w)*(E-P)/14
assert rho[:8,:8].trace()==rho[8:,8:].trace()==s.Rational(1,2)
assert (rho[:8,:8]+rho[8:,8:])[0,0]==w
assert H==E/2+P
J=-s.I*R
V=[(E+t*J)/2 for t in (1,-1)]
u=s.Rational(1,2); v=(3*u+u**3)/(1+3*u**2)
def K(q):
 return sum((A*(s.sqrt((1+q*m)/2)*V[0]+s.sqrt((1-q*m)/2)*V[1]) for A,m in [(P,v),(E-P,-u)]),s.zeros(16))
Z=lambda A: sum((K(q).H*A*K(q) for q in (1,-1)),s.zeros(16)).applyfunc(s.simplify)
assert Z(E)==E and Z(P)==P and Z(H)==H
assert Z(rho)==rho
post=K(1)**2/8
print('m',v,-u,'post core',s.trace(P*post),'max core',max((P*post).eigenvals()),'min dir',(1-u)/16)
for n in range(1,16):
 a=((1+v)/2)**n+((1-v)/2)**n
 b=((1+u)/2)**n+((1-u)/2)**n
 p=a/(a+7*b)
 if n in [1,2,8,9,10,12]: print(n,float(p),float((a+7*b)/16))
 if p>s.Rational(1,2):
  print('first flip',n,p);break

# H552: no nonzero constant intertwiner between these two generators.
x=s.symbols('x',positive=True)
for sign in [1,-1]:
 U=s.Matrix([[1,sign],[-sign,-1]])
 assert U**2==s.zeros(2)
 for a in (1,3):
  H=s.diag(a*x/2,-a*x/2)
  assert (s.kronecker_product(s.eye(2),U)-s.kronecker_product(H,s.eye(2))).det()==(a*x/2)**4
print('PASS: H552 obstruction')
