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

x,y,z = s.symbols('x y z', real=True)
M = s.Matrix([[1+x*x,x*y],[x*y,y*y]])
assert s.expand((z*s.eye(2)-M).det()-(z-1)**2+x*x).subs(y**2,1-x**2).expand()==0
for j,m in enumerate(rates):
    v = E[:,j]
    for H,expected in [(R*G,0),(s.I*G,s.Rational(m*m,4))]:
        assert v.dot(H**2*v)-v.dot(H*v)**2 == expected
print('PASS: block variance bound and both Hamiltonian conventions')
for n in [0,1,2,3,4,5,6,9,12]:
    t = n*s.pi/6
    D = flow(t)
    A = flow(2*t)*C
    assert (D*C*D.T).applyfunc(s.expand)==A
    assert (C*A-A*C)[:8,:8]==s.zeros(8)
    Y = D[:,:8]
    assert (Y.T*R*Y).applyfunc(s.expand)==s.zeros(8)
    U = min(1-abs(s.cos(m*t)) for m in rates)
    assert (U==1)==(n in (3,9))
    if n in (3,9):
        assert A==(B if n==3 else -B)
        assert all(D[j,j]**2==s.Rational(1,2) for j in range(8))
    if n==6:
        assert Y[:8,:]==s.zeros(8)
    print(n,'pi/6: bound',U,'anticommutator rank',(C*A+A*C).rank())

# Continuous lift of det^2, not just its endpoint.
assert sum(rates)==10 and flow(2*s.pi)==-E
for n,expected in [(1,-1),(3,-9),(4,-10)]:
    Y = flow(n*s.pi/2)[:,:8]
    Z = Y[:8,:]+s.I*Y[8:,:]
    assert s.simplify(Z.det()**2-s.exp(-s.I*sum(rates)*n*s.pi/2))==0
    angles = [-s.Rational(m*n,4) for m in rates]
    turns = [s.floor(a+s.Rational(1,2)) for a in angles]
    assert all(abs(a-k)<s.Rational(1,2) for a,k in zip(angles,turns))
    assert sum(turns)==expected
    print(n,'pi/2: nearest return',turns,'Maslov',sum(turns))
print('PASS')
