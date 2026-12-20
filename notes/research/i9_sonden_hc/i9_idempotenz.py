"""I9: fixed HC as control, H275 mirror pair as conditional scatterers."""
import sympy as s
angle=s.symbols('angle',real=True)
r=s.sin(angle)
t=s.cos(angle)
I=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
C=(I+X)/2
P=I-C
S=s.Matrix([[r,t],[t,-r]])
Z=X*S*X
kron=s.kronecker_product
U=kron(C,S)+kron(P,Z)
H=kron(C,I)
assert C*C==C and C*P==s.zeros(2)
assert s.simplify(U.H*U)==s.eye(4) and s.simplify(U**2)==s.eye(4)
assert s.simplify(U*H-H*U)==s.zeros(4)
W=(s.eye(4)+U)/2
assert s.simplify(W**2-W)==s.zeros(4)
v=s.Matrix([1,0])
F=(U*kron(v,v)).reshape(2,2)
rho=s.simplify(F*F.H)
c=1-2*r**2
assert s.trigsimp(rho-s.diag(1-r**2,r**2))==s.zeros(2)
assert s.simplify(C*rho*P-c*C*(v*v.T)*P)==s.zeros(2)
print('C^2=C, [U,C x I]=0, U^2=I, joint projector idempotent for all r')
r=s.symbols('r',real=True)
c=1-2*r**2
print('HC coherence factor',c,'fixed point condition',s.factor(c-r))
for j in [s.Rational(1,2),1,s.Rational(3,2),2]:
    a=1/(2*s.sympify(j)+1)
    b=c.subs(r,a)
    print('j,r,c,fresh twice,same unitary twice',j,a,b,b**2,1)
print('channel idempotence',s.factor(c*c-c))
print('target effective angle',s.acos(s.sqrt(s.Rational(1,2)))/2,'transfer rapidity',s.log(3)/2)
