"""H480 vs H296/H297. c=1, transverse E and B. Signed B axis chosen positive."""
import sympy as s
j,q=s.symbols('j q',positive=True)
a,b=j,j+1
beta=1/(2*j+1)
# E perpendicular B in H296. HC applies to the actual vectors.
E=s.Matrix([1,0,0])
B=s.Matrix([0,q,0])
w=[s.cancel((E+d*B).dot(E+d*B)/(2*(1+q*q))) for d in (1,-1)]
assert w==[s.S.Half]*2
print('HC fractions, all transverse fields',w)
# radial magnitudes from r^k and r^(-k-2), evaluated at r=1
r=s.symbols('r',positive=True)
assert [s.diff(r**n,r).subs(r,1)/2 for n in (2*j,-2*j-2)]==[a,-b]
print('normalized H480 at j=1/2',[s.simplify((u/(a+b)).subs(j,s.S.Half)) for u in (a,b)])
R=(1+q)/(1-q)
assert s.cancel(R.subs(q,beta)-b/a)==0
for name,v in [('characteristic amplitudes 3:1',s.S.Half),('electric to magnetic energies 3:1',1/s.sqrt(3)),('characteristic energies 3:1',2-s.sqrt(3))]:
    eta=s.log(s.simplify(R.subs(q,v)))/2
    print(name,'beta',v,'eta',eta,s.N(eta,12),'E and B energy fractions',*[s.simplify(p/(1+v**2)) for p in (1,v**2)])
print('light input, opposite characteristic amplitude',(1-q).subs(q,1))
