"""Run from this directory. Reuse only H576 definitions before its first experiment."""
from pathlib import Path
from itertools import product, permutations
from qiskit.quantum_info import Statevector, DensityMatrix, Operator
src = Path('../marken_kopien_h576/k849_test_h576.py').read_text(encoding='utf8')
def load_h576():
    namespace = {}
    exec(src.split("WL = wordlist")[0], namespace)
    return namespace
globals().update({k:v for k,v in load_h576().items() if not k.startswith("_")})

# e_i cos A + e_(8+i) sin A times the analogous j factor.
# Recover the two angle signs and check all four coefficients by bilinearity.
rules = {}
for i,j in product(range(8),repeat=2):
    k = i ^ j
    s = int(TT[i,j,k])
    u,v = int(TT[i+8,j,k+8])*s,int(TT[i,j+8,k+8])*s
    assert abs(s*u*v)==1
    for a,b in product(range(2),repeat=2):
        assert np.array_equal(TT[i+8*a,j+8*b],s*[1,u,v,-u*v][a+2*b]*E[k+8*(a^b)])
    rules[i,j] = u,v

def phase(idx,tr):
    letters = iter(idx)
    def rec(t):
        if t=='x':
            a=next(letters)
            return 1<<a,tuple(int(a==j) for j in range(3))
        i,x=rec(t[0])
        j,y=rec(t[1])
        u,v=rules[i,j]
        return i^j,tuple(u*a+v*b for a,b in zip(x,y))
    return rec(tr)

for (i,j),signs in rules.items():
    expected=(1,1) if j==0 else (-1,1) if i in (0,j) else (-1,-1)
    assert signs==expected
print("64 phase rules verified")
for full in (False,True):
    counts=Counter()
    for idx,ti,tr in wordlist((2,4,6),alltrees=full):
        k,n=phase(idx,tr)
        if k: continue
        assert all(x%2==0 for x in n) and sum(n)%6==0
        if sum(n):
            assert n in [(2,)*3,(-2,)*3]
            key='diagonal '+str(sum(n))
        else:
            assert n==(0,0,0) or sorted(n)==[-2,0,2]
            key=str(60*(sum(i*x//2 for i,x in enumerate(n))%3))
        counts[key]+=1
        for d in (np.pi/12,np.pi/12-PHI):
            F=fields(d)
            a=angle(ev(tr,[F[i] for i in idx]))
            pred=float(key) if not sum(n) else -sum(n)*deg(d)
            assert abs((a-pred+90)%180-90)<1e-8
    print('all trees',full,counts,total:=sum(counts.values()))
    assert total==(7794 if full else 414)

# J_L = L8^-1 R8 is identity on the core.
ops=[np.eye(2),JB,C16,L8.T@R8]
ops=[Operator(g if g.shape==(2,2) else g[np.ix_(KI,KI)]) for g in ops]
checks=0
for t in range(6):
    def state(j):
        a=j*np.pi/3
        return Statevector([np.cos(a),np.sin(a)])
    for op in ops:
        x,y=[state(j).evolve(op) for j in (t,t+3)]
        assert np.allclose(DensityMatrix(x).data,DensityMatrix(y).data)
        checks+=1
    assert np.allclose(state(t).evolve(ops[1]).expectation_value(ops[1]),np.sin(2*t*np.pi/3))
print('equal projector pairs',checks,'JB eigenrays in hexagon: 0')
assert all(abs(np.sin(2*t*np.pi/3))<.999 for t in range(6))

# Quaternion conjugation, all coordinates scaled by 2.
units=[tuple(s*2*int(i==j) for j in range(4)) for i in range(4) for s in (-1,1)]
units+=list(product((-1,1),repeat=4))
maps=set()
for a,b,c,d in units:
    v=np.array([b,c,d])
    M=(a*a-v@v)*np.eye(3,dtype=int)+2*np.outer(v,v)+2*a*np.array([[0,-d,c],[d,0,-b],[-c,b,0]])
    assert np.all(M%4==0)
    M=M//4
    assert np.array_equal(M.T@M,np.eye(3))
    maps.add(tuple(M.flat))
P={tuple(np.abs(np.reshape(m,(3,3))).argmax(axis=0)) for m in maps}
assert len(maps)==12 and len(P)==3
for p in P:
    assert all((p[i]-p[j]-i+j)%3==0 for i,j in product(range(3),repeat=2))
assign=list(permutations(range(3)))
fixed=[f for f in assign if all(f[p[i]]==f[i] for p in P for i in range(3))]
print('units, maps, cycles, equivariant bijections',len(units),len(maps),len(P),len(fixed))
assert not fixed



# Post hoc: dynamic programming over all ordered trees, retaining index and phase.
D={1:Counter({(1<<j,tuple(int(i==j) for i in range(3))):1 for j in range(3)})}
for length in range(2,11):
    out=D[length]=Counter()
    for left in range(1,length):
        for (i,x),cx in D[left].items():
            for (j,y),cy in D[length-left].items():
                r,s=rules[i,j]
                z=tuple(r*a+s*b for a,b in zip(x,y))
                out[i^j,z]+=cx*cy
    hist=Counter()
    for (k,z),count in out.items():
        assert sum(z)%3==int(k!=0)
        if k: continue
        assert all(a%2==0 for a in z)
        hist[sum(z)//6,(z[1]//2+z[2])%3]+=count
    if hist: print(length,sum(hist.values()),sorted(hist.items()))
