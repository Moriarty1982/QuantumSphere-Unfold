"""Direct finite-interval cross-check without interaction-picture propagation."""
from i9_continuous_wall import *
from scipy.optimize import brentq
# No D component in the H561 generator in either basis.
for m in (T,L,G,A,C):
    assert s.trace(D*m)==0
for m in (A,C):
    # S is block diagonal, so a change of G frame preserves the off-axis blocks.
    for j in range(8):
        sel=I[:,[j,j+8]]
        assert sel.T*m*sel==s.zeros(2)
print('D trace and H561 diagonal block test PASS')
sarc=lambda x:quad(lambda t:np.sqrt(1+9*t**4),0,x)[0]
print('assumed uniform arc flight (total 2) duration if depth = arc, x, x^3',depth/arc,2*sarc(depth/2)/arc,2*sarc((depth/2)**(1/3))/arc)
for u in [-1,0,1]:
    S=expm(delta*(1+np.tanh(4*u)/np.tanh(4))/2*array(G))
    assert np.linalg.norm(local(u)[10]-S@M[10]@adj(S))<1e-12
def flight(i,e,alternate):
    sign=sg[i]
    tau=h[i]
    def wall(t):
        theta=delta*(1+np.tanh(4*t/tau)/np.tanh(4))/2
        # Construct the 2x2 rotations in the eight real pairs independently.
        cs=np.cos(kk*theta); sn=np.sin(kk*theta)
        return cs[:,None]*Id+sn[:,None]*R
    def travel(z,t1,t2,inside):
        # q=1/(8 t^2); y(q) is the original psi, not Z.
        side=np.sign(t1)
        def rhs(q,y):
            t=side/np.sqrt(8*q)
            m=g@y
            if inside:
                S=wall(t)
                m+=speed[i]*(S@(M[i]@(adj(S)@y)))
            return 1j*d*y-t*m/(2*q)
        sol=solve_ivp(rhs,[1/(8*t1*t1),1/(8*t2*t2)],z,rtol=3e-10,atol=2e-12,method='DOP853')
        assert sol.success
        return sol.y[:,-1]
    w=travel(inputs[i],-sign,-sign*tau,False)
    w=travel(w,-sign*tau,-sign*e,True)
    at0=wall(0)
    mean=(g+speed[i]*at0@M[i]@adj(at0))*mask
    def finish(v):
        return travel(travel(v,sign*e,sign*tau,True),sign*tau,sign,False)
    return [finish(w),finish(expm(2*sign*e*mean)@w),finish(phase(alternate)*(expm(2*sign*e*mean)@w))]
for j in [5,7]:
    for e in [.02,.01]:
        x,y=[flight(i,e,np.pi/2) for i in [2*j,2*j+1]]
        values=np.stack([stats(observe(xi,yi))[:3] for xi,yi in zip(x,y)])
        print(scenarios[j][0],'eps',e,'raw, completed, extra phase pi/2',np.round(values,7))
        expected=[.25846772,.27002575,.25656852] if j==5 else [.20225706,.18550288,.24117689]
        if e==.01:assert max(abs(values[1]-expected))<.0002
print('PASS')
