"""k885c (Nachtrag, nicht vorab): Ljapunow-Exponent des Maßes maximaler Entropie für mehrere c; chi = ln 2 nur bei gamma = 0."""
import numpy as np
def chi(c, y0, N=22):
    z=np.array([y0],dtype=complex); L=np.zeros(1); m=[]
    for n in range(N):
        r=np.sqrt(1.0/np.conj(z)-c); z=np.concatenate([r,-r]); L=np.concatenate([L,L])+np.log(np.abs(2*z/(z*z+c)**2)); m.append(L.mean())
    return [(m[n+3]-m[n])/3 for n in range(N-6,N-3)]
for g in [0,0.05,0.127384,0.237533,0.274067,0.5,-0.2]:
    print(g, chi(complex(-1,g),0.37+0.21j), np.log(2))
for c in [complex(-0.5,0.3), complex(0.3,0.2), complex(-2,0)]:
    print(c, chi(c,0.37+0.21j))
