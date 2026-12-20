"""H512 core HC and optional fixed-one-excitation embedding from i9_spur."""
from hc_halo import s,I,K,T,D,B,P,Q
Z=K*K.T
assert Z*B==B*Z and K.T*D==s.zeros(2,16)
for F in (P,I-P):
    assert K.T*F*(I-Z)==s.zeros(2,16)
    print('HC on occupied core',K.T*F*K)
# Arbitrary full 16x16 matrix in one-excitation subspace.
# Rows for each shell state map full amplitudes to [vac,e0,e8].
rho=s.Matrix(16,16,lambda i,j:s.Symbol('r%d_%d'%(i,j)))
V0=s.zeros(3,16)
V0[1:,:]=K.T
red=V0*rho*V0.T
for j in range(16):
    if j in (0,8): continue
    V=s.zeros(3,16)
    V[0,j]=1
    red+=V*rho*V.T
assert red==s.diag(s.trace((I-Z)*rho),K.T*rho*K)
print('vacuum to occupied block',red[0,1:])
f=(I[:,2]+I[:,9])/s.sqrt(2)
U=s.sqrt(2)*(P*f).row_join((I-P)*f)
assert Q*Z==s.zeros(16) and Q*T==T*Q and Q*D==D*Q
assert U.T*Q*U==5*s.eye(2)/7
print('max core population bound',1-(U.T*Q*U)[0,0])
for j in [1,2]:
    psi=(s.eye(3)[:,0]+s.eye(3)[:,j])/s.sqrt(2)
    assert (psi*psi.T)[0,j]==s.Rational(1,2)
p=s.symbols('p',positive=True)
a=s.Matrix([s.sqrt(1-p),s.sqrt(p),0])
b=s.Matrix([s.sqrt(1-p),0,s.sqrt(p)])
print('extra controlled pointers: overlap',a.dot(b))
assert a.dot(b).subs(p,s.Rational(1,2))==s.Rational(1,2)
