import numpy as np
def entropy(p):
    p=p[p>0]
    return -p@np.log2(p)
# Equal priors. Each arm has conditional overlap sqrt(r).
for r in [0,.5,np.exp(-np.pi**2/8),1]:
    a=np.array([1.,0.])
    b=np.sqrt([r,1-r])
    psi=np.array([np.kron(v,v) for v in (a,b)])
    rho,sigma=[np.outer(v,v) for v in psi]
    w=np.linalg.eigvalsh((rho+sigma)/2)
    assert np.allclose(w,[0,0,(1-r)/2,(1+r)/2])
    d,U=np.linalg.eigh(rho-sigma)
    P=U[:,d>1e-10]
    p=np.sum((psi@P)**2,axis=1)
    channel=np.column_stack([p,1-p])
    err=(1-p[0]+p[1])/2
    assert np.isclose(err,(1-np.sqrt(1-r*r))/2)
    info=entropy(channel.mean(0))-sum(map(entropy,channel))/2
    print('r',r,'entropy bits',entropy(w),'error',err,'readout bits',info)
