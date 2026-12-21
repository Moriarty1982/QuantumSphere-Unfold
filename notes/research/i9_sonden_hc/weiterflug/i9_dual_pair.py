"""I9 exploration on 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_dual_pair.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_op5_order import E,f,ell,p,k,s,U,L,I,D,hc,C16,G,H
F=E*f
l=L*F
W=F.row_join(l)
P=(I+hc)/2
Q=I-P
assert W.T*W==s.eye(2) and D*W==W*s.diag(1,-1)
assert W.T*hc*W==W.T*C16*W==s.zeros(2)
assert (hc*F).T*l==s.zeros(1) and hc*F!=l
for T in [P,Q]:
 assert l.dot(T*F)==0 and F.dot(T*F)==s.S.Half
# Two-boson states as symmetric tensors with scalar product.
def pair(x,y):return (k(x,y)+k(y,x))/s.sqrt(2)
target=pair(F,l)
assert target==k(E,E)*p
hc11=pair(s.sqrt(2)*P*F,s.sqrt(2)*Q*F)
assert hc11.dot(target)==0 and hc11.dot(k(F,F))**2==s.S.Half
for sign in [1,-1]:
 cat=(k(F,F)+sign*k(hc*F,hc*F))/s.sqrt(2)
 assert cat.dot(target)==0
# For H600, real pair kernel at any G-rotated orientation.
c,h=s.symbols('c h',real=True)
Y=c*W+h*L*W
assert s.simplify(Y.T*hc*Y)==s.zeros(2)
assert 2*G*W==L*W
print('Bf orthogonal to Lf. Both HC branches, HC coincidence and projected swap cats give zero target amplitude.')
print('H600 kernel restricted to dual plane at all G angles: zero')
# H571 and D averaged versus projected.
A=U*F
assert A==F/2+s.sqrt(3)*l/2
two=k(A,A)
assert two.dot(target)**2==s.Rational(3,8)
assert s.simplify(two-k(F,F)/4-s.sqrt(6)*target/4-3*k(l,l)/4)==s.zeros(256,1)
assert target.dot(pair(U*F,U*l))==-s.S.Half and (p.T*H*p)[0]==s.S.Half
print('H571 two photon probabilities:',[s.simplify(two.dot(y)**2) for y in [k(F,F),target,k(l,l)]])
N=s.symbols('N',positive=True)
for coeff in [s.Rational(1,4),s.Rational(3,16)]:
 prob=coeff*N**2*s.exp(-N)
 assert s.solve(prob.diff(N),N)==[2] and s.limit(prob,N,s.oo)==0
 print('coherent exactly 1+1 maximum',prob.subs(N,2),prob.subs(N,2).evalf())
assert (W.T*W/2).rank()==2 and (A*A.T).rank()==1
print('PASS')
