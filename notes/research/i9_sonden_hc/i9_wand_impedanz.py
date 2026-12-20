"""H480 normal data vs H275 flux-normalized step. Controlled swap is extra."""
import sympy as s
k,R,w=s.symbols('k R omega',positive=True)
a,b=k/R,(k+2)/R
for d in (a,-b):
    assert s.im(d)==0
    assert s.re(d/(-s.I*w))==0
print('static branches: normal current Im(f*df)=0, reactive derivative/velocity')
# Variation of two positive scalar Dirichlet energies, outward normals
q=s.symbols('q',real=True)
print('boundary derivative of summed energy',s.factor(s.diff((a+b)*q**2/2,q)))
# Additional propagating step with b,a as real wave numbers
r=s.cancel((b-a)/(b+a))
t=s.simplify(2*s.sqrt(a*b)/(a+b))
S=s.Matrix([[r,t],[t,-r]])
X=s.Matrix([[0,1],[1,0]])
assert s.simplify(S.T*S)==s.eye(2)
v=S[:,0]
z=(X*S*X)[:,0]
c=s.factor(v.dot(z))
assert s.simplify(c-(1-2*r**2))==0
print('reflection',r,'conditional overlap',c,'equality k',s.solve(c-r,k))
print('same step opposite inputs',s.simplify(v.dot(S[:,1])))
print('same input identical steps',s.simplify(v.dot(v)))
print('k=1: r,t,c, effective angle, transfer rapidity',r.subs(k,1),t.subs(k,1),c.subs(k,1),s.acos(s.sqrt(c.subs(k,1)))/2,s.log((b/a).subs(k,1))/2)
N=s.symbols('N',positive=True)
print('coherent r at k=1',s.exp(-N*(v-z).dot(v-z).subs(k,1)/2))
print('two independent single-photon overlaps',c.subs(k,1)**2)
