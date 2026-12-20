"""I9: lokale Erkundung am Durchgang t=0. c=1, Signatur +---."""
import sympy as s
t, a, p, m, y, b = s.symbols('t a n_plus n_minus y b', real=True)
z = s.Matrix([0,0,1])
k = -z
r = -t*z
assert r.subs(t,0)==s.zeros(3,1) and r.diff(t)==k
left = s.Matrix([-1,0,0])
right = -left
print("transverse projections",k.dot(left),k.dot(right))
print("opposite longitudinal projections",k.dot(k),k.dot(-k))
E = s.Matrix([s.cos(a),s.sin(a),0])
B = k.cross(E)
assert (E.cross(B)-k).applyfunc(s.trigsimp)==s.zeros(3,1)
assert (B.cross(E)+k).applyfunc(s.trigsimp)==s.zeros(3,1)
print("HC swap reverses energy flow, fixed beam is not swap invariant")
metric=s.diag(1,-1,-1,-1)
def null(v):
    return s.Matrix([1,*v])
u=s.Matrix([1,0,0,0])
for second in (k,-k):
    flux=p*null(k)*null(k).T+m*null(second)*null(second).T
    print("second direction",second[2],"density",flux[0,0],"beam flux",k.dot(flux[1:,0]))
    for sign in [1,-1]:
        probe=s.Matrix([1,sign*b,0,0])/s.sqrt(1-b**2)
        assert s.simplify((probe.T*metric*flux*metric*probe)[0]-(p+m)/(1-b**2))==0
print("two transverse probes: same energy density for equal speed")
print("same fixed beam, scalar W2 weight and target")
for n in [(1,0),(0,1)]:
    print(n,y*sum(n),n[0]-n[1])
print("rank of sum plus oriented flux, parallel / antiparallel",
      s.Matrix([[1,1],[1,1]]).rank(),s.Matrix([[1,1],[1,-1]]).rank())
# Orthogonal electric/magnetic swap ports; real instantaneous field.
Fplus=(E+B)/2
Fminus=(E-B)/2
assert s.trigsimp(Fplus.dot(Fplus)-Fminus.dot(Fminus))==0
assert (-2*Fplus.cross(Fminus)-k).applyfunc(s.trigsimp)==s.zeros(3,1)
print("HC norm difference 0, flow = -2 Fplus cross Fminus")
