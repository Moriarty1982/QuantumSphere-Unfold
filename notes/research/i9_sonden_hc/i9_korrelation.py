"""I9. H512 singular phase vs extra conditional product readout."""
import sympy as s
from scipy.integrate import quad
from math import cos
t,x,a,b=s.symbols('t x a b',real=True)
phi=1/(8*t**2)
assert phi.subs(t,-t)==phi and phi.diff(t)==-1/(4*t**3)
def arm(y):
    return s.Matrix([s.cos(y),s.sin(y)])
def state(sign):
    return s.kronecker_product(arm(sign*(x+a)),arm(sign*(-x+b)))
r=s.trigsimp(state(1).dot(state(-1)))
expected=(s.cos(2*(a+b))+s.cos(4*x+2*(a-b)))/2
assert s.simplify((r-expected).rewrite(s.exp).expand())==0
print('product overlap',r)
avg=s.integrate(expected,(x,0,s.pi))/s.pi
print('mean',avg)
for d in (0,s.pi/4,s.pi/2):
    print('offset sum',d,'signed mean',avg.subs({a:0,b:d}))
print('one arm mean',s.integrate(s.cos(2*x),(x,0,s.pi))/s.pi)
# Uniform time integral over either one-sided window. u=1/(2t^2).
for e in (.2,.1,.05,.01):
    z=1/(2*e**2)
    I=quad(lambda u:(z/u)**1.5,z,float('inf'),weight='cos',wvar=1,epsabs=1e-10)[0]
    value=.5+e*e*I/2
    assert abs(value-.5)<=e**2+1e-12
    print('epsilon',e,'positive, negative, mirrored (matched)',value,value,value)
# Changing integration constants across 0 is allowed by the two ODEs.
for n in (10,10000):
    print('pointwise subsequences',*[s.cos(y)**2 for y in (n*s.pi,n*s.pi+s.pi/2)])
print('effective angle',s.acos(s.sqrt(s.Rational(1,2)))/2,'eta',s.log(3)/2)
