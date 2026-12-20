import sympy as s
P=s.diag(1,0); Q=s.eye(2)-P
rho=s.ones(2)/2
def channel(R,*K):
    assert sum((k.H*k for k in K),s.zeros(R.rows))==s.eye(R.rows)
    return sum((k*R*k.H for k in K),s.zeros(R.rows))
D=channel(rho,P,Q)
assert D==s.eye(2)/2
print('HC path readout',D,'r',2*D[0,1])
k=s.kronecker_product
R=channel(k(rho,rho),k(P,s.eye(2)),k(Q,P),k(Q,Q))
out=R[:2,:2]+R[2:,2:]
assert out==(rho+D)/2
print('separate internal readout',out,'r',2*out[0,1],'eta',s.atanh(2*out[0,1]).rewrite(s.log))
print('same branch twice', (rho+channel(D,P,Q))/2)
print('fresh branch twice',(out+channel(out,P,Q))/2)
