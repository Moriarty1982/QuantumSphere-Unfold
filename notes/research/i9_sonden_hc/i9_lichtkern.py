"""I9. Test embeddings, not an OP5 identification of spatial axes."""
from hc_halo import s,I,T,D,B,P,K,Q
C=s.diag(*([1]*8+[-1]*8))
R=I-P
S=I-K*K.T
M=s.I*T/s.sqrt(15)
A=K.T*M*S
assert A.H==S*M*K and K.T*D==s.zeros(2,16)
assert A*Q==s.zeros(2,16)
print('shell to core, reverse, dark shell',A.rank(),A.H.rank(),(A*Q).rank())
print('coupling Gram',A*A.H)
x=s.symbols('x',real=True)
W=s.diag(*[s.exp(s.I*x*d) for d in D.diagonal()])
for i,j in [(1,2),(2,3),(1,0)]:
    # (E,-B) realizes field exchange in shell. j=0: single first-half mode.
    f=(I[:,i]-I[:,j+8])/s.sqrt(2) if j else I[:,i]
    u,v=s.sqrt(2)*P*f,s.sqrt(2)*R*f
    assert u.dot(u)==v.dot(v)==1 and u.dot(v)==0
    z=s.trigsimp(s.expand_complex(((W*u).T*C*W*v)[0]))
    print('axes',i,j,'initial power',z.subs(x,0)**2,'amplitude',z,'mean power',s.integrate(z*z.conjugate(),(x,0,s.pi))/s.pi)
    print('core amplitudes before transport',A*u,A*v)
# Exact matched shell pairs, same signal but different visibility at core.
for a in [I[:,1],(I[:,2]-I[:,3])/s.sqrt(2)]:
    u,v=s.sqrt(2)*P*a,s.sqrt(2)*R*a
    assert C*u==v
    print('matched, dark?',Q*u==u,Q*v==v,'contact',A*u,A*v)
# All real E,B in this embedding, before normalization.
E=s.Matrix(s.symbols('e1:8', real=True))
H=s.Matrix(s.symbols('h1:8', real=True))
f=I[:,1:8]*E-I[:,9:16]*H
u,v=P*f,R*f
assert s.expand((u.T*C*v)[0])==(E.dot(E)-H.dot(H))/2
assert s.expand((u.T*C*D*v)[0])==0
print('real shell embedding: amplitude = (E^2-B^2) cos(2x)/2 before normalization')
