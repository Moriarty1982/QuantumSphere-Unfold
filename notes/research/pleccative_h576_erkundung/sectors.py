"""Run here with python sectors.py. Basis and signs from k840."""
from pathlib import Path
from math import pi,exp,sqrt,sin
import sympy as sp
src=Path('../kompensator_neu_h570/k840_test_h570.py').read_text(encoding='utf-8-sig')
ns={}
exec(src.split('Pker =')[0],ns)
def exact(x):
    assert (x==x.astype(int)).all()
    return sp.Matrix(x.astype(int).tolist())
I,B,J,X,C,L,R,H=map(exact,[ns[k] for k in ['I','JB','JL','X','C16','L8','R8']]+[2*ns['G']])
P=[(I+a*B)*(I+b*J)/4 for b in (1,-1) for a in (1,-1)]
assert sum(P,sp.zeros(16))==I and all(p*p==p for p in P)
print('ranks', [p.rank() for p in P])
A,D=P[2:]
assert A.rank()==D.rank()==7 and A*D==sp.zeros(16)
S=A+D
assert (L+R)*S==sp.zeros(16) and H*S==L*S
assert H*H*S==-S and C*A*C==D and H*A==D*H
assert H.T==-H
def off(M): return A*M*D+D*M*A
def rank(ms):
    return sp.SparseMatrix.vstack(*[sp.SparseMatrix(m.reshape(1,256)) for m in ms]).rank()
def report(label,ms):
    print(label,'A<-D, D<-A, combined',rank([A*m*D for m in ms]),rank([D*m*A for m in ms]),rank([off(m) for m in ms]))
report('Klein',[I,B,J,X])
basis=[S,B*S,C*S,L*S]
assert rank(basis)==4
for m in [L,R,C]:
    assert rank(basis+[m*q for q in basis])==4
report('L,R,C algebra on S',basis)
assert (D*H*A).rank()==7 and (A*H*D).rank()==7
print('G: rank each way 7, singular values all 1/2')
assert (D*H*A).T*(D*H*A)==A and (A*H*D).T*(A*H*D)==D
TT=ns['TT']
ops=[exact(TT[i,:,:].T) for i in range(16)]+[exact(TT[:,i,:].T) for i in range(16)]
report('all individual multipliers',ops)
report('all products of two', [x*y for x in ops for y in ops])
for name,b in [('register',.5494056410),('k4',.549417509080936)]:
    phase=98*2*pi*(1/sqrt(3)-exp(-b))
    print(name,'phase, residual, X',phase,phase-.0395773,sin(12*phase))
# Post hoc: separate the multiplication families and test continuous generators
for label,first,second in [('LL',ops[:16],ops[:16]),('RR',ops[16:],ops[16:]),('LR',ops[:16],ops[16:]),('RL',ops[16:],ops[:16])]:
    pairs=[off(x*y) for x in first for y in second]
    print(label,'combined',rank(pairs))
print('skew dimension',rank([off(x*y-(x*y).T) for x in ops for y in ops]))
# Full turn of G on S at 4pi, minus identity at 2pi, inducing identity on End(S).
assert all((-S)*off(x*y)*(-S)==off(x*y) for x in ops for y in ops)
