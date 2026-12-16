from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np
def prob(mode, sign, w, phase=0, recombine=True):
    qc=QuantumCircuit(7)
    qc.h(0)
    if mode=='one':
        qc.ry(2*np.arccos(np.sqrt(w)),1)
    else:
        qc.ry(2*np.arccos(np.sqrt(w)),1)
        if mode=='matched':qc.cx(1,4)
        elif mode=='mixed':qc.x(4)
    for start in ([1,4] if mode in ('matched','mixed') else [1]):
        block=list(range(start,start+3))
        qc.x(block)
        qc.h(block[-1]);qc.mcx([0]+block[:-1],block[-1]);qc.h(block[-1])
        qc.x(block)
        if sign==2: qc.z(0)
    qc.p(phase,0)
    if recombine:qc.h(0)
    return Statevector.from_instruction(qc).probabilities([0])[0]
for mode in ['one','matched','mixed']:
 for w in [1,0,0.5,0.125]:
    print(mode,w,[round(float(prob(mode,j,w)),6) for j in [1,2]])
for w in (0,0.125,0.5,1):
 for j in (1,2):
    for phi in [0,np.pi/2,np.pi]:
        assert np.isclose(prob('one',j,w,phi), (1+(-1)**(j-1)*(1-2*w)*np.cos(phi))/2)
    assert np.isclose(prob('one',j,w,0,False),0.5)
print('PASS')
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector,partial_trace
import numpy as np
def vis(choice,delta,rel=0):
    def measure(phase):
        qc=QuantumCircuit(7)
        for i in [1,2,3]:
            qc.h(i); qc.cx(i,i+3)
        assert np.allclose(partial_trace(Statevector.from_instruction(qc),[0,4,5,6]).data,np.eye(8)/8)
        qc.h(0)
        if choice:
            qc.x([1,2,3]);qc.h(3);qc.mcx([0,1,2],3);qc.h(3);qc.x([1,2,3])
            if choice==2:qc.z(0)
        qc.p(delta+phase+rel,0); qc.h(0)
        return 2*Statevector.from_instruction(qc).probabilities([0])[0]-1
    return measure(0)+1j*measure(-np.pi/2)
for d in [0,0.73,np.pi/2,np.pi]:
    ref=vis(0,d)
    u,v=[vis(k,d)/ref for k in (1,2)]
    assert np.allclose([u,v],[.75,-.75])
    assert np.isclose(vis(1,d,np.pi)/ref,v)
    print(round(d,3), 'calibrated',round(u.real,6),round(v.real,6))
print('PASS: common phase cancels, extra pi swaps')
