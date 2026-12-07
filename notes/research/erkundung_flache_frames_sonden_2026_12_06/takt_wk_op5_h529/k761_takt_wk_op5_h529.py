# H529 (Vorab_H529.md): Nullteiler-Wort W_k als diskreter Takt im OP5-Sonden-Lauf (Klasse B, e8 als Kern-Sonde, wie H514/H526)
import os, sys
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); OUT0=os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s, flush=True); lines.append(s)
e0,e8=core
S=np.rint(T*np.sqrt(15)); A0=S/np.sqrt(15); M0=1j*A0
assert np.allclose(A0@A0,-np.eye(16))
def Xk(k):
    X=np.zeros((16,16)); X[k,0]=1; X[0,k]=-1; return tp(X)
def Wk(k): return expm(np.pi/2*Xk(k))
for k in range(9,16):
    W=Wk(k); i0=int(np.argmax(P[0])); ik=int(np.argmax(P[k]))
    Hs=np.eye(16); Hs[i0,i0]=-1; Hs[ik,ik]=-1
    v=np.zeros(16); v[i0]=1
    assert np.allclose(W@W.T,np.eye(16)) and np.allclose(W@v,P[k] if False else np.eye(16)[ik]) and np.allclose(W@W,Hs)
p("Kontrolle: W_k orthogonal, W_k e0 = e_k, W_k² = H_S (diag −1 auf e0, e_k) für k = 9..15: True; τ(e0) = 0, τ(e_k) = −1")
L8p=tp(Lm[8])
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uB(A,B,th,phi,kc):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[kc,1]=np.exp(1j*phi)*np.sin(th); return u
def Jof(u): return np.trace(u.conj().T@Cp@u).real
def t0_kicked(u,K,Delta,tend=T1_):
    """stetig i u' = [M0 + C/t³] u, an t = ½ + nΔ Sprung u ↦ K u; t₀ = erstes J ≤ 0."""
    t=T0_
    while t<tend-1e-12:
        t1=min(t+Delta,tend)
        def f(s,y): return (-1j*(M0+Cp/s**3)@y.reshape(16,2)).ravel()
        def ev(s,y): U=y.reshape(16,2); return np.trace(U.conj().T@Cp@U).real
        ev.terminal=True; ev.direction=-1
        sol=solve_ivp(f,(t,t1),u.ravel(),events=ev,rtol=1e-8,atol=1e-10,method="DOP853")
        if sol.t_events[0].size: return float(sol.t_events[0][0])
        u=sol.y[:,-1].reshape(16,2); t=t1
        if t>=tend-1e-12: return tend
        if K is not None:
            u=K@u
            if Jof(u)<=0: return t
    return tend
hits=[i for i,d in enumerate(draws) if crit(*jets(M0,Cp,uB(*d,e8)))[0]]
base=np.array([t_zero(M0,Cp,uB(*draws[i],e8))[0] for i in hits])
p(f"Ziehungen {len(draws)} (Saat 514). Kontrolle ohne Takt (H514): e8 {len(hits)} Treffer, Median t₀ {np.median(base):.3f}, J > 0 bis 8: {(base>=T1_-1e-9).mean():.3f}")
chk=np.array([t0_kicked(uB(*draws[i],e8),None,np.pi/2) for i in hits[:20]])
p(f"Kontrolle t0_kicked ohne Takt = t_zero (erste 20): max Abweichung {np.abs(chk-base[:20]).max():.1e}")
p("")
def stat(K,Delta,kc=e8,hs=None):
    hs=hits if hs is None else hs
    t0=np.array([t0_kicked(uB(*draws[i],kc),K,Delta) for i in hs])
    return t0, float(np.median(t0)), float((t0>=T1_-1e-9).mean())
res={}
p("Urteil: Δ = π/2, Takt W_k, Kern-Sonde e8")
for k in range(9,16):
    t0,m,f=stat(Wk(k),np.pi/2); res[k]=(t0,m,f)
    p(f"  k = {k:2d}: {len(t0)} Treffer | Median t₀ {m:.3f} | 10/90 % {np.percentile(t0,10):.2f}/{np.percentile(t0,90):.2f} | J > 0 bis 8: {f:.3f}")
K1=sum(1 for k in range(9,16) if res[k][1]>=3.0); K2=sum(1 for k in range(9,16) if res[k][2]>=0.25)
p(f"K1 (Median ≥ 3,0): {K1} von 7 (nötig 5) ⇒ {K1>=5}")
p(f"K2 (J > 0 bis 8 in ≥ 25 %): {K2} von 7 (nötig 5) ⇒ {K2>=5}")
n=(K1>=5)+(K2>=5); p(f"Urteil nach Vorab-Regel: {'trägt' if n==2 else 'trägt teilweise' if n==1 else 'widerlegt'}")
p("")
p("Vergleiche (nicht Teil des Urteils), Δ = π/2:")
for nm,K in (("H_S (Doppeltakt, k = 9)",Wk(9)@Wk(9)),("L(e8) (Punkt 41)",L8p),("W_k⁻¹ (k = 9)",Wk(9).T)):
    t0,m,f=stat(K,np.pi/2); p(f"  {nm}: Median t₀ {m:.3f}, J > 0 bis 8: {f:.3f}")
p("Δ-Abhängigkeit (Takt W_k, Median über k = 9..15 der Mediane / Anteil bis 8):")
for D,nm in ((np.pi/4,"π/4"),(np.pi,"π"),(1.5*np.pi,"3π/2")):
    ms=[];fs=[]
    for k in range(9,16):
        _,m,f=stat(Wk(k),D); ms.append(m); fs.append(f)
    p(f"  Δ = {nm}: Mediane t₀ {np.round(ms,2).tolist()}, Anteile bis 8 {np.round(fs,3).tolist()}")
he0=[i for i,d in enumerate(draws) if crit(*jets(M0,Cp,uB(*d,e0)))[0]]
b0=np.array([t_zero(M0,Cp,uB(*draws[i],e0))[0] for i in he0])
ms=[];fs=[]
for k in range(9,16):
    _,m,f=stat(Wk(k),np.pi/2,kc=e0,hs=he0); ms.append(m); fs.append(f)
p(f"Kern-Sonde e0 (H514-Vergleich: {len(he0)} Treffer, ohne Takt Median {np.median(b0):.3f}); mit Takt W_k, Δ = π/2: Mediane {np.round(ms,2).tolist()}, Anteile bis 8 {np.round(fs,3).tolist()}")
d=draws[hits[0]]
p("Für die Gegenprobe: erster Treffer Ziehung",hits[0],(int(d[0]),int(d[1]),float(d[2]),float(d[3])),"; e8 =",e8,"; e0 =",int(np.argmax(P[0])),"; e11 =",int(np.argmax(P[11])),
  "; t₀(k = 11, Δ = π/2) =",round(float(res[11][0][0]),6))
import json; json.dump({'S':S.astype(int).tolist(),'tau':tau.tolist(),'W11':np.rint(Wk(11)).astype(int).tolist(),'u0re':uB(*draws[hits[0]],e8).real.tolist(),'u0im':uB(*draws[hits[0]],e8).imag.tolist()},open(os.path.join(OUT,'k761_daten.json'),'w'))
open(os.path.join(OUT,'k761_out.txt'),'w').write("\n".join(lines)+"\n")
