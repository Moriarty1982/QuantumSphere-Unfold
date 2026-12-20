"""I9: Schwinger test on the two core modes, not a spin postulate."""
from hc_halo import I,K,T,D,P,s
x=s.symbols('x',positive=True)
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
alpha=-4*s.I*s.sqrt(x)*K.T*T*D*V/s.sqrt(15)
G=alpha.H*alpha
A=s.sqrt(G.det())
assert G==A*s.eye(2) and A==64*x/15
print('A = mean occupation per alternative',A)
for n in range(9):
    j=s.Rational(n,2)
    Jz=s.diag(*[m-j for m in range(n+1)])
    plus=s.zeros(n+1)
    for m in range(n): plus[m+1,m]=s.sqrt((m+1)*(n-m))
    J2=Jz**2+(plus*plus.T+plus.T*plus)/2
    assert J2==j*(j+1)*s.eye(n+1)
    if n<4: print('n,j,dim,Casimir',n,j,n+1,J2[0,0])
# normalized n-particle mode overlaps are powers of the one-mode overlap
assert G[0,1]==0
a=s.log(2)
p0=s.exp(-a)
p1=a*p0
print('T exponent',s.simplify(2*s.pi*(a/(s.pi*s.sqrt(3)))*s.sqrt(s.Rational(3,4))))
print('P0 P1 P>=2',*[s.N(q,12) for q in (p0,p1,1-p0-p1)])
print('max P1 for any A',s.N(s.exp(-1),12))
print('target x',s.solve(A-a,x)[0],'angle',s.acos(s.sqrt(p0))/2,'eta',s.log((1+p0)/(1-p0))/2)
print('at x=15/64: same normalized Gram, r',s.exp(-A.subs(x,s.Rational(15,64))))
