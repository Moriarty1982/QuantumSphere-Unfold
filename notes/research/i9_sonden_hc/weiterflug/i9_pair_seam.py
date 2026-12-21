"""H349 and H480, local test. Run python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_seam.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_pair_glue import *
kap=2*I[:,0]*I[:,0].T-I
core=I[:,0]*I[:,0].T+I[:,8]*I[:,8].T
assert kap*core==C*core and (kap-C).rank()==7
assert L**2==-I and kap*L*kap==L*(I-2*core)
assert all(core*u==u*core==s.zeros(16) and induced(kap,u)==u for u in basis)
assert induced(kap,x)==x and ret(Proj*x*Proj)==s.Rational(1,4)
for h in [kap,L,kap*L,L*kap]:
 N=cols([induced(h,u) for u in basis])
 plus,minus=[len((N-sign*A).nullspace()) for sign in [1,-1]]
 print('linear +,-',plus,minus)
 if h!=kap:
  assert (plus,minus)==(0,1)
  assert induced(h,m)==-m and induced(h,(s.I*m).conjugate())==s.I*m
# Opposite outer endpoints can carry independent seam-transported data
# even with midpoint x. Kinematic interpolation only, not an OP5 orbit.
assert induced(L,induced(L,x))==x and induced(L,x)!=x
assert induced(kap,induced(L,x))==induced(L,x)
assert ret(Proj*m*Proj)==-s.S.Half
print('PASS: kappa even counterexample +1/4; extra local L-ray return -1/2')
