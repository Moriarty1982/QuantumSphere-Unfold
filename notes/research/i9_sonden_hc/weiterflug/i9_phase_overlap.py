"""I9 exploration on 32a6bf22. Run from repository root with python -B."""
import sys,contextlib,io
sys.path.insert(0,"notes/research/i9_sonden_hc")
with contextlib.redirect_stdout(io.StringIO()):
    from i9_quaternion import orbit,W,K,L,left,G,D,T,B,s
A,H=[K.T*L*(left(1)+j*left(2))*G*orbit/s.sqrt(2) for j in (1,-1)]
d=orbit.T*D*orbit
tau=orbit.T*T*orbit/s.sqrt(15)
hc=orbit.T*B*orbit
assert D*orbit==orbit*d and d*d==s.eye(4) and tau.H==-tau
assert T*orbit==s.sqrt(15)*orbit*tau and tau.H*tau==s.eye(4)
w=orbit.T*W
def avg(m):return s.simplify((m+d*m*d)/2)
M=avg(A.H*A)
C=avg(A.H*H)
assert M==avg(H.H*H)==s.diag(7,7,1,1)/56
assert w.T*C*w==s.zeros(2) and w.T*A.T*H*w==s.zeros(2)
assert (A*w).rank()==(H*w).rank()==1
# One orientation, two different incoming HC columns.
for a in [A,H]:
    assert w.T*avg(a.H*a)*w==s.eye(2)/8
    assert (a*w).rank()==1
# Normalize phase-tagged output maps with their mean contact metric.
N=s.diag(s.sqrt(8),s.sqrt(8),s.sqrt(56),s.sqrt(56))
J=s.simplify(N*C*N)
assert J.H==J and J*J==s.eye(4) and J.trace()==0
assert d*J==J*d and hc*J==J*hc
print('M',M,'C',C,'J',J)
for sign in [1,-1]:
    u=w[:,(1+sign)//2]
    v=J*u
    assert hc*u==sign*u and hc*v==sign*v and (u.T*v)[0]==0
    z=s.symbols('z',real=True)
    state=N*(u+z*v)
    den=(state.H*M*state)[0]
    num=(state.H*C*state)[0]
    assert s.simplify(num/den-2*z/(1+z*z))==0
    print('HC',sign,'overlap',s.factor(num/den),'half at',s.solve(2*num-den,z))
    rate=((tau.H*C+C*tau)*u).dot(u)/(M*u).dot(u)
    print('instantaneous derivative of averaged ratio on W',rate)
    assert rate==sign*2/s.sqrt(15)
# Illustrative completion with a common no-contact state on W.
for a in [A,H]:
    assert s.eye(2)-w.T*a.H*a*w in [s.diag(1,s.Rational(3,4)),s.diag(s.Rational(3,4),1)]
print('PASS')
