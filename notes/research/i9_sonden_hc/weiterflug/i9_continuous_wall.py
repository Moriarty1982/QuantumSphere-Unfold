"""I9 continuous spatial wall pulled back onto H512 time. Exploratory, not a derived action."""
from i9_full_detector import *
from scipy.integrate import quad
from scipy.special import erf
R=array(L).real
Z=array(K*K.T).real
assert D*K==s.zeros(16,2) and D**2==I-K*K.T
assert D*G==-G*D and L**2==-I and G.T==-G
assert D*B==-B*D
assert (D*G-G*D).rank()==14
assert K.T*G*K==-3*K.T*L*K/2
mask=(d[:,None]==d)
assert np.allclose(array(G)*mask,Z@array(G)@Z)
assert np.allclose(g0,g*mask)
# h=half transit time. P3, P4 use finite windows of four widths per side.
depth=.6
delta=np.pi/2
arc=quad(lambda u:np.hypot(1,3*u*u),0,1,epsabs=1e-13)[0]
scenarios=[('free',1.,0),('P2-slow',.5,2),('P2',1.,2),('P2-fast',2.,2),
           ('P2-arc',arc,2),('P3',1.,3),('P4',1.,4),('P3-arc',arc,3),('P4-arc',arc,4)]
h0=np.array([depth/(2*v) for _,v,_ in scenarios])
speed=np.repeat([v if kind else 0 for _,v,kind in scenarios],2)
kind=np.repeat([kind for _,v,kind in scenarios],2)
h=np.repeat(h0,2)
sg=np.tile([1,-1],len(scenarios))
inputs=np.tile(np.stack([p,l]),(len(scenarios),1))
kk=np.where(np.diag(Z)>0,-1.5,.5)
M=np.tile(np.stack([1j*R+np.sqrt(8)*array(A),1j*R+np.sqrt(8)*array(C)]),(len(scenarios),1,1))
def angle(u):
    v=u*sg
    shape=np.where(kind==3,np.tanh(4*v)/np.tanh(4),np.where(kind==4,erf(4*v)/erf(4),v))
    return delta*(1+shape)/2
def local(u):
    # physical field equation: the derivative term cancels the frame derivative.
    th=angle(u)[:,None]*kk
    S=np.cos(th)[:,:,None]*Id+np.sin(th)[:,:,None]*R
    return (sg*speed)[:,None,None]*(S@M@S.transpose(0,2,1))
H0=sg[:,None,None]*g+local(0)
assert np.max(np.abs(local(0)))<10
def propagate(y,span):
    def rhs(u,x):
        w=np.exp(1j*d[None,:]/(8*(h*u)[:,None]**2))
        z=x.reshape(-1,16)*w
        v=sg[:,None]*(z@g.T)+(local(u)@z[:,:,None])[:,:,0]
        return (w.conj()*v*h[:,None]).ravel()
    sol=solve_ivp(rhs,span,y.ravel(),method='DOP853',rtol=3e-10,atol=3e-12,t_eval=span[1:])
    assert sol.success
    return sol.y[:,-1].reshape(-1,16)

def outside(x,incoming):
    out=x.copy()
    for a0 in np.unique(h):
        ix=h==a0
        y=x[ix]
        def rhs(u,v):
            w=phase(1/(8*u*u))
            return (sg[ix,None]*((v.reshape(-1,16)*w)@g.T)*w.conj()).ravel()
        span=(-1,-a0) if incoming else (a0,1)
        sol=solve_ivp(rhs,span,y.ravel(),method='DOP853',rtol=3e-11,atol=3e-13,t_eval=span[1:])
        assert sol.success
        out[ix]=sol.y[:,-1].reshape(-1,16)
    return out
def run(cut,alpha=0):
    y=outside(inputs*phase(-1/8),True)
    y=propagate(y,(-1,-cut))
    step=np.stack([expm(cut*t*(m*mask)) for m,t in zip(H0,h)])
    mid=(step@y[:,:,None])[:,:,0]
    z=(step@(mid*phase(alpha))[:,:,None])[:,:,0]
    z=propagate(z,(cut,1))
    end=outside(z,False)*phase(1/8)
    return mid,end
def report(cut,alpha=0):
    mid,out=run(cut,alpha)
    print('cut, matching phase',cut,alpha)
    print('case duration | core fraction R,L | full HC+ HC- | largest D-sector weight R,L')
    data=[]
    for i,(tag,_,_) in enumerate(scenarios):
        x,y=out[2*i:2*i+2]
        weights=np.abs(mid[2*i:2*i+2])**2
        w=weights@np.stack([d==j for j in [-1,0,1]],axis=1)
        w/=w.sum(axis=1)[:,None]
        vals=stats(observe(x,y))[:3]
        print(tag,round(2*h0[i],7) if i else 0,fmt(w[:,1]),fmt(vals),fmt(w.max(axis=1)))
        assert w.max() < .9 and vals.max()<.4
        data.append(vals)
    return np.array(data)
if __name__=='__main__':
    print('H349 length',2*arc,'illustrative travel for depth .6 over time 2',depth/arc)
    print('norm of D, rank',np.linalg.norm(array(D),2),D.rank())
    first=report(.06)
    second=report(.03)
    assert abs(first-second).max()<2e-4
    print('largest change',abs(first-second).max())
