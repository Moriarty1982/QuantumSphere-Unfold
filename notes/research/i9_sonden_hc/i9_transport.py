from hc_halo import s,I,T,D,B
C=s.diag(*([1]*8+[-1]*8))
# Antiunitary S K maps psi(-t) to a solution iff S H(-t)* S^-1=H(t).
for name,S in [('C16',C),('B',B),('B C16',B*C)]:
    assert S.T*S==I
    sign=1 if S*D*S.T==D else -1
    assert S*D*S.T==sign*D
    print(name,'D parity',sign,'W exponent sign after K',-sign,'time reversal defect ranks M,D', (S*T*S.T+T).rank(), (S*D*S.T+D).rank())
assert B*C*D*(B*C).T==-D
# Opposite transport can destroy orthogonality of two H512 columns.
x=s.symbols('x',real=True)
W=s.diag(s.exp(s.I*x),s.exp(-s.I*x))
a=s.Matrix([1,1])/s.sqrt(2)
b=s.Matrix([1,-1])/s.sqrt(2)
cross=s.simplify(((W*a).H*W.H*b)[0].rewrite(s.sin))
print('opposite overlap',cross)
assert s.simplify(cross+s.I*s.sin(2*x))==0
for z in [s.Rational(1,2),s.Rational(3,4),1]:
    print('D+ fraction',z,'mean normalized area squared',1-2*z*(1-z))
p=s.symbols('p',real=True,positive=True)
# Orthogonal pair (sqrt p,sqrt(1-p)), (sqrt(1-p),-sqrt p)
area=1-4*p*(1-p)*s.sin(2*x)**2
assert s.simplify(s.integrate(area,(x,0,s.pi))/s.pi-(1-2*p*(1-p)))==0
