"""H480 scalar normal data vs local transverse Maxwell characteristics.
Units c=Z_vac=1. Positive real load for the propagating-wave test.
"""
import sympy as s
k,r,d=s.symbols('k r d',positive=True)
def radial(p,n):
    f=r**p
    return s.simplify((s.diff(f,r,2)+(n-1)*s.diff(f,r)/r-k*(k+n-2)*f/r**2)*r**2/f)
assert radial(k,4)==radial(-k-2,4)==0
print('3D scalar Laplace residual coefficient, H480 exterior',radial(-k-2,3))
assert radial(-k-1,3)==0
print('same outward coordinate derivatives',k,-k-2,'jump',-2*k-2)
# For tangential vector potential, exp(-i omega t), E=i omega A, B=partial_n A
w=s.symbols('omega',positive=True)
ratio=(s.I*w+d)/(s.I*w-d)
assert s.simplify(ratio*s.conjugate(ratio))==1
print('real log derivative gives unit modulus ratio')
Z=s.symbols('Z',positive=True)
b=s.symbols('b',real=True)
# unit incident E, reflected b. E1=1+b B1=1-b, Z=E1/B1
refl=s.solve(1+b-Z*(1-b),b)[0]
for z in [s.Integer(1),s.Integer(2),s.Integer(3)]:
    v=refl.subs(Z,z)
    print('Z',z,'reflection',v,'wave rapidity',s.atanh(v).rewrite(s.log),'field beta',1/z,'field rapidity',s.atanh(1/z).rewrite(s.log))
print('target Z',s.solve(refl-s.Rational(1,3),Z))
