"""I9: one H571 step, H512 probe pair B. Qdark is distinct from shell."""
from hc_halo import I,K,T,D,B,P,Q as Qdark,s
C=s.diag(*([1]*8+[-1]*8))
L=B*C
Z=K*K.T
U=-Z+(I+s.sqrt(3)*L)*(I-Z)/2
f=(I[:,2]+I[:,9])/s.sqrt(2)
V=s.sqrt(2)*(P*f).row_join((I-P)*f)
W=L*V
E=s.eye(2)
assert (I-V*V.T)*U*V==s.sqrt(3)*W/2
assert W.T*W==E and W.T*V==s.zeros(2) and K.T*W==s.zeros(2)
print('normalized outside columns',[(i,list(W[i,:])) for i in range(16) if W[i,:]!=s.zeros(1,2)])
print('dark and active Gram',W.T*Qdark*W,W.T*(I-Z-Qdark)*W)
print('core contact rank',(K.T*T*W).rank(),'selector overlap',W.T*D*V)
print('HC action',W.T*B*W,'return',V.T*U*W)
# Basis vac,+,- in retained and omitted modes. Map from vac,+,- to tensor product.
A=s.zeros(9,3)
A[0,0]=1
for i in [1,2]:
    A[3*i,i]=s.S.Half
    A[i,i]=s.sqrt(3)/2
assert A.T*A==s.eye(3)
rho=s.Matrix(3,3,lambda i,j:s.Symbol('r%d%d'%(i,j)))
out=A*rho*A.T
red=sum((out[i::3,i::3] for i in range(3)),s.zeros(3))
print('reduced',red)
assert red[1,2]==rho[1,2]/4 and red[0,1]==rho[0,1]/2
plus=s.Matrix([0,1,1])/s.sqrt(2)
print('balanced reduced',red.xreplace(dict(zip(rho,plus*plus.T))))
N=s.symbols('N',positive=True)
delta=s.sqrt(3*N)/2*(W[:,0]-W[:,1])
r=s.exp(-delta.dot(delta)/2)
print('coherent alternative contrast',r,'half at',s.solve(r-s.S.Half,N))
assert Qdark*W==W and V.T*Qdark*V==5*E/7
assert Qdark*T==T*Qdark and Qdark*D==D*Qdark
for name,M in [('before',V),('after',U*V)]:
    print(name,'dark weight',s.simplify(M.T*Qdark*M),'visible',M.T*(I-Qdark)*M)
print('core decoupling persists for H512 T,D. Return possible under a further G step.')
print('joint wedge overlap', (V.T*U*V).det(),'orthogonal complement probability for wedge',1-(V.T*U*V).det()**2)
