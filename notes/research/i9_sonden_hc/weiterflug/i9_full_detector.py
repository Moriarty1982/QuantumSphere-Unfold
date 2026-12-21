"""Open opposite arms, H512 halves and H561 insertion. Run at repository root."""
import contextlib, io, sys
sys.path.insert(0,"notes/research/i9_sonden_hc")
with contextlib.redirect_stdout(io.StringIO()):
    from i9_halo_frame import K,L,G,D,I,s,left,Q,T,B,f
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
def array(m):
    return np.array(m,dtype=complex)
def adj(m):
    return m.conj().T
Id=array(I)
A,C=[L*(left(1)+j*left(2))*G/s.sqrt(2) for j in [1,-1]]
d=np.array(D.diagonal(),float).ravel()
g=array(T)/np.sqrt(15)
g0=g*(d[:,None]==d)
p=array(f).ravel()
l=array(L*f).ravel()
Y=array(K*s.Matrix([[-1,1],[1,1]])/s.sqrt(2))
ports=[array((I+j*B)/2) for j in [1,-1]]
halo=array(Q)
def phase(q):
    return np.exp(1j*q*d)
def halves(e,times):
    def rhs(t,y):
        w=phase(1/(8*t*t))
        h=w.conj()[:,None]*g*w
        return (np.array([h,-h])@y.reshape(2,16,16)).ravel()
    init=np.array([expm(sign*e*g0) for sign in [1,-1]],complex)
    sol=solve_ivp(rhs,(e,max(times)),init.ravel(),method='DOP853',rtol=2e-10,atol=2e-12,t_eval=times)
    assert sol.success
    for t,y in zip(times,sol.y.T):
        up,um=phase(1/(8*t*t))[:,None]*y.reshape(2,16,16)
        assert max(np.linalg.norm(adj(z)@z-Id) for z in [up,um])<1e-8
        yield t,up,um
def ramp(h,width=.6,delta=1.2,k2=5,center=True):
    # k830 W2, f basis. Physical wall parameter is spatial, not H512 time.
    M=1j*array(L)+np.sqrt(k2)*array(h)
    E=expm(-M*width/2) if center else Id
    return expm(delta*array(G))@E@expm(width*M-delta*array(G))@E
def cases():
    yield 'contact',array(A),array(C)
    yield 'sharp-f',Id,Id
    for tag,h in [('P2-D1',{}),('P2-D2',dict(center=False)),('P2-quarter',dict(delta=np.pi/2,k2=8))]:
        yield tag,ramp(A,**h),np.linalg.inv(ramp(C,**h))
def amplitudes(up,um,a,b,q):
    # W(q) on the incoming shell, W(q)^dagger on the outgoing shell.
    u=phase(q)
    def insert(h):return u.conj()[:,None]*h*u
    return up@insert(a)@adj(um)@p,um@insert(b)@adj(up)@l
def gram(x,y):
    return np.array([np.vdot(x,x),np.vdot(y,y),np.vdot(x,y)])
def coh(v):
    assert min(v[:2].real)>1e-14
    return v[2]/np.sqrt(v[0].real*v[1].real)
def observe(x,y):
    H=[gram(P@x,P@y) for P in ports]
    total=gram(x,y)
    assert np.allclose(sum(H),total)
    return np.array([total]+H+[gram(P@halo@x,P@halo@y) for P in ports]+[gram(P@x,P@array(L)@y) for P in ports])
def stats(gs):
    return np.array([abs(coh(v)) for v in gs])
def fmt(z):
    return ' '.join('%.8f'%t for t in z)
def check():
    for h in [A,C]:
        print('commutator rank', (D*h-h*D).rank())
        assert (D*h-h*D).rank()==8
    print('columns: both HC+ HC- QHC+ QHC- L-aligned+ L-aligned-')
    for eps in [.0125,.00625,.003125]:
        for t,up,um in halves(eps,[.5,1.]):
            for tag,a,b in cases():
                gs=lambda q: observe(*amplitudes(up,um,a,b,q))
                base=gs(0)
                print('limit A',eps,t,tag,fmt(stats(base)))
                if eps!=.003125 or t!=1:continue
                for q in [np.pi/4,np.pi/2,np.pi]:
                    print('phase/pi',q/np.pi,tag,fmt(stats(gs(q))))
                # Exact uniform Gram average for the finite Fourier degree <=4.
                mean=np.mean([gs(2*np.pi*k/9) for k in range(9)],axis=0)
                assert np.allclose(mean,np.mean([gs(2*np.pi*k/16) for k in range(16)],axis=0))
                print('uniform',tag,fmt(stats(mean)))
                print('complex values at zero',tag,np.round([coh(v) for v in base[:3]],8))
                print('relative HC+ weights at zero',tag,fmt((base[1,:2]/base[0,:2]).real))
                print('D comm norm',tag,np.linalg.norm(array(D)@a-a@array(D)))
                if tag=='sharp-f':
                    assert np.allclose(base,mean)
    print('PASS')
if __name__=='__main__':check()
