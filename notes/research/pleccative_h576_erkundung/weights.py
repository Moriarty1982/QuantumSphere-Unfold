"""Run python weights.py. Exact operators from the validated prefix of sectors.py."""
from pathlib import Path
from qiskit.quantum_info import Operator, Kraus, SuperOp
import numpy as np
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
assert B*S==A-D and X*S==D-A and J*S==-S
assert C*B*S*C==-B*S
assert A*H*A==D*H*D==sp.zeros(16)
assert H*B*S==-B*H*S
# Matrix units from both output/input orders. Avoid choosing normalized square roots.
def units(a,d):
    for u in a.columnspace():
        for v in d.columnspace():
            yield u*v.T
def weight(g,m):
    return (g*m-m*g)/2
def channel(g,m):
    return (m+g*m*g)/2
rows=[]
for out,inp,q in [(A,D,1),(D,A,-1)]:
    for m in units(out,inp):
        assert weight(B,m)==q*m and weight(X,m)==-q*m
        assert weight(J,m)==sp.zeros(16)
        assert weight(B,weight(B,m))==m
        assert weight(B,C*m*C)==-q*C*m*C
        assert channel(B,m)==channel(X,m)==sp.zeros(16)
        assert channel(J,m)==m
        assert m+B*m*B+J*m*J+X*m*X==sp.zeros(16)
        g=(H*m-m*H)/2
        assert g!=sp.zeros(16) and A*g*D+D*g*A==sp.zeros(16)
        rows.append(q)
assert rows.count(1)==rows.count(-1)==49
print('directions',rows.count(1),rows.count(-1),'G sends all units into diagonal blocks')
for label,w in [('ordinary',lambda q:1),('B',lambda q:q),('X',lambda q:-q),
                ('B square',lambda q:q*q),('select A output',lambda q:int(q==1))]:
    print(label,sum(w(q)*q for q in rows))
# q is the postulated phase charge; it is not derived from G.
z=sp.symbols('z',nonzero=True)
assert sp.prod(z**q for q in rows)==1
assert sp.prod((z**q)**q for q in rows)==z**98
print('det, ratio, normalized signed generator',1,z**98,sp.Rational(sum(q*q for q in rows),len(rows)))
# Qiskit uses column vectorization. B=Z on the paired two-sector label.
Z=Operator.from_label('Z').data
Id=np.eye(2)
meas=Kraus([(Id+Z)/2,(Id-Z)/2])
assert meas.is_cptp()
for a in [0,.0004039641200843578,.7]:
    U=Operator(np.diag(np.exp(1j*a*np.array([1,-1])/2)))
    assert np.allclose(SuperOp(meas).data@SuperOp(U).data,SuperOp(meas).data)
    assert np.allclose(SuperOp(U).data@SuperOp(meas).data,SuperOp(meas).data)
print('Qiskit: sector phase erased before or after dephasing at 3 angles')
