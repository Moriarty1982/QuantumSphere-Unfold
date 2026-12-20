"""H512 test plane span(e1,e9), HC exchange partners. Projection is a test choice."""
from hc_halo import I,D,T,B,s
e=lambda i:I[:,i]
Pi=e(1)*e(1).T+e(9)*e(9).T
assert Pi*B==B*Pi and Pi*D==D*Pi
u=(e(1)+e(2))/s.sqrt(2)
for v in [(e(9)+e(10))/s.sqrt(2),(e(1)-e(2))/s.sqrt(2)]:
    U=u.row_join(v)
    assert U.H*U==s.eye(2)
    G=U.H*Pi*U
    assert (U.H*D*U).trace()==(U.H*T*U).trace()==0
    print('J=0, Gram',G,'det',G.det(),'normalized',G.det()/(G[0,0]*G[1,1]))
x=s.symbols('x',real=True)
W=s.diag(*[s.exp(s.I*x*d) for d in D.diagonal()])
assert s.simplify(W.H*Pi*W-Pi)==s.zeros(16)
print('singular propagator preserves projected Gram matrix on either side')
