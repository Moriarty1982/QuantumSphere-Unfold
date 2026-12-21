"""Independent readout check using Qiskit, from the project root."""
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
from scipy.linalg import polar
from i9_full_detector import halves
def hc(qc,first,anc):
    # B exchanges halves, with a minus when any of the low three bits is nonzero.
    qc.h(anc)
    qc.z(anc)
    for k in range(first,first+3):qc.x(k)
    qc.h(anc);qc.mcx(list(range(first,first+3)),anc);qc.h(anc)
    for k in range(first,first+3):qc.x(k)
    qc.cx(anc,first+3);qc.h(anc)
def reduced(state,bit):
    # Avoid forming the full density matrix.
    x=state.data.reshape((-1,2,2**bit))
    return 2*np.vdot(x[:,1,:],x[:,0,:])
def bellrun(up,um,record):
    M=np.zeros((2,16,16),complex)
    M[0,0,8]=M[0,8,0]=.5
    M[1,0,8]=M[1,8,0]=.25
    M[1,0,0]=-np.sqrt(3)/4
    M[1,8,8]=np.sqrt(3)/4
    # q8: conditional input, q4..7: right, q0..3: left
    initial=Statevector(np.pad(M.ravel(),(0,8192-512)))
    qc=QuantumCircuit(13)
    if record:
        hc(qc,4,9);hc(qc,0,10)
    qc.unitary(up,[4,5,6,7])
    qc.unitary(um,[0,1,2,3])
    hc(qc,4,12);hc(qc,0,11)
    result=initial.evolve(qc)
    assert np.isclose(reduced(result,8),.5)
    print('center HC record',record,'control coherence after detectors',reduced(result,8))
    for label,branch in zip(['++','+-','-+','--'],result.data.reshape(4,4,2,256)):
        a,b=branch[:,0,:],branch[:,1,:]
        val=np.vdot(a,b)/np.linalg.norm(a)/np.linalg.norm(b)
        print(label,round(abs(val),8))
        if not record:assert np.isclose(abs(val),.8295585 if label[0]==label[1] else .1000298,atol=2e-6)
def experimentA(record,stop):
    # Each pointer in its HC basis; two equal increments on model A.
    qc=QuantumCircuit(5)
    qc.h(0)
    for i in [1,2]:
        qc.ry(np.pi/4,i);qc.cry(-np.pi/2,0,i)
        if record:qc.cx(i,i+2)
        if not stop:
            qc.ry(np.pi/4,i);qc.cry(-np.pi/2,0,i)
    return 2*partial_trace(Statevector.from_instruction(qc),[1,2,3,4]).data[0,1]
for record in [False,True]:
    for stop in [False,True]:
        val=experimentA(record,stop)
        print('Model A, center HC record',record,'external stop',stop,'coherence',round(val.real,8))
        assert np.isclose(val,.5 if stop else .25 if record else 0)
_,up,um=next(halves(.00625,[1.]))
for record in [False,True]:
    bellrun(polar(up)[0],polar(um)[0],record)
print('PASS')
