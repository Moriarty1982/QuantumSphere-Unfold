"""I9 local exploration at 32a6bf22. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_op5_order.py"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_dual_surface import *
p=s.sqrt(2)*sym*q
n=s.sqrt(2)*(e-sym)*q
assert p.T*p==n.T*n==s.eye(1)
assert p.reshape(4,4).rank()==2
assert S*H==H*S and R*p==s.zeros(16,1) and R*n==n
assert H*n==-n and expect(p,H)==s.S.Half and expect(q,H)==-s.Rational(1,4)
generator=k(d,s.eye(4))+k(s.eye(4),d)
assert generator*p==s.zeros(16,1) and generator*n==s.zeros(16,1)
assert (H*generator-generator*H)*p!=s.zeros(16,1)
Sc=out[:,[0,2,1,3]]
check(Sc*Cp*S-Cp);check(Sc*Cm*S+Cm)
assert (a*E).T*a*E+(b*E).T*b*E==s.eye(4)/4
norm=c**2+h**2
check(pairphase*p-norm*p)
check(Cp*p-s.sqrt(2)*norm*chi/8)
check(Cm*p)
check(Cp*H*p-s.sqrt(2)*(norm*chi-s.sqrt(3)*(c*c-h*h)*g)/16)
check(Cm*H*p-s.sqrt(6)*s.I*2*c*h*m/16)
print('symmetric input: H overlap 1/2; antisymmetric -1; ordered -1/4')
for F in [X,Y,Cp.col_join(Cm)]:
 W0=F*p.row_join(H*p)
 check(W0.H*W0-norm**2*s.Matrix([[2,1],[1,2]])/(64 if F.shape[0]==8 else 128))
print('Either ordered path and joint labeled output: r=1/2 identically.')
for F in [k(A,A),k(B,B)]:
 W0=F*p.row_join(H*p)
 check(W0.H*W0-norm**2*s.Matrix([[2,1],[1,2]])/128)
print('same orientations also 1/2')
eta=s.symbols('eta',nonnegative=True)
F=Cp.col_join(eta*Cm)
check((F*H*p).H*(F*H*p)-s.eye(1)*(norm**2+3*(c*c-h*h)**2+12*eta**2*c*c*h*h)/128)
for v in [p,n,q]:
 Ffull=k(A.col_join(B),A.col_join(B))
 states=Ffull*v.row_join(H*v)
 check(states.H*states-norm**2*s.Matrix([[1,expect(v,H)],[expect(v,H),1]])/16)
print('PASS')
