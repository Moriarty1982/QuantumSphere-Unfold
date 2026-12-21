"""Run from repository root with python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_glue.py."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 from i9_pair_time import *
assert T.T*T==15*I and T.T==-T
assert all(D*x+x*D.T==s.zeros(16) for x in basis)
def induced(h,x):return h*x*h.T
for h,name in [(B,'B'),(C,'C'),(L,'L')]:
 N=cols([induced(h,x) for x in basis])
 defect=h*T*h.T+T
 print(name,'antiunitary defects T,D',defect.rank(),(h*D*h.T+D).rank())
 M0=cols([defect*x+x*defect.T for x in basis])
 for sign in [1,-1]:
  ns=(N-sign*A).nullspace()
  print(sign,'dimension',len(ns),'visible',(Y*s.Matrix.hstack(*ns)).rank() if ns else 0,'also T defect zero',len((N-sign*A).col_join(M0).nullspace()))
x=X[2]
assert induced(B,x)==x and induced(C,x)!=x and ret(Proj*x*Proj)==s.Rational(1,4)
assert induced(C,m)==m and induced(B,m)==-m and induced(L,m)==-m
assert induced(L,(s.I*m).conjugate())==s.I*m
print('B even counterexample +1/4; L antiunitary fixed i*m return -1/2')
# Linear HC gluing and antiunitary B K or L K are different boundary laws.
assert induced(B,x.conjugate())==x and induced(C,x)!=-x
for h,counts in [(B,[6,6]),(L,[0,1])]:
 N=cols([induced(h,u) for u in basis])
 defect=h*T*h.T+T
 M0=cols([defect*u+u*defect.T for u in basis])
 assert h*D*h.T==-D
 for sign,count in zip([1,-1],counts):
  assert len((N-sign*A).nullspace())==count
  assert not (N-sign*A).col_join(M0).nullspace()
print('PASS')
