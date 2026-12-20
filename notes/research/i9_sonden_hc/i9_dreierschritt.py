"""I9: test of three candidate steps. No identification of core and port assumed."""
import sympy as s
I=s.eye(2)
X=s.Matrix([[0,1],[1,0]])
K=s.diag(1,-1)
J=X*K
assert J**2==-I and J**3==-J
def rot(a):
    return s.Matrix([[s.cos(a),-s.sin(a)],[s.sin(a),s.cos(a)]])
a=s.symbols('a',real=True)
S=rot(a)*K
Z=X*S*X
assert s.trigsimp(S**3-S)==s.zeros(2)
assert s.trigsimp(S*K-rot(a))==s.zeros(2)
L=S.T*Z
assert s.trigsimp(L-rot(2*a-s.pi))==s.zeros(2)
print('J^3',J**3,'S^3=S, SK=R(a), relative=R(2a-pi)')
for angle in (s.pi/3,2*s.pi/3):
    R=rot(angle)
    print('angle',angle,'cube',R**3,'same bilinear rotation for negative lift',(-R)**2==R**2)
r,j=s.symbols('r j',positive=True)
for label,c in [('wall times inversion',r),('relative',1-2*r**2)]:
    det=s.factor(2+2*(4*c**3-3*c))
    print(label,'det(U^3+I)',det,'positive j',s.solve(det.subs(r,1/(2*j+1)),j))
    assert s.solve(det.subs(r,1/(2*j+1)),j)==[s.S.Half]
for k in range(1,13):
    y=s.Rational(1,k+1)
    W=s.Matrix([[y,s.sqrt(1-y*y)],[s.sqrt(1-y*y),-y]])
    for U in [W*K,W.T*X*W*X]:
        assert (s.simplify(U**3)==-I)==(k==1)
print('12 levels checked; single wall step never -I after three for positive transmission')
print('effective angle',s.acos(s.sqrt(s.S.Half))/2,'transfer rapidity',s.log(3)/2)
