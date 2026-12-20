"""I9: plane pulse, longitudinal coordinate s positive downwards, c=1."""
import sympy as sp
t,s,r=sp.symbols('t s r',real=True)
f=sp.Function('f')
k=sp.Matrix([0,0,1])
e=sp.Matrix([1,0,0])
b=k.cross(e)
def maxwell(E,B):
    return E.diff(t)-k.cross(B.diff(s)), B.diff(t)+k.cross(E.diff(s))
def flux(E,B):
    return sp.simplify((E.dot(E)+B.dot(B))/2),sp.simplify(k.dot(E.cross(B)))
zero=sp.zeros(3,1)
a=f(s-t)
assert maxwell(e*a,b*a)==(zero,zero)
raw=maxwell(b*a,e*a)
print("swapped same profile residual squared",sp.simplify(sum(v.dot(v) for v in raw)))
back=f(s+t)
assert maxwell(b*back,e*back)==(zero,zero)
print("dimensionless energy density and flux at event (unit amplitude)")
for name,E,B in [('incident',e,b),('swap',b,e),('HC+', (e+b)/2,(b+e)/2),('HC-',(e-b)/2,(b-e)/2)]:
    print(name,flux(E,B))
    if name.startswith('HC'):
        print('directional energy',*[sp.simplify((E-sign*k.cross(B)).dot(E-sign*k.cross(B))/4) for sign in [1,-1]])
E=(e*a+b*back)/2
B=(b*a+e*back)/2
assert maxwell(E,B)==(zero,zero)
print("HC+ whole-slice free evolution",flux(E,B))
print("coherent two-port sum",flux(e,b))
# normalized direction states, HC dephasing retains fraction r of port coherence
X=sp.Matrix([[0,1],[1,0]])
rho=sp.diag(1,0)
out=r*rho+(1-r)*(rho+X*rho*X)/2
print("conditional dephasing output",out,"net",sp.simplify(out[0,0]-out[1,1]))
