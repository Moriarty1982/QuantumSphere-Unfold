"""Run python corestore.py. Integer contractions, with sqrt(2) per direction omitted."""
from pathlib import Path
from itertools import permutations
from collections import Counter
import numpy as np
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
exec(Path('euler.py').read_text(encoding='utf-8-sig').split('for n in (1,2,3,7):')[0])
E=np.eye(16,dtype=int)
TT=ns['TT'].astype(int)
def mul(x,y): return np.einsum('i,j,ijk->k',x,y,TT)
V=np.array(2*A,dtype=int)[:,1:8].T
W=V@np.array(H.T,dtype=int)
dirs=np.vstack((V,W))
assert np.array_equal(dirs@dirs.T,2*np.eye(14))
K=E[[0,8]]
def apply(x,y,k,order,side):
    a,b,c=([x,y,k][j] for j in order)
    return mul(mul(a,b),c) if side==0 else mul(a,mul(b,c))
classes=Counter()
for order in permutations(range(3)):
    for side in range(2):
        data=Counter()
        for i,j in arcs(7):
            x,y=dirs[i],dirs[j]
            M=np.column_stack([apply(x,y,k,order,side) for k in K])
            assert np.array_equal(M.T@M,4*np.eye(2))
            assert all((row%8)==((i%7+1)^(j%7+1)) for row in np.nonzero(M)[0])
            core=K@M
            data[tuple(map(int,core.flat))]+=1
        classes[tuple(sorted(data.items()))]+=1
for shape,count in classes.items(): print('forms',count,'twice core matrix : edges',shape)
print('direct products (twice)',Counter(tuple(map(int,K@mul(dirs[j],-dirs[i]))) for i,j in arcs(7)))
def step(i,j):
    M=np.column_stack([mul(dirs[j],mul(-dirs[i],k)) for k in E])
    assert np.all(M%2==0)
    T=M//2
    assert np.array_equal(T.T@T,E) and np.array_equal(T@dirs[i],dirs[j])
    return T
def check(path):
    M=E.copy()
    for i,j in zip(path,path[1:]):
        T=step(i,j)
        assert np.array_equal(T.T,step(j,i))
        M=T@M
    assert np.array_equal(M@dirs[path[0]],dirs[path[0]])
    assert np.array_equal(M@K.T,K.T@(K@M@K.T))
    return K@M@K.T
path=tour(7)
print('tour',check(path).tolist(),'reverse',check(path[::-1]).tolist())

# Post hoc: carry K by left multiplication. F below is sqrt(2) times the isometry.
from qiskit.quantum_info import Statevector, Operator
from math import cos
F=[np.column_stack([mul(x,k) for k in K]) for x in dirs]
h=np.array(H,dtype=int)
bmat=np.array(B,dtype=int)
r=np.array([[0,-1],[1,0]])
for i,x in enumerate(dirs):
    Lx=np.column_stack([mul(x,k) for k in E])
    assert np.array_equal(Lx@Lx,-2*E)
    assert np.array_equal(F[i].T@F[i],2*np.eye(2))
    assert np.array_equal(h@F[i],-F[i]@r)
    assert np.array_equal(bmat@F[i],(1 if i<7 else -1)*F[i]@np.diag([1,-1]))
for i,j in arcs(7):
    assert np.array_equal(step(i,j)@F[i],F[j])
assert np.array_equal(K@bmat@K.T,np.array([[0,1],[1,0]]))
print('14 encodings, 98 intertwining checks exact')
for label,b in [('register',.549405641),('k4',.549417509080936)]:
    w=2*pi*(1/sqrt(3)-exp(-b))
    for mode in ('U','G','G_reciprocal'):
        M=F[0]/sqrt(2)
        for i,j in zip(path,path[1:]):
            M=step(i,j)@M
            if mode=='U':
                M=cos(w/2)*M+1j*sin(w/2)*bmat@M
            else:
                dt=w if mode=='G' or j<7 else -w
                M=cos(dt/2)*M+sin(dt/2)*h@M
        Q=F[0].T@M/sqrt(2)
        t=98*w if mode=='G' else 0
        assert np.allclose(Q,np.eye(2)*cos(t/2)-r*sin(t/2),rtol=0,atol=1e-12)
        p=Statevector(Q[:,0]).expectation_value(Operator.from_label('X')).real/2+.5
        assert abs(p-(1-sin(t))/2)<1e-12
        print(label,mode,'decoded rotation',-t/2,'p(B+ | input 1)',p)
