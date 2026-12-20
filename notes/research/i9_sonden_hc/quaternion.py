"""Erkundung auf den H512-Resträumen; import reproduziert den Basistest."""
from hc_halo import T,D,B,P,Q,I,active,blocks,shell,combinations,s,Counter
X=D*B*Q
Y=(T*Q+X*T*X)/2
Z=X*Y
def scalar(A):
    return sorted(set(A.eigenvals()))
print("spectra Y2, [X,T], {X,T} squared",scalar(Y*Y*Q),scalar((X*T-T*X)**2*Q),scalar((X*T+T*X)**2*Q))
print("ranks: projected X,Y,Z and leakage",[(P*g*P*Q).rank() for g in (X,Y,Z)], [((I-P)*g*P*Q).rank() for g in (X,Y,Z)])
print("ranks anticommutators with B",[((g*B+B*g)*Q).rank() for g in (X,Y,Z)])
assert X.T==-X and Y.T==-Y and Z.T==-Z
assert (X*X+I)*Q==s.zeros(16) and (Y*Y+14*I)*Q==s.zeros(16)
assert (X*Y+Y*X)*Q==s.zeros(16)
assert (Z*Z+14*I)*Q==s.zeros(16)
for op in (X,Y,Z,T-Y):
    print("port square spectrum",scalar((P*op*P)**2*Q))
print("port relations",[(P*(Y+sign*Z)*P*Q).rank() for sign in (-1,1)])
print("commutation T-Y with B,D", [((g*(T-Y)-(T-Y)*g)*Q).rank() for g in (B,D)])
checks=Counter()
for i,j in combinations(shell,2):
    space=active.row_join(blocks[i]).row_join(blocks[j])
    U=s.Matrix.hstack(*space.T.nullspace())
    if U.cols!=4:
        continue
    assert U[0,:].is_zero_matrix and U[8,:].is_zero_matrix
    assert U.row_join(X*U).row_join(Y*U).row_join(Z*U).row_join(P*U).rank()==4
    v=U[:,0]
    orbit=s.Matrix.hstack(v,X*v,Y*v,Z*v)
    assert orbit.T*orbit == v.dot(v)*s.diag(1,1,14,14)
    V=s.Matrix.hstack(*(P*U).columnspace())
    visible=s.Matrix.hstack(*[(V.T*g*V).reshape(4,1) for g in (X,Y,Z)])
    leak=s.Matrix.hstack(*[((I-P)*g*V).reshape(32,1) for g in (X,Y,Z)])
    checks[(orbit.rank(),V.rank(),visible.rank(),3-leak.rank())]+=1
print("(orbit,port,projected generators,port preserving generators)",dict(checks))
# Normalized generators X, (Y-Z)/sqrt(28), (Y+Z)/sqrt(28).
R=Y-Z
S=Y+Z
assert X*R==S and R*X==-S and R*R==S*S==-28*Q
assert B*R==R*B and B*S==-S*B and B*X==-X*B
before=-(X**2+(R**2+S**2)/28)/4
after=-((P*X*P)**2+((P*R*P)**2+(P*S*P)**2)/28)/4
assert before==3*Q/4 and after==P*Q/4
print("Casimir before projection 3/4; sum of compressed squares 1/4; projected commutator fails")
assert P*(X*R-R*X)*P==s.zeros(16)
assert P*(S*X-X*S)*P==2*P*R*P!=s.zeros(16)
