# Erkundung Punkt 49 (ohne Vorab-Notiz, nicht blind): Warum hält λ = 3/2 die Kern-Sonde e8 im OP5-Lauf (Klasse B, H514/H515) bis t = 8 positiv?
# Feine λ-Abtastung mit längerem Fenster, Spektrum von S(λ), Spätzeit-Mittel von J.
import os, sys
import numpy as np
from scipy.integrate import solve_ivp
_me=os.path.abspath(__file__); _SELF=_me; OUT0=os.path.dirname(_me)
k746=os.path.join(OUT0,'kern_kopplung_h515','k746_kern_kopplung_h515.py')
src=open(k746).read().split('p(""); p("K1/K2')[0]
__file__=k746; exec(src); __file__=_SELF; _me=_SELF; OUT=os.path.dirname(_SELF)  # k746 überschreibt OUT0/OUT beim exec
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
TEND=60.0
def traj(M,u,tend=TEND,npts=1200):
    n=u.shape[0]
    def f(t,y): return (-1j*(M+Cp/t**3)@y.reshape(n,2)).ravel()
    ts=np.linspace(T0_,tend,npts)
    sol=solve_ivp(f,(T0_,tend),u.ravel().astype(complex),t_eval=ts,rtol=1e-8,atol=1e-10,method="DOP853")
    J=np.array([np.trace(sol.y[:,i].reshape(n,2).conj().T@Cp@sol.y[:,i].reshape(n,2)).real for i in range(len(ts))])
    return ts,J
p("Teil A: Spektrum von S(λ)/√15 (S(λ): Eintrag S[e0,e8] = −λ, sonst Original)")
for lam in [0,0.5,1,1.25,1.5,1.75,2,3]:
    ev=np.linalg.eigvals(var(lam)/np.sqrt(15)); w=np.sort(np.round(np.abs(ev.imag),6))
    p(f"  λ = {lam:4.2f}: |Frequenzen| = {sorted(set(w.tolist()))}  (Vielfachheiten {[int(np.sum(np.isclose(w,x))) for x in sorted(set(w.tolist()))]})")
# analytisch: Kern-Ebene koppelt; Frequenzen ω± aus 2x2-Block? -> Gegenprobe in Wolfram
p("")
p("Teil B: feine λ-Abtastung, Kern-Sonde e8 (Klasse B, Saat 514, wie H515), Fenster bis t = 60")
p("  λ     Treffer  Median t₀(≤60)  Anteil J>0 bis 8 / 20 / 60   Median ⟨J⟩[30,60]/J(½)")
rows=[]
for lam in np.round(np.arange(0.8,2.61,0.1),2):
    Sv=var(lam); M=1j*Sv/np.sqrt(15)
    h=[d for d in draws if crit(*jets(M,Cp,uB(*d,e8)))[0]]
    t0=[]; avg=[]
    for d in h:
        u=uB(*d,e8); ts,J=traj(M,u)
        neg=np.where(J<=0)[0]; t0.append(ts[neg[0]] if len(neg) else TEND)
        late=ts>=30; avg.append(J[late].mean()/J[0])
    t0=np.array(t0)
    r=(lam,len(h),np.median(t0),np.mean(t0>=8),np.mean(t0>=20),np.mean(t0>=TEND),np.median(avg))
    rows.append(r)
    p(f"  {lam:4.2f}  {len(h):5d}    {r[2]:7.2f}        {r[3]:.2f} / {r[4]:.2f} / {r[5]:.2f}              {r[6]:+.3f}")
p("")
p("Teil C: dieselbe Abtastung für e0 als Kern-Sonde (Vergleich)")
for lam in (1.0,1.5,2.0):
    Sv=var(lam); M=1j*Sv/np.sqrt(15)
    h=[d for d in draws if crit(*jets(M,Cp,uB(*d,e0)))[0]]
    t0=[]
    for d in h:
        ts,J=traj(M,uB(*d,e0)); neg=np.where(J<=0)[0]; t0.append(ts[neg[0]] if len(neg) else TEND)
    t0=np.array(t0); p(f"  λ = {lam:.1f}: e0 {len(h)} Treffer, Median t₀ {np.median(t0):.2f}, Anteil J>0 bis 60: {np.mean(t0>=TEND):.2f}")
open(os.path.join(OUT,'k_lambda_out.txt'),'w').write("\n".join(lines)+"\n")
