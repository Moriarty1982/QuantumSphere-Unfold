"""H512 core contact, not a detector law. Real test embedding as i9_lichtkern."""
from hc_halo import I,K,T,D,P,s
x=s.symbols('x',real=True)
A=K.T*s.I*T/s.sqrt(15)
S=I-K*K.T
W=s.eye(16)*s.cos(x)+s.I*D*s.sin(x)
L=s.Matrix([[s.cos(x),-s.I*s.sin(x)],[-s.I*s.sin(x),s.cos(x)]])
# W only used on shell
assert K.T*D==s.zeros(2,16)
assert s.simplify(A*W*S-L*A*S)==s.zeros(2,16)
assert s.trigsimp(L.H*L)==s.eye(2) and s.trigsimp(L.det())==1
assert s.simplify((A*P*S).H*A*(I-P)*S)==s.zeros(16)
print('unitary common core rotation, determinant 1, HC contacts orthogonal')
e=s.eye(3)
for a,b in [(0,1),(1,-1)]:
    E=e[:,a]
    H=e[:,1] if b==1 else -e[:,0]
    f=(I[:,1:4]*E-I[:,9:12]*H)/s.sqrt(2)
    U=s.sqrt(2)*(P*f).row_join((I-P)*f)
    assert U.H*U==s.eye(2)
    assert (E+H).cross(E-H)==-2*E.cross(H)
    Y=A*U
    G=Y.H*Y
    print('flux',list(E.cross(H)),'contact Gram',G,'squared area',G.det(),'normalized',G.det()/(G[0,0]*G[1,1]) if G.det() else 'undefined')
    assert s.trigsimp((A*W*U).H*(A*W*U)-G)==s.zeros(2)
for j in range(2):
    p=s.trigsimp(s.expand_complex((L*Y)[0,j]*s.conjugate((L*Y)[0,j]))/G[j,j])
    print('normalized first core port',p,'mean',s.integrate(p,(x,0,s.pi))/s.pi)
assert s.simplify(L*Y*Y.H*L.H-4*s.eye(2)/15)==s.zeros(2)
