"""H480 w=0 and H349. Compare geometric side factors and Fock parity."""
import sympy as s
j=s.symbols('j',positive=True)
a,b=j,j+1
g=s.sqrt(a*b)
eta=s.log(b/a)/2
assert s.simplify(g*s.exp(-eta)-a)==0 and s.simplify(g*s.exp(eta)-b)==0
h=s.Rational(1,2)
gamma=s.log(2)/(s.pi*s.sqrt(3))
L=s.simplify(2*s.pi*gamma*g.subs(j,h))
assert L==s.log(2)
print('T exponent and one-sided factors',L,*[s.simplify(2*s.pi*gamma*q.subs(j,h)) for q in (a,b)])
r=s.simplify(((b-a)/(a+b)).subs(j,h))
print('normalized contrast, angle, log ratio',r,s.acos(s.sqrt(r))/2,eta.subs(j,h))
print('orientation reversal',(-eta).subs(j,h))
J=s.Matrix([[0,-1],[1,0]])
assert J**2==-s.eye(2)
W=s.diag(h,h+1)
assert J*W*J.T==s.diag(h+1,h)
print('fixed j=1/2 parity',-1)
for name,A in [('full',L),('half',L/2)]:
    z=s.exp(-2*A)
    print(name,'x',15*A/64,'HC',s.exp(-A),'parity',z,'eta',s.log((1+z)/(1-z))/2)
print('two independent half parities',s.exp(-2*L/2)**2,'two half overlaps',s.exp(-L/2)**2)
