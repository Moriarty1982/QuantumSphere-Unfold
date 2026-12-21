"""H349 seam and detector phases. Run python -B notes/research/i9_sonden_hc/weiterflug/i9_geometric_phase.py."""
from i9_full_detector import *
from scipy.optimize import brentq
assert L**2==-I and L*D==-D*L and L*B==-B*L
assert D*f==f and D*L*f==-L*f and (f.T*L*f)[0]==0
assert all(((I+j*B)/2)*L==L*((I-j*B)/2) for j in [1,-1])
z=s.symbols('z',nonzero=True)
def W(z):
    return s.diag(*[z**v for v in D.diagonal()])
assert (L*W(z))**2==-I
assert W(1/z)*L*W(z)==L*W(z**2)
print('Exact: (L W)^2=-I; L W(z^2)=W(1/z)L W(z); HC ports interchanged')
print('D cycle on f,Lf: geometric phase zero')
def unit(x):
    return x/np.linalg.norm(x)
def charge(x):
    y=unit(x)
    return np.vdot(y,d*y).real
def winding(up,um,h,k,q):
    # Incident states in the interaction picture and normalized outgoing states.
    w=phase(q)
    u=adj(um)@p; v=adj(up)@l
    u2=w.conj()*(h@(w*u));v2=w.conj()*(k@(w*v))
    return np.array([charge(u),charge(u2),charge(v),charge(v2)])
def all_roots(vec,port):
    def residual(q):
        x,y=vec(q)
        g1,g2,s0=gram(port@x,port@y)
        return (4*abs(s0)**2-g1*g2).real
    coeffs=np.fft.fft([residual(2*np.pi*i/17) for i in range(17)])/17
    roots=np.roots(np.roll(coeffs,8)[::-1])
    qs=sorted(np.angle(z)%(2*np.pi) for z in roots if abs(abs(z)-1)<1e-6)
    for q in qs:
        assert abs(residual(q))<1e-9
        x,y=vec(q)
        assert abs(abs(coh(gram(port@x,port@y)))-.5)<1e-9
    return np.degrees(qs)
def closure_limit(vec):
    # Squared overlap of output with the H349-identified source, both arms
    def pairs(q):
        x,y=vec(q)
        return np.array([[abs(np.vdot(ref,t))**2,np.vdot(t,t).real] for ref,t in [(l,x),(p,y)]])
    N=16384
    c=np.fft.fft([pairs(2*np.pi*k/9) for k in range(9)],axis=0)/9
    ks=np.rint(np.fft.fftfreq(9)*9).astype(int)
    buf=np.zeros((N,2,2),complex);buf[ks]=c
    table=(np.fft.ifft(buf,axis=0)*N).real
    err=(np.pi/N)**2/2*np.tensordot(ks**2,abs(c),axes=1)
    assert (table[:,:,1]>err[:,1]).all()
    return ((table[:,:,0]+err[:,0])/(table[:,:,1]-err[:,1])).max(axis=0)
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
def run():
    _,h,k=list(cases())[-1]
    for eps in [.0125,.00625,.003125]:
        _,up,um=next(halves(eps,[1.]))
        vec=lambda q: amplitudes(up,um,h,k,q)
        root=brentq(lambda q:stats(observe(*vec(q)))[2]-.5,0,np.pi/4)
        print('eps',eps,'q_fit deg',np.degrees(root))
        for q in [0,root,np.pi/2]:
            m=winding(up,um,h,k,q)
            turns=m[1::2]-m[::2]
            print('q deg',round(np.degrees(q),8),'D in-out R,L',fmt(m),'geometric winding fractions R,L,L-R',fmt([*turns,turns[1]-turns[0]]))
        if eps!=.003125:continue
        print('H349 ray fidelity upper envelopes',closure_limit(vec))
        print('q roots minus',all_roots(vec,ports[1]))
        print('q roots minus, L aligned',all_roots(lambda q:(vec(q)[0],array(L)@vec(q)[1]),ports[1]))
        for deg in [0,np.degrees(root),15,45,90]:
            x,y=vec(np.radians(deg))
            print('q deg',deg,'common(+,-), aligned(+,-)',fmt(stats(observe(x,y))[[1,2,5,6]]),
                  'H349 endpoint fidelities',fmt([abs(np.vdot(l,unit(x)))**2,abs(np.vdot(p,unit(y)))**2]))
        sampled=np.array([observe(*vec(2*np.pi*i/17)) for i in range(17)])
        low,high=bound(sampled)
        print('aligned HC- interval',low[-1],high[-1])
        assert high[-1]<.5
        for deg in all_roots(vec,ports[1]):
            mu=winding(up,um,h,k,np.radians(deg))
            jumps=360*(mu[1::2]-mu[::2])
            print('root deg',deg,'limiting changes R,L,L-R',*jumps,jumps[1]-jumps[0])
        assert np.all(closure_limit(vec)<1)
    print('PASS')
if __name__=='__main__':run()
