"""Exact exploratory replay. Python 3 + SymPy, no input files."""
import sympy as s

def product(i, j, n=16):
    # Signed basis product by Cayley-Dickson recursion (k840).
    if n == 1:
        return 1, 0
    m = n//2
    u, v = i%m, j%m
    sign, k = product(v,u,m) if j>=m else product(u,v,m)
    if i>=m:
        sign *= (1 if v==0 else -1)*(-1 if j>=m else 1)
    return sign, k + m*((i>=m) != (j>=m))

E = s.eye(16)
def col(i,j):
    sign,k = product(i,j)
    return sign*E[:,k]

F = [s.Matrix.hstack(*(col(i,j) for j in range(16))) for i in range(16)]
R = s.Matrix.hstack(*(col(i,8) for i in range(16)))
C = s.diag(*([1]*8+[-1]*8))
B,X,L = F[8]*C,R*C,F[8].T*R
P = E[:,[0,8]]

from collections import Counter
import itertools
T=[E]+[F[i]*F[8] for i in range(1,8)]
Q=[E[:,[i,i+8]] for i in range(8)]
N=R*(E-B)
names={'1':s.eye(2),'-1':-s.eye(2),'B':P.T*B*P,'-B':-P.T*B*P}
def name(V):
 return next(k for k,A in names.items() if V==P*A)
assert all(T[i]**2==-E for i in range(1,8))
assert all(T[i]*T[j]==-T[j]*T[i] for i,j in itertools.combinations(range(1,8),2))


G=-F[8]/2-R
assert C*G*C==-G
for i in range(8):
 Q0=Q[i]
 r=Q0.T*G*Q0
 assert Q0*r==G*Q0 and (s.pi*r).exp()==Q0.T*F[8]*Q0
V=[]
for j,k in itertools.permutations(range(1,8),2):
 sign,l=product(k,j); D=sign*T[l]
 H=T[k].T*D*T[j]
 assert D.T==-D and H.T==H and C*H*C==-H and H*G==-G*H
 assert D*Q[j]==B*Q[k] and D*Q[j]==2*G*C*Q[k]
 assert D*Q[j]==-Q[k]*P.T*B*P
 assert (D*G-G*D).rank()==((-D)*G-G*(-D)).rank()
 assert H*P==B*P
 assert D*E[:,j]==F[8]*E[:,k]==-R*E[:,k]
 assert T[j]*E[:,0]==R*E[:,j]==-F[8]*E[:,j]
 assert all(D*F[i]*D.T==(-D)*F[i]*(-D).T for i in range(1,16))
 V.append(H)
print('PASS: 42, exp(pi G)=L8, C and G, target comparison, 630 conjugations')
lines=list(dict.fromkeys(map(s.ImmutableMatrix,V)))

HS=R*G
assert C*R*C==-R and C*HS*C==HS and C*B*C==-B
print('HS',HS.eigenvals())
def auto(A):
 return all(A*F[i]==sum((A[j,i]*F[j] for j in range(16) if A[j,i]),s.zeros(16))*A for i in range(16))
assert auto(C)
def flow(n):
 t=n*s.pi/3
 return sum((s.cos(m*t/2)*J*J.T-s.sin(m*t/2)*R*J*J.T for m,J in zip([3]+[1]*7,Q)),s.zeros(16))
assert flow(3)==F[8] and flow(6)==-E
print('C automorphism; flow(2pi)=-1')

assert len(lines)==7 and all(u*v==v*u for u,v in itertools.combinations(lines,2))
for q in (1,-1):
 assert s.prod([q*u for u in lines])==q*B
 assert s.prod([(E+q*u)/2 for u in lines])==(E+L)*(E+q*B)/4
for u in lines:
 d=list((B*u).diagonal())
 assert B*u==s.diag(*d)
 assert all(d[i^j]==d[i]*d[j] for i in range(16) for j in range(16))
print('PASS: seven residual automorphisms, 1792 products and both projectors')
tri=Counter(); group=set(); loops=Counter()
for j,k in itertools.permutations(range(1,8),2):
 l=j^k
 assert T[k]*T[j].T==-F[k]*F[j]
 assert T[k].T*F[k]*F[j]*T[j]==-E
 assert T[k].T*T[j].T*T[k]*T[j]==-E
 U=T[k].T*T[l]*T[j]
 tri[name(U*P), (U*N*P-N*U*P).rank()]+=1
print('triangles',tri)
for bits in itertools.product([0,1],repeat=7):
 U=E; target=0
 for j,bit in enumerate(bits,1):
  if bit: U=T[j]*U;target^=j
 for A in [U,-U]:
  group.add(s.ImmutableMatrix(A))
  if not target: loops[name(A*P),(A*N*P-N*A*P).rank(),(A*R-R*A).rank()]+=1
print(len(group),loops)

assert len(group)==256 and sum(loops.values())==32
assert sorted(tri.values())==[21,21]
for W in group:
 if W*P*P.T*W.T==P*P.T:
  for q in (1,-1):
   M=R*(E-q*B)
   assert W*M*W.T==(M if W*R==R*W else -M)
x=s.symbols('x')
assert s.expand((4*x**3-3*x+7*x)/8-x*(1+x*x)/2)==0
for n in range(1,12,2):
 q=(-1)**((n+1)//2)
 D=flow(s.Rational(n,2))
 A=flow(n)*C
 assert (D*C*D.T).applyfunc(s.expand)==A
 assert A*P==q*B*P and A[:8,:8].rank()==(0 if n in (3,9) else 7)
 # Residual = common factor times the already checked B*u.
 Z=A*q*B
 assert auto(Z) and (-Z)[:,0]!=E[:,0]
 M=E
 for u in lines:
  M=(M*A*q*u).applyfunc(s.expand)
 assert (M==E)==(n in (3,9))
 print('t =',n,'pi/6, sign',q,'rank mismatch',(A-q*B).rank(),'product closes',M==E)
print('PASS')
