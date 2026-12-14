"""Run python euler.py in this folder. Vertex indices 0..n-1=A, n..2n-1=D."""
from math import factorial,pi,exp,sqrt,sin
from itertools import permutations
import sympy as sp
import numpy as np
from qiskit.quantum_info import Operator, Statevector

def arcs(n):
    return {(i,j) for i in range(2*n) for j in range(2*n) if (i<n)!=(j<n)}

def tour(n):
    return [x for j in range(n) for i in range(n) for x in (i,n+(i+j)%n)]+[0]

def count_small(n):
    def dfs(v,left):
        if not left: return int(v==0)
        return sum(dfs(b,left-{(a,b)}) for a,b in left if a==v)
    return dfs(n,arcs(n)-{(0,n)})

for n in (1,2,3,7):
    path=tour(n)
    pairs=list(zip(path,path[1:]))
    assert len(pairs)==2*n*n and set(pairs)==arcs(n)
    lap=n*sp.eye(2*n)
    for i,j in pairs: lap[i,j]=-1
    trees=lap[1:,1:].det()
    assert trees==n**(2*n-2)
    total=trees*factorial(n-1)**(2*n)
    if n<=3: assert total==count_small(n)
    print(n,'trees',trees,'fixed-first tours',total)
print('A0 returns', [i for i in range(1,len(path)) if path[i]==0])
print('tour', ' '.join(('AD'[v//n]+str(v%n)) for v in path))
# An equivariant deterministic local successor of A0 -> D0 must pick A0.
stable=[p for p in permutations(range(n)) if p[0]==0]
assert [i for i in range(n) if all(p[i]==i for p in stable)]==[0]
print('stabilizer size',len(stable),'only fixed next index 0')
q=[1 if j<n else -1 for i,j in pairs]
print('charges inverse, common, signed',sum(q),len(q),sum(a*a for a in q))
assert sum(q)==0 and len(q)==sum(a*a for a in q)==98
# Force a complete sector flip at every step. The 7-index permutation is external.
J=np.array([[0,-1],[1,0]],complex)
for label,b in [('register',.549405641),('k4',.549417509080936)]:
    w=2*pi*(1/sqrt(3)-exp(-b))
    U=np.diag(np.exp(.5j*w*np.array([1,-1])))
    F=Operator(J@U)
    assert np.allclose(F.power(2).data,-np.eye(2))
    assert np.allclose(F.power(98).data,-np.eye(2))
    v=Statevector.from_label('+')
    assert v.evolve(F.power(98)).equiv(v)
    assert v.evolve(Operator(np.exp(98j*w)*np.eye(2))).equiv(v)
    print(label,'signed angle',98*w,'signed readout pA(N+)',(1-sin(98*w))/2,'forced flip: -I')
# Post hoc: matrix units versus a cyclic edge register with a separate phase label.
M=np.eye(2*n,dtype=int)
for i,j in pairs:
    E=np.zeros_like(M)
    E[j,i]=1
    M=E@M
assert np.array_equal(M,np.diag([1]+[0]*(2*n-1)))
print('matrix unit product rank',np.linalg.matrix_rank(M))
for name,b in [('register',.549405641),('k4',.549417509080936)]:
    w=2*pi*(1/sqrt(3)-exp(-b))
    for mode,charges in [('inverse',q),('same',[1]*len(q))]:
        # Ordered edge states in the given tour, separate N+ qubit
        state=np.zeros((len(q),2),complex)
        state[0]=[1/sqrt(2),1j/sqrt(2)]
        for step in range(1,len(q)+1):
            state=np.roll(state*np.exp(.5j*w*np.outer(charges,[1,-1])),1,axis=0)
            assert np.isclose(np.linalg.norm(state[0]),int(step==len(q)))
        p=Statevector(state[0]).evolve(Operator((np.eye(2)+J)/sqrt(2))).probabilities()[0]
        assert abs(p-(1-sin(sum(charges)*w))/2)<1e-12
        print(name,mode,'separate phase label pA',p)
