"""I9 local exploration. From root: python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_orbit.py"""
import contextlib, io, sys
sys.path.insert(0,"notes/research/i9_sonden_hc")
with contextlib.redirect_stdout(io.StringIO()):
    from i9_halo_frame import K,L,G,D,I,s,left,Q,T,B,f,closure
Y=K*s.Matrix([[-1,1],[1,1]])/s.sqrt(2)   # R, V
a,b=[L*(left(1)+j*left(2))*G/s.sqrt(2) for j in [1,-1]]
X,Z=Q*a*Y,Q*b*Y
W=X[:,0].row_join(Z[:,0]).row_join(X[:,1]).row_join(Z[:,1])
signs=s.diag(1,1,-1,-1)
assert Q==Q.T==Q**2 and Q.rank()==12 and Q*Y==s.zeros(16,2)
assert all(h*Q==Q*h for h in (D,T,B))
assert B.T==B and B**2==I and B*Y==Y*s.diag(-1,1)
assert all(B*h==-h*B for h in (a,b))
assert B*W==W*signs
ga,gb=s.Rational(9,4),s.Rational(45,28)
assert W.T*W==s.diag(ga,gb,gb,ga)
assert D*X==Z[:,[1,0]] and D*Z==X[:,[1,0]]
ports=[(I+j*B)/2 for j in (1,-1)]
for P in ports:
    print('port',P==ports[0],'Gram R(a,b),V(a,b)',W.T*P*W)
    assert X.T*P*Z==s.zeros(2)
# Fixed spatial profile: H561 generators leave span(Y,hY) invariant.
for h in (a,b):
    M=Y.row_join(h*Y)
    assert M.rank()==4 and all(M.row_join(k*M).rank()==4 for k in (G,L,h))
# Exact bound after any words in T,D,B, even different on the two paths.
def projector(m):
    return m*(m.T*m).inv()*m.T
def angle(m,n,value):
    p,q=projector(m),projector(n)
    assert p*q*p==value*p and q*p*q==value*q
    print('ranks, joint rank, squared max overlap',m.cols,n.cols,m.row_join(n).rank(),value)
spaces=[closure(W[:,j],[T,D,B]) for j in range(4)]
assert all(m.cols==4 for m in spaces)
for i in [0,2]:
    angle(*spaces[i:i+2],s.Rational(1,5))
assert projector(spaces[0])==projector(spaces[3])
assert projector(spaces[1])==projector(spaces[2])
# Opposite ordering: full active space before a single spatial contact.
active=K.row_join(T*K)
assert active.rank()==4 and Q*active==s.zeros(16,4)
u,v=Q*a*active,Q*b*active
assert all(m.row_join(B*m).rank()==4 for m in (u,v))
angle(u,v,s.Rational(5,33))
for P in ports:
    m,n=[s.Matrix.hstack(*(P*o).columnspace()) for o in (u,v)]
    assert m.cols==n.cols==2
    angle(m,n,s.Rational(5,33))
print('both sides: closure dimensions',*[closure(m,[T,D,B]).cols for m in (u,v)])
# Different experiment: direct f,Lf amplitudes, paths swapped as in i9_core_record.
l=L*f
F=(Q*b*f).row_join(Q*a*f)
H=(Q*a*l).row_join(Q*b*l)
assert F.T*F==s.eye(2)*3/28 and H==F*s.diag(-1,1)
assert B*F==F*s.diag(1,-1)
norm=s.trace(F.T*F)
for P in ports:
    prob=s.trace(F.T*P*F)/norm
    cross=s.trace(F.T*P*H)/norm
    print('direct switched port: weight, contribution, conditional overlap',prob,cross,cross/prob)
    assert prob==s.S.Half and abs(cross/prob)==1
assert s.trace(F.T*H)==0
print('PASS')
