"""H349 planar compatibility, not an assumed identification with OP5 time."""
import sympy as s
x,d=s.symbols('x d',real=True)
J=s.Matrix([[0,-1],[1,0]])
R=s.Matrix([[s.cos(d),s.sin(d)],[s.sin(d),-s.cos(d)]])
v=lambda a:s.Matrix([s.cos(a),s.sin(a)])
assert s.trigsimp(R*R)==s.eye(2) and R*J==-J*R
assert s.trigsimp(R*v(x)-v(d-x))==s.zeros(2,1)
p=s.cos(2*x)*s.cos(2*(d-x))
avg=s.trigsimp(s.integrate(p,(x,0,s.pi))/s.pi)
area=s.trigsimp(v(x).row_join(R*v(x)).det())
print('product mean',avg,'oriented area',area,'mean square area',s.integrate(area**2,(x,0,s.pi))/s.pi)
for delta in (0,s.pi/4,s.pi/2):
    print(delta,avg.subs(d,delta))
# H512 e1,e2 restriction of selector C. Same oriented plane, rotated basis.
C=s.diag(-1,1)/4
for U in (s.eye(2),s.Matrix([[1,-1],[1,1]])/s.sqrt(2)):
    A=U.T*C*U
    print('area, trace, determinant, diagonal product',U.det(),A.trace(),A.det(),A[0,0]*A[1,1])
    assert A.trace()==0 and A.det()==-s.Rational(1,16) and U.det()==1
