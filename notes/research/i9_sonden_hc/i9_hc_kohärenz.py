import sympy as s
def arm(t):
    return s.Matrix([[s.exp(s.I*t),s.exp(-s.I*t)],[s.exp(-s.I*t),s.exp(s.I*t)]])/s.sqrt(2)
def clean(z):
    return s.simplify(s.expand_complex(z))
for x,y in [(0,0),(15,15),(s.Rational(45,2),)*2,(30,30),(45,45),(0,30)]:
    A,B=arm(x*s.pi/180),arm(-y*s.pi/180)
    M=s.Matrix.hstack(*(s.kronecker_product(A[:,i],B[:,i]) for i in range(2)))/s.sqrt(2)
    rho=(M.H*M).applyfunc(clean)
    assert rho[0,0]==rho[1,1]==s.Rational(1,2)
    r=2*rho[0,1]
    assert clean(r-s.cos(x*s.pi/90)*s.cos(y*s.pi/90))==0
    print(x,y,'weights',rho[0,0],rho[1,1],'r',r)
