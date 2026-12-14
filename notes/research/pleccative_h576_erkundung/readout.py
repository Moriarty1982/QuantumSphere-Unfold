"""Run python readout.py. H570 matrices through sectors.py."""
from pathlib import Path
import numpy as np
from qiskit.quantum_info import DensityMatrix, Operator, Kraus
exec(Path('sectors.py').read_text(encoding='utf-8-sig').split('def off(')[0])
# Pull back the measured observable using H=2G and B=J_B.
Z=B*S
Y=sp.I*H*S
F=H*Z
assert F==F.T and F*F==Y*Y==Z*Z==S and Z*F==sp.I*Y
assert H*Z==-Z*H and H*S==H*S*S
assert Z*F==-F*Z and -sp.I*Z*F==Y
for sign in [1,-1]:
    N=(S+sign*Y)/2
    assert N.rank()==7 and N*N==N and H*N==-sign*sp.I*N
    assert (I+sign*sp.I*R)*N==sp.zeros(16)
    assert N*Z*N==N*F*N==sp.zeros(16)
    assert N*Y*N==sign*N
def arr(m): return np.array(m.tolist(),dtype=complex)
z,f,y,h,s=map(arr,[Z,F,Y,H*S,S])
eye=np.eye(16)
meas=Kraus([arr(A),arr(D),eye-s])
assert meas.is_cptp()
states={}
for j in range(7):
    a=arr(A)[:,j+1]*np.sqrt(2)
    d=h@a
    for name,v in [('A',a),('D',d),('N+', (a+1j*d)/np.sqrt(2)),('N-',(a-1j*d)/np.sqrt(2))]:
        states[name,str(j)]=DensityMatrix(v)
for delta in [pi/12,pi/12-.0395773]:
    for k,j in enumerate([1,2,4]):
        alpha=2*pi*k/3-delta
        states['real',str((k,delta))]=DensityMatrix(ns['E'][j]*np.cos(alpha)+ns['E'][8+j]*np.sin(alpha))
def obs(rho,m=z): return rho.expectation_value(Operator(m)).real
checks=0
for b in [.5494056410,.549417509080936]:
    angle=2*pi*(1/sqrt(3)-exp(-b))
    for w in [angle,-angle,0,.7]:
        U=Operator(eye-s+np.cos(w/2)*s+1j*np.sin(w/2)*z)
        for t in [0,pi/2,2*pi/3,-pi/2]:
            V=Operator(eye-s+np.cos(t/2)*s+np.sin(t/2)*h)
            avg=[]
            for (name,j),rho in states.items():
                a,c,e=[obs(rho,m) for m in (z,f,y)]
                r=rho.evolve(U)
                val=obs(r.evolve(V).evolve(meas))
                expected=a*np.cos(t)-(c*np.cos(w)+e*np.sin(w))*np.sin(t)
                assert abs(val-expected)<1e-12
                assert abs(obs(r.evolve(meas).evolve(V))-a*np.cos(t))<1e-12
                assert abs(obs(rho.evolve(V).evolve(U).evolve(meas))-obs(rho.evolve(V)))<1e-12
                if name=='real':
                    assert abs(e)<1e-14
                    avg.append(val)
                if name in ['N+','N-']:
                    sign=1 if name=='N+' else -1
                    assert abs(val+sign*np.sin(t)*np.sin(w))<1e-12
                    assert abs((1-sign*obs(r,y))/2-np.sin(w/2)**2)<1e-12
                checks+=1
            assert np.max(np.abs(np.reshape(avg,(2,3)).mean(axis=1)))<1e-12
    print('beta, Omega, pA(N+,pi/2), pA(N-,pi/2), opposite mode weight',
          b,angle,(1-sin(angle))/2,(1+sin(angle))/2,sin(angle/2)**2)
print('Qiskit cases',checks,'OK')

