"""Two arms with orthogonal path tags as in i9_hc_orbit, plus halo-only test."""
from i9_full_detector import *
from scipy.optimize import brentq
def paired(up,um,A1,A2,B1,B2,q):
    # F = (b f, a f), H = (a l, b l), now with complete transport
    x2,y2=amplitudes(up,um,A1,B2,q)
    x1,y1=amplitudes(up,um,B1,A2,q)
    x=np.stack([x1,x2],axis=1); y=np.stack([y1,y2],axis=1)
    return observe(x,y)
def arms(tag,w,rw):
    if tag=='contact':return w,w,rw,rw
    return w,np.linalg.inv(w),np.linalg.inv(rw),rw
def scan():
    for t,up,um in halves(.003125,[1.]):
        for tag,w,rw in cases():
            a,ia,b,ib=arms(tag,w,rw)
            pair=lambda q:paired(up,um,a,ia,b,ib,q)
            print('swapped total,+,-,Q+,Q-,J+,J-',tag,fmt(stats(pair(0))))
            print('uniform swapped',tag,fmt(stats(np.mean([pair(2*np.pi*k/9) for k in range(9)],axis=0))))
            for q in [0,np.pi/2]:
                # Test the two initial pure core channels as marks, in opposite arms.
                u=phase(q)
                x=up@(u.conj()[:,None]*a*u)@adj(um)@Y
                y=um@(u.conj()[:,None]*ib*u)@adj(up)@Y
                if tag=='sharp-f':
                    assert np.linalg.norm(halo@x)+np.linalg.norm(halo@y)<1e-8
                    print('sharp-f has no core-to-halo marks')
                    continue
                for sign,P in zip([1,-1],ports):
                    O=P@halo
                    c=[coh(gram(O@x[:,i],O@y[:,i])) for i in [0,1]]
                    print('halo R,V,equal-weight diagnostic',tag,q/np.pi,sign,fmt([abs(c[0]),abs(c[1]),abs(c[1]-c[0])/2]))
            if tag=='P2-quarter':
                froot=lambda q:stats(observe(*amplitudes(up,um,a,ib,q)))[2]-.5
                root=brentq(froot,0,np.pi/4)
                print('post-hoc crossing in HC-, phase/pi',root/np.pi,'values',fmt(stats(observe(*amplitudes(up,um,a,ib,root)))))
                assert abs(froot(root))<1e-10
    print('PASS')
if __name__=='__main__':scan()
