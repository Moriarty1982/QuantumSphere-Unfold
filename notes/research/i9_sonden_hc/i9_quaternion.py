"""I9 H512 invariant closure vs quaternion operators and H561 contact."""
from i9_halo_frame import W,T,D,B,P,Q,K,G,L,left,closure,I,s
U=closure(W,[T,D])
X=D*B*Q
Y=(T*Q+X*T*X)/2
Z=X*Y
print('dimension, closure B',U.cols,closure(U,[B,T,D]).cols)
print('extra directions B X Y Z G',*[U.row_join(g*U).rank()-4 for g in (B,X,Y,Z,G)])
print('HC ranks',(P*U).rank(),((I-P)*U).rank())
for sign in [1,-1]:
    F=L*(left(1)+sign*left(2))*G/s.sqrt(2)
    A=K.T*F
    print('sign',sign,'A W',A*W,'A U rank',(A*U).rank(),'nonzero eigenvalues',(U*(U.T*U).inv()*U.T*A.T*A).eigenvals())
    v=W*(A*W).nullspace()[0]
    print('next T,D',A*T*v,A*D*v)
    print('observed ranks',*[s.Matrix.vstack(*[A*M*U for M in mats]).rank() for mats in ([I],[I,T],[I,T,D],[I,T,D,T*D,D*T])])
assert U.cols==4 and Q*U==U
PU=U*(U.T*U).inv()*U.T
gens=[X,Y/s.sqrt(14),Z/s.sqrt(14)]
for g in gens:
    assert PU*g*U==g*U and g*g*U==-U
assert gens[0]*gens[1]*U==gens[2]*U and (X*Y+Y*X)*U==s.zeros(16,4)
cas=-sum((g*g for g in gens),s.zeros(16))/4
assert cas*U==3*U/4
orbit=s.Matrix.hstack(*[g*W[:,0] for g in [I]+gens])
assert orbit.T*orbit==s.eye(4)
print('quaternion orbit rank',orbit.rank(),'Casimir',s.simplify(orbit.T*cas*orbit))
t=s.symbols('t',real=True,nonzero=True)
for sign in [1,-1]:
    A=K.T*L*(left(1)+sign*left(2))*G/s.sqrt(2)
    Hdot=T/s.sqrt(15)-s.I*D/(4*t**3)
    stacked=s.Matrix.vstack(A*orbit,A*Hdot*orbit)
    print('sign',sign,'stacked determinant',s.factor(stacked.det()))
    print('rank HC subsets', (A*P*U).rank(),(A*(I-P)*U).rank())
    print('D interchanges W',W.T*D*W)
    v=W*(A*W).nullspace()[0]
    print('initially dark, derivative norm squared',s.simplify((A*Hdot*v).norm()**2))
    assert s.simplify(stacked.det()+(128*t**6+15)/(26880*t**6))==0
    assert (A*W).rank()==1 and (A*U).rank()==2
    assert (A*W).T*A*W==s.diag(1-sign,1+sign)/8
    x=s.symbols('x',real=True)
    Dr=W.T*D*W
    assert D*W==W*Dr
    Lx=s.cos(x)*s.eye(2)+s.I*s.sin(x)*Dr
    read=A*W*Lx
    mean=(read.H*read).applyfunc(lambda q:s.simplify(s.integrate(q,(x,0,s.pi))/s.pi))
    assert mean==s.eye(2)/8
    print('mean contact squared on W',mean,'relative to peak',4*mean)
print('G leakage rank',((I-PU)*G*U).rank())
