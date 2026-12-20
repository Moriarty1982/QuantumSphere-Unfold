"""H480 kernel inversion diag(1,-1), tested via passive Fock lift."""
import sympy as s
for n in range(13):
    k=s.diag(*[(-1)**m for m in range(n+1)])
    B=s.eye(n+1)[:,::-1]
    vac=s.eye(n+1)*int(n==0)
    assert k*vac*k==vac
    assert k*B*k==(-1)**n*B
    assert k*(s.eye(n+1)+B)*k/2!=vac or n==0
print('n=0..12 vacuum invariant, HC swap acquires (-1)^n')
r=s.symbols('r',positive=True)
def H(q):return -q*s.log(q)-(1-q)*s.log(1-q)
h=H(r)
g=H((1+r)/2)
assert s.simplify(h.diff(r,2)+1/(r*(1-r)))==0
assert s.simplify(s.expand_log(-g.diff(r)-s.log((1+r)/(1-r))/2,force=True))==0
for p in [s.Rational(1,2),s.Rational(1,3)]:
    print('r',p,'bits',*[s.N(q.subs(r,p)/s.log(2),10) for q in (h,g)],'eta',s.simplify(-g.diff(r).subs(r,p)))
y,c=s.symbols('y c',real=True)
print('even profile normal derivative at center',s.diff(g.subs(r,s.exp(-s.log(2)-c*y**2)),y).subs(y,0))
