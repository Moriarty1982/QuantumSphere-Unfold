# Erkundung Punkt 57 (ohne H-Nummer): ω-Fenster der stetigen Drehung in der Ebene (e0, e_k) als Zusatzterm im OP5-Sonden-Lauf (Klasse B, e8 als Kern-Sonde, wie H514)
import os, sys
import numpy as np
from scipy.linalg import expm
_me=os.path.abspath(__file__); OUT0=os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15))
p("Kontrolle Zuordnung: Index 0 → Sonde",int(np.argmax(P[0])),"= core[0]",e0,"; Index 8 → Sonde",int(np.argmax(P[8])),"= core[1]",e8)
assert int(np.argmax(P[0]))==e0 and int(np.argmax(P[8]))==e8
def Xk(k):
    X=np.zeros((16,16)); X[k,0]=1; X[0,k]=-1; return tp(X)   # e0 -> e_k, e_k -> -e0 (Index-Raum), in den Sonden-Raum
for k in range(9,16):
    X=Xk(k); Hs=np.eye(16); Hs[np.argmax(P[0]),np.argmax(P[0])]=-1; Hs[np.argmax(P[k]),np.argmax(P[k])]=-1
    assert np.allclose(X,-X.T) and np.allclose(expm(np.pi*X),Hs)
p("Kontrolle: X_k antisymmetrisch, exp(π X_k) = diag(−1 auf e0, e_k) für k = 9..15: True")
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
p(f"Ziehungen: {len(draws)} (Saat 514, Klasse B, wie H514)")
def uB(A,B,th,phi,k):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
def run(A):
    M=1j*A; h=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uB(*d,e8)))[0]]
    t0=[t_zero(M,Cp,uB(*draws[i],e8))[0] for i in h]
    return len(h), (float(np.median(t0)) if t0 else float('nan')), (float(np.mean(np.array(t0)>=T1_-1e-9)) if t0 else float('nan')), (h[0] if h else None), (t0[0] if t0 else None)

import time, sys
oms=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [round(x,2) for x in np.arange(-1.0,1.0001,0.1)]
ks=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else list(range(9,16))
tag=sys.argv[3] if len(sys.argv)>3 else 'k_omega_fenster_out'
p(f"ω-Werte: {oms}; k: {ks}")
for om in oms:
    for k in ks:
        t=time.time(); A=S/np.sqrt(15)+om*Xk(k)
        n,m,f,_,_=run(A)
        ev=np.linalg.eigvals(A); 
        p(f"ω = {om:+.2f}, k = {k:2d}: {n:3d} Treffer | Median t₀ {m:.3f} | J > 0 bis 8: {f:.3f} | max|Re λ| {np.max(np.abs(ev.real)):.3f} | {time.time()-t:.0f}s")
        open(os.path.join(OUT,tag+'.txt'),'w').write("\n".join(lines)+"\n")
