"""I9: critical limit, two alternative coherent inputs of i9_fock.py.
x = N |t0|^6. Area is the parallelogram of amplitude vectors from vacuum.
"""
from hc_halo import I,K,T,D,P,s
x=s.symbols('x',positive=True)
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
Y=K.T*T*D*V/s.sqrt(15)
alpha=-4*s.I*s.sqrt(x)*Y
G=s.simplify(alpha.H*alpha)
A=s.sqrt(G.det())
z=alpha[:,0]-alpha[:,1]
d2=s.simplify((z.H*z)[0])
assert G==64*x*s.eye(2)/15 and d2==2*A
print('G',G,'area',A,'symplectic area',s.im(G[0,1]),'d^2',d2)
print('coherent Hilbert Gram determinant',1-s.exp(-d2))
# Direct integral along displacement; transverse Gaussians cancel.
u,d,k=s.symbols('u d k',real=True,positive=True)
F=s.exp(-k*((u-d/2)**2+(u+d/2)**2))
ratio=s.integrate(s.expand_power_exp(s.exp(s.expand(-k*((u-d/2)**2+(u+d/2)**2)))),(u,-s.oo,s.oo))/s.sqrt(s.pi/(2*k))
assert s.simplify(ratio-s.exp(-k*d**2/2))==0
for name,b in [('Husimi normalized product',1),('Wigner normalized product',2)]:
    result=s.simplify(ratio.subs({k:b,d:s.sqrt(d2)}))
    root=s.solve(result-s.Rational(1,2),x)[0]
    print(name,result,'half at',root,'r',s.simplify(s.exp(-A.subs(x,root))))
# Same area after moving one endpoint parallel to the other.
shear=alpha*s.Matrix([[1,1],[0,1]])
assert (shear.H*shear).det()==A**2
v=shear[:,0]-shear[:,1]
print('same area after shear, d^2',(v.H*v)[0])
print('direct normalization r',s.N(s.exp(-A.subs(x,s.Rational(1,16)))))
