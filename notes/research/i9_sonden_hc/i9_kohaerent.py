import numpy as np
from scipy.special import gammaln
# Balanced passive splitter with vacuum, conditional opposite rotations
# from i9_hc_sonden: Z=1-2n on 0,1. Extend linearly in n.
for N in [np.log(2),1,2,10,100,1e6]:
    m=N/2
    for theta in [np.pi/8,np.arcsin(np.sqrt(np.log(2)/(2*N)))/2]:
        r=np.exp(-2*N*np.sin(2*theta)**2)
        if N<=100:
            n=np.arange(250)
            a=np.exp((-m+n*np.log(m)-gammaln(n+1))/2)
            assert abs(a@a-1)<1e-12
            b=a*np.exp(2j*theta*n)
            direct=abs(np.vdot(b,b.conj()))**2
            assert abs(direct-r)<1e-12
            assert np.isclose(np.cos(4*theta),np.exp(4j*theta).real)
        print('N %.9g angle %.9g deg r %.9g eta %.9g P(n<=1) per arm %.9g'%(N,np.degrees(theta),r,np.arctanh(r),(1+m)*np.exp(-m)))
