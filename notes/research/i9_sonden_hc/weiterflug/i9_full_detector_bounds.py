"""Numerical phase envelopes at fixed H512 matrices. No bound on roundoff or ODE error."""
from i9_full_detector import *
def pairgram(up,um,h,k,q):
    u=phase(q)
    x=up@(u.conj()[:,None]*h*u)@adj(um)@np.column_stack([p,Y])
    y=um@(u.conj()[:,None]*k*u)@adj(up)@np.column_stack([l,Y])
    return np.array([[gram(P@x[:,0],P@y[:,0])]+[gram(P@halo@x[:,i],P@halo@y[:,i]) for i in [1,2]] for P in ports])
def bound(g):
    # norm product and squared numerator each have harmonics -8...8
    values=np.stack([(g[...,0]*g[...,1]).real,abs(g[...,2])**2],axis=-1)
    co=np.fft.fft(values,axis=0)/17
    freq=np.rint(np.fft.fftfreq(17)*17).astype(int)
    N=65536
    big=np.zeros((N,)+co.shape[1:],complex)
    big[freq]=co
    grid=(np.fft.ifft(big,axis=0)*N).real
    err=(np.pi/N)**2/2*np.tensordot(freq**2,abs(co),axes=1) # linear interpolation error <= step^2 max|f''|/8
    DL,NL=np.moveaxis(grid-err,-1,0)
    DU,NU=np.moveaxis(grid+err,-1,0)
    assert np.min(DL)>0
    return np.sqrt(np.maximum(0,(NL/DU).min(axis=0))),np.sqrt((NU/DL).max(axis=0))
for t,up,um in halves(.003125,[1.]):
    for name,h,k in cases():
        if name=='sharp-f':continue
        samples=np.array([pairgram(up,um,h,k,2*np.pi*i/17) for i in range(17)])
        lo,hi=bound(samples)
        for i in range(2):
            print(name,'+-'[i],'(direct,R,V) lo',fmt(lo[i]),'hi',fmt(hi[i]))
        assert np.max(hi[:,1])<.8 and (name=="contact" or np.min(lo[:,2])>.25)
print('PASS')
