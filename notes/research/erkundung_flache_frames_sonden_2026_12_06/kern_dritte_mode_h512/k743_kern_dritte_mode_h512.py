# H512 (Vorab_H512.md, Commit 9f8d5e4): Übernimmt die Kern-Sonde mit der vollen Zeitmatrix die Rolle der dritten OP5-Mode?
# Aufbau und Kriterien K0–K3 wie in der Vorab-Notiz. Aufruf: python3 k743_kern_dritte_mode_h512.py [Ausgabeordner]
import os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__)); par=os.path.dirname(here)
src=open(os.path.join(par,'k_kern_verteilung.py')).read().split("ts=np.linspace(0,200")[0]
src=src.replace("OUT = sys.argv[1]","_o = sys.argv[1]")
_self=__file__; __file__=os.path.join(par,'k_kern_verteilung.py')   # die verketteten Erkundungs-Skripte lösen Pfade über __file__ auf
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): exec(src)
lines.clear(); __file__=_self
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(_self))   # die Erkundungs-Skripte überschreiben OUT
tau=np.array([0 if pr in ((0,1),(4,1)) else (1 if pr not in sE else -1) for pr in probes]); Cp=np.diag(tau)/4
core=[probes.index((0,1)),probes.index((4,1))]; K=core[0]
plus=[i for i in range(16) if tau[i]==1]; minus=[i for i in range(16) if tau[i]==-1]
T=tp(Tt)/np.sqrt(15); T0m=T.copy(); T0m[core,:]=0; T0m[:,core]=0
Ms={"T":1j*T,"T0":1j*T0m,"G":1j*tp(G)}
p("H512 / k743. Sonden-Raum, τ =",tau.tolist())
p("Spektrum i·T/√15 (Beträge, gerundet):",sorted(set(np.round(np.abs(np.linalg.eigvalsh(Ms['T'])),4))),"; Zeilennorm T:",np.round(np.linalg.norm(T,axis=1)[:3],4))
T0_,T1_=0.5,8.0
def jets(M,Cm,u,t=T0_):
    Ht=M+Cm/t**3; ud=-1j*Ht@u; Hd=-3*Cm/t**4; udd=-1j*(Hd@u+Ht@ud)
    J=np.trace(u.conj().T@Cm@u).real
    Jd=2*np.trace(u.conj().T@Cm@ud).real
    Jdd=2*(np.trace(ud.conj().T@Cm@ud).real+np.trace(u.conj().T@Cm@udd).real)
    return J,Jd,Jdd
def crit(J,Jd,Jdd,t=T0_):
    if J<=0: return False,None,None
    H=(Jd/J-1/t)/3; acc=(Jdd/J-(Jd/J)**2+1/t**2)/3+H**2
    return (H>0 and acc>0),H,acc
def t_zero(M,Cm,u,tend=T1_):
    n=u.shape[0]
    def f(t,y): return (-1j*(M+Cm/t**3)@y.reshape(n,2)).ravel()
    def ev(t,y):
        U=y.reshape(n,2); return np.trace(U.conj().T@Cm@U).real
    ev.terminal=True; ev.direction=-1
    sol=solve_ivp(f,(T0_,tend),u.ravel().astype(complex),events=ev,rtol=1e-8,atol=1e-10,method="DOP853")
    U=sol.y[:,-1].reshape(n,2); gram=np.abs(U.conj().T@U-np.eye(2)).max()
    return (sol.t_events[0][0] if len(sol.t_events[0]) else tend), gram
# K0: Original
C3=np.diag([1,-1,0])/4; sy=np.array([[0,-1j],[1j,0]]); M3=np.zeros((3,3),complex); M3[:2,:2]=sy
u3=np.zeros((3,2),complex); u3[:,0]=np.array([2,-1+1j,0])/np.sqrt(6); u3[2,1]=1
J3=jets(M3,C3,u3); t0orig,g3=t_zero(M3,C3,u3)
p("K0 Original: (J, J', J'')(½) =",np.round(J3,12).tolist(),"Soll (1/12, 1/3, 1); Abweichung",max(abs(J3[0]-1/12),abs(J3[1]-1/3),abs(J3[2]-1)))
c0=crit(*J3); p(f"    H = {c0[1]:.6f}, ä/a = {c0[2]:.6f}; erste Nullstelle von J: t₀(Orig) = {t0orig:.4f}; Gram {g3:.1e}")
mx=0
for nm,M in Ms.items():
    for A in plus:
        for B in minus:
            u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=1
            sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel(),(T0_,T1_),u.ravel(),t_eval=np.linspace(T0_,T1_,81),rtol=1e-9,atol=1e-11)
            U=sol.y.T.reshape(-1,16,2); mx=max(mx,np.abs(np.einsum('tia,ij,tja->t',U.conj(),Cp,U).real).max())
p(f"K0 Zwei-Sonden-Start (u = (e_A, e_B)), alle 49 Paare, M ∈ (T),(T0),(G): max |J| auf [½, 8] = {mx:.1e} (Schranke 1e-10)")
p("")
rng=np.random.default_rng(512)
draws=[(A,B,rng.uniform(0,np.pi/4),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uO(A,B,chi,phi):
    u=np.zeros((16,2),complex); u[A,0]=np.cos(chi); u[B,0]=np.exp(1j*phi)*np.sin(chi); u[K,1]=1; return u
def uB(A,B,th,phi):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[K,1]=np.exp(1j*phi)*np.sin(th); return u
hits={}
for nm,M in Ms.items():
    hits[nm]=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uO(*d)))[0]]
    p(f"Klasse O, M = ({nm}): J, H, ä > 0 bei t = ½ in {len(hits[nm])}/{len(draws)} = {len(hits[nm])/len(draws):.4f}")
pT=len(hits["T"])/len(draws); pT0=len(hits["T0"])/len(draws)
p(f"K1: p_T = {pT:.4f} (Schranke 0,01) ⇒ {'erfüllt' if pT>=0.01 else 'nicht erfüllt'}")
tic=time.time()
t0T=np.array([t_zero(Ms["T"],Cp,uO(*draws[i]))[0] for i in hits["T"]])
medT=np.median(t0T) if len(t0T) else float('nan')
p(f"K2: Treffer unter (T): Median t₀ = {medT:.4f} gegen t₀(Orig) = {t0orig:.4f}; 10/90 % {np.percentile(t0T,10):.3f}/{np.percentile(t0T,90):.3f}; Anteil t₀ = 8 (keine Nullstelle): {(t0T>=T1_-1e-9).mean():.3f} ⇒ {'erfüllt' if medT>=t0orig else 'nicht erfüllt'}  ({time.time()-tic:.0f} s)")
U_=sorted(set(hits["T"])|set(hits["T0"]))
tT=np.array([t_zero(Ms["T"],Cp,uO(*draws[i]))[0] for i in U_]); tT0=np.array([t_zero(Ms["T0"],Cp,uO(*draws[i]))[0] for i in U_])
mT,mT0=np.median(tT),np.median(tT0)
k3a=mT>=1.1*mT0; k3b=pT>=1.1*pT0
p(f"K3: gleiche Anfangsdaten ({len(U_)} Ziehungen, Treffer unter (T) oder (T0)): Median t₀ (T) = {mT:.4f}, (T0) = {mT0:.4f}, Verhältnis {mT/mT0:.4f}; "
  f"p_T/p_T0 = {pT/pT0 if pT0 else float('inf'):.4f} ⇒ {'erfüllt' if (k3a or k3b) else 'nicht erfüllt'} (Dauer {k3a}, Anteil {k3b})")
p(f"    paarweise: (T) länger in {(tT>tT0+1e-6).mean():.3f}, kürzer in {(tT<tT0-1e-6).mean():.3f}")
K1=pT>=0.01; K2=medT>=t0orig; K3=k3a or k3b
verdict="trägt" if (K1 and K2 and K3) else ("trägt teilweise" if (K1 and (K2!=K3)) else "widerlegt")
p(f"Urteil nach Vorab-Regel: K1 {K1}, K2 {K2}, K3 {K3} ⇒ {verdict}")
p("")
p("Nebenbefunde (nicht im Urteil):")
for nm in ("G",):
    if hits[nm]:
        tt=np.array([t_zero(Ms[nm],Cp,uO(*draws[i]))[0] for i in hits[nm][:400]])
        p(f"  Klasse O, (G): Median t₀ der ersten {len(tt)} Treffer = {np.median(tt):.4f}")
for nm,M in Ms.items():
    hb=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uB(d[0],d[1],2*d[2],d[3])))[0]]
    s=f"  Klasse B, M = ({nm}): Treffer {len(hb)}/{len(draws)}"
    if hb:
        tt=np.array([t_zero(M,Cp,uB(draws[i][0],draws[i][1],2*draws[i][2],draws[i][3]))[0] for i in hb[:300]]); s+=f"; Median t₀ (erste {len(tt)}) = {np.median(tt):.4f}"
    p(s)
for s_ in (0.5,2,4):
    h=sum(crit(*jets(s_*Ms["T"],Cp,uO(*d)))[0] for d in draws); p(f"  Skala s = {s_}: Klasse O, (T) Treffer {h}/{len(draws)}")
# H > 0 Dauer für (T)-Treffer (Stichprobe 300)
def h_end(M,u):
    ts=np.linspace(T0_,T1_,1501)
    sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel(),(T0_,T1_),u.ravel(),t_eval=ts,rtol=1e-8,atol=1e-10,method="DOP853")
    U=sol.y.T.reshape(-1,16,2); J=np.einsum('tia,ij,tja->t',U.conj(),Cp,U).real
    with np.errstate(all='ignore'):
        a=np.cbrt(J/ts); H=np.gradient(a,ts)/a
    bad=np.where(~(H>0))[0]; return ts[bad[0]] if len(bad) else T1_
he=[h_end(Ms["T"],uO(*draws[i])) for i in hits["T"][:300]]
p(f"  H > 0 bis t (Treffer unter (T), erste {len(he)}): Median {np.median(he):.3f}; Original H > 0 bis 0,89 (Punkt 23)")
open(os.path.join(OUT,'k743_out.txt'),'w').write("\n".join(lines)+"\n")
