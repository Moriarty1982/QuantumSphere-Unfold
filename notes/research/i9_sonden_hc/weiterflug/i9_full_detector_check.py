"""Independent finite-cutoff check: direct ODEs in OP5 time and spatial coordinate."""
from i9_full_detector import *
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
def timeflight(z,start,end):
    def rhs(t,x):
        return g@x-1j*d*x/(4*t**3)
    sol=solve_ivp(rhs,(start,end),z,rtol=3e-10,atol=2e-12,method='DOP853',t_eval=[end])
    assert sol.success
    return sol.y[:,-1]
def slab(h,forward,delta,width=.6):
    # Direct physical field f'=S(theta) M0 S(-theta) f
    M=1j*array(L)+np.sqrt(8)*array(h)
    def rhs(t,x):
        S=expm(delta*t/width*array(G))
        return (S@M@adj(S)@x.reshape(16,16)).ravel()
    interval=(0,width) if forward else (width,0)
    sol=solve_ivp(rhs,interval,Id.ravel(),method='DOP853',rtol=1e-12,atol=1e-14)
    assert sol.success
    E=expm((-1 if forward else 1)*width/2*M)
    S=expm(delta*array(G))
    left=S@E@adj(S)
    H=sol.y[:,-1].reshape(16,16)
    return left@H@E if forward else E@H@left
# Signed half swap B, implemented by an ancilla and gates.
qc=QuantumCircuit(5)
qc.h(4)
qc.z(4)
for k in range(3):qc.x(k)
qc.h(4)
qc.mcx([0,1,2],4)
qc.h(4)
for k in range(3):qc.x(k)
qc.cx(4,3)
qc.h(4)
def read(z):
    w=Statevector(np.r_[z,np.zeros(16)]/np.linalg.norm(z)).evolve(qc).data.reshape(2,16)
    assert np.allclose(w*np.linalg.norm(z),np.array([P@z for P in ports]))
    return w
wa=slab(A,True,np.pi/2); wb=slab(C,False,np.pi/2)
ra,rb=list(cases())[-1][1:]
print('wall matrix errors',np.linalg.norm(wa-ra),np.linalg.norm(wb-rb))
assert max(np.linalg.norm(wa-ra),np.linalg.norm(wb-rb))<1e-9
for n in [32,128,512]:
    for q in [0,np.pi/2]:
        e=1/np.sqrt(8*(2*np.pi*n+q))
        right=timeflight(wa@timeflight(p,-1,-e),e,1)
        left=timeflight(wb@timeflight(l,1,e),-e,-1)
        x,y=read(right),read(left)
        results=np.array([abs(coh(gram(x[k],y[k]))) for k in [0,1]])
        print('n, phase/pi, eps, HC+ HC-',n,q/np.pi,e,fmt(results))
        # Direct cutoff omits two intervals of length e. Restore the regular
        # charge-preserving evolution there, as in the main calculation.
        gap=expm(e*g0)
        right2=timeflight(gap@wa@gap@timeflight(p,-1,-e),e,1)
        left2=timeflight(adj(gap)@wb@adj(gap)@timeflight(l,1,e),-e,-1)
        x,y=read(right2),read(left2)
        results=np.array([abs(coh(gram(x[k],y[k]))) for k in [0,1]])
        print('with charge-preserving gap evolution',fmt(results))
        if n==512:
            expected=[.008214,.529514] if q==0 else [.454400,.212862]
            assert np.max(abs(results-expected))<.00001
print('PASS')
