"""Run python steps.py. Exact reduction to the paired sector label in readout.py."""
from math import pi, exp, sqrt, cos, sin, asin, degrees
import numpy as np
from qiskit.quantum_info import Operator, DensityMatrix, Kraus
from scipy.linalg import eigvals
n=98
I=np.eye(2)
Z=np.diag([1.,-1.])
D=Kraus([(I+Z)/2,(I-Z)/2])
def V(t):
    c,s=cos(t/2),sin(t/2)
    return np.array([[c,-s],[s,c]])
def U(w):
    return np.diag(np.exp(.5j*w*np.array([1,-1])))
def gap(M):
    a,b=eigvals(M)
    return abs(a-b)
def prob(rho): return rho.data[0,0].real
def close(x,y): assert abs(x-y)<1e-11,(x,y)
states=[DensityMatrix(np.array([1,1j*q])/sqrt(2)) for q in (1,-1)]
angles=[0,pi/2,2*pi/3,pi,2*pi]
for b in [.549405641,.549417509080936]:
    w=2*pi*(1/sqrt(3)-exp(-b))
    print('Omega',w,'t/pi, first ray, first vector, gap98, pA(N+), pA(N-), measured pA(N+)')
    for t in angles:
        W=V(t)@U(w)
        close(np.trace(W),2*cos(t/2)*cos(w/2))
        powers=[np.linalg.matrix_power(W,j) for j in range(1,n+1)]
        first=next((j for j,m in enumerate(powers,1) if gap(m)<1e-10),None)
        vector=next((j for j,m in enumerate(powers,1) if np.linalg.norm(m-I)<1e-10),None)
        assert (first,vector)==((2,4) if t==pi else (None,None))
        p=[]
        for q,r in zip((1,-1),states):
            p.append(prob(r.evolve(Operator(powers[-1])).evolve(D)))
            for j in range(1,n+1):
                r=r.evolve(Operator(W)).evolve(D)
                close(prob(r),.5*(1-q*sin(t)*sin(w)*cos(t)**(j-1)))
            if q==1: measured=prob(r)
        close(sum(p),1)
        print(f'{t/pi:.6f}',first,vector,f'{gap(powers[-1]):.12g}',*(f'{x:.13f}' for x in [*p,measured]))
    read=V(pi/2)@np.linalg.matrix_power(U(w),n)
    p=prob(states[0].evolve(Operator(read)))
    close(p,(1-sin(n*w))/2)
    print('pure U then readout: phase, pA',n*w,p)
best=2*asin(1/sqrt(2*n))
for t in angles+[best]:
    z=[]
    for w in 2*pi*np.arange(512)/512:
        m=np.linalg.matrix_power(V(t)@U(w),n)
        z.append((m@states[0].data@m.conj().T)[0,0].real*2-1)
    coeff=np.fft.fft(z)/len(z)
    a=sin(t)*cos(t/2)**(2*n-2)
    close(2*coeff[n],1j*a)
    print('t deg, harmonic amplitude in z, FFT floor 1e-11',degrees(t),a,2*abs(coeff[n]))
print('OK')
# Post hoc: highest positive Laurent coefficient for independent mixing angles.
import sympy as sp
c,s=sp.symbols('c s',real=True)
R=sp.Matrix([[c,-s],[s,c]])
E=sp.Matrix([[0,1],[0,0]])
T=R*E*R.T
assert T[0,1]==c**2 and T[0,0]-T[1,1]==-2*c*s
rng=np.random.default_rng(98)
for count in [2,3,7,98]:
    ts=rng.uniform(-.15,.15,count)
    ts[-1]=pi/2
    trace=[]
    mixers=list(map(V,ts))
    for w in 2*pi*np.arange(512)/512:
        m=I
        u=U(w)
        for v in mixers: m=v@u@m
        trace.append(2*(m@states[0].data@m.conj().T)[0,0].real-1)
    expected=sin(ts[-1])*np.prod(np.cos(ts[:-1]/2)**2)
    close(2*np.fft.fft(trace)[count]/512,1j*expected)
    print('variable angles, n, highest amplitude',count,expected)
print('variable-angle checks OK')
