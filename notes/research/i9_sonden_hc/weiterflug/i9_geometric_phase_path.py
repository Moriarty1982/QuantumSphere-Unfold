"""Direct geometric phase along open rays with fixed H349 endpoint comparison."""
from i9_geometric_phase import *
def advance(z,interval,op):
    # The final component integrates Im <state|d state>/<state|state>.
    def rhs(t,u):
        y=u[:-1]
        dy,extra=op(t,y)
        return np.append(dy,(np.vdot(y,dy).imag+extra)/np.vdot(y,y).real)
    sol=solve_ivp(rhs,interval,z,rtol=3e-10,atol=2e-12,method='DOP853',
        max_step=1.2,t_eval=interval[1:])
    assert sol.success
    return sol.y[:,-1]
def flight(z,start,end,side):
    # q=1/(8s^2), t=side*s. Z=W^dagger psi, exact frame connection included.
    def rhs(q,y):
        w=phase(q)
        scale=-side/(2*np.sqrt(8)*q**1.5)
        return scale*w.conj()*(g@(w*y)),np.vdot(y,d*y).real
    z=z.copy()
    z[:-1]*=phase(-start)
    z=advance(z,[start,end],rhs)
    z[:-1]*=phase(end)
    return z
def spatial(z,op,forward):
    # Physical ramp and two centring corrections of D1.
    delta,width=np.pi/2,.6
    M=1j*array(L)+np.sqrt(8)*array(op)
    def rate(t):
        S=expm(delta*t/width*array(G))
        return S@M@adj(S)
    steps=[([0,-width/2],lambda t,y:(M@y,0)),
           ([0,width],lambda t,y:(rate(t)@y,0)),
           ([0,-width/2],lambda t,y:(rate(width)@y,0))]
    for ab,op0 in (steps if forward else reversed(steps)):
        z=advance(z,ab if forward else ab[::-1],op0)
    return z
def trace(q,forward):
    start,ref,h,side=(p,l,A,-1) if forward else (l,p,C,1)
    z=flight(np.append(start,0j),.125,q,side)
    after=spatial(z,h,forward)
    end=flight(after,q,.125,-side)
    out=ports[1]@end[:-1]
    amp=np.vdot(ref,out)
    assert abs(amp)>1e-6
    return out, np.angle(amp)-end[-1].real
def wrapdeg(x):
    return np.degrees(np.angle(np.exp(1j*x)))
q0=np.deg2rad(13.935409198636094)
for n in [8,32,128]:
    result=[]
    for i in [n,n+1]:
        q=q0+2*np.pi*i
        x,r=trace(q,True)
        y,u=trace(q,False)
        result.append(np.array([r,u,u-r]))
        print('turn',i,'HC-',round(abs(coh(gram(x,y))),9),'geometric degrees R,L,L-R',fmt(wrapdeg(result[-1])))
    diff=wrapdeg(result[1]-result[0])
    print('one turn change in degrees',fmt(diff))
assert abs(diff[-1]-360*.28685973)<1
print('PASS')
