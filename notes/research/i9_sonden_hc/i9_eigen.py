"""I9: H604 antiunitary in H512 ordering. No new OP5 measurement assumed."""
from hc_halo import s,B,D,I,P,T
C=s.diag(*([1]*8+[-1]*8))
R=I-P
theta=lambda v:C*v.conjugate()
assert C*P*C==R and C*D==D*C and P.rank()==R.rank()==8
print('time reversal defect ranks M,D',(C*T*C+T).rank(),(C*D*C+D).rank())
x=s.symbols('x',real=True)
W=s.diag(*[s.exp(s.I*x*d) for d in D.diagonal()])
def port(i,F):
    return s.sqrt(2)*F*I[:,i]
a,b=port(1,P),port(1,R)
assert theta(a)==b
for name,u,v in [('matched',a,b),('different pairs',a,port(2,R)),('core',port(0,P),port(0,R)),('matched two shells',(a+port(2,P))/s.sqrt(2),(b+port(2,R))/s.sqrt(2)),('same complex seed',(a+s.I*port(2,P))/s.sqrt(2),(b+s.I*port(2,R))/s.sqrt(2))]:
    assert B*u==u and B*v==-v
    z=s.trigsimp(s.expand_complex(((W*u).T*C*W*v)[0]))
    print(name,'amplitude',z,'mean power',s.integrate(z*s.conjugate(z),(x,0,s.pi))/s.pi)
assert s.simplify((W*a).T*C*theta(W*a))==s.eye(1)
print('instantaneous time reversed partner: power 1')
# H512 example k743b: column 1 on 2,1 and column 2 on 0
for i in [0,1,2]:
    for F in [P,R]:
        assert (F*I[:,i]).dot(F*I[:,i])==s.Rational(1,2)
for i in [1,2]:
    assert (port(i,P).T*C*port(0,R))[0]==0
print('k743b initial opposite projections: power 0')
