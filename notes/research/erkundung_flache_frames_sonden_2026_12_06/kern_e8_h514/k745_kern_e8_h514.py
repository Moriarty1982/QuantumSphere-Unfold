# H514 (Vorab_H514.md, Commit a6bb783): Verlängert e8 als übernehmende Kern-Sonde den OP5-Lauf über das Original, und liegt das am Vorzeichenmuster ihrer Kopplung?
# Nutzt Aufbau und Funktionen aus k743 (H512). Aufruf: python3 k745_kern_e8_h514.py [Ausgabeordner]
import os, sys
import numpy as np
_me=os.path.abspath(__file__); OUT0 = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(_me)
k743=os.path.join(os.path.dirname(os.path.dirname(_me)),'kern_dritte_mode_h512','k743_kern_dritte_mode_h512.py')
src=open(k743).read().split('# K0: Original')[0]
__file__=k743; exec(src); __file__=_me; OUT=OUT0
lines.clear()
def p(*a): s=" ".join(str(x) for x in a); print(s); lines.append(s)
e0,e8=core
p("H514 / k745. Kern-Sonden e0 =",probes[e0],", e8 =",probes[e8])
S=np.rint(T*np.sqrt(15)).astype(int)
others=[j for j in range(16) if j not in core]
p("Zeile e0 (ohne Kern):",S[e0,others].tolist(),"; Zeile e8:",S[e8,others].tolist(),"; τ:",tau[others].tolist(),"; T[e0,e8] =",S[e0,e8])
TS=S.astype(float).copy()
for j in others:
    TS[e0,j]=tau[j]; TS[j,e0]=-tau[j]; TS[e8,j]=-1; TS[j,e8]=1
TS/=np.sqrt(15)
p("T_S antisymmetrisch:",np.allclose(TS,-TS.T),"; (T_S)² = −1:",np.allclose(TS@TS,-np.eye(16)),"; max |(T_S)² + 1| =",round(float(np.abs(TS@TS+np.eye(16)).max()),4))
Ms2={"T":Ms["T"],"T0":Ms["T0"],"TS":1j*TS}
C3=np.diag([1,-1,0])/4; sy=np.array([[0,-1j],[1j,0]]); M3=np.zeros((3,3),complex); M3[:2,:2]=sy
u3=np.zeros((3,2),complex); u3[:,0]=np.array([2,-1+1j,0])/np.sqrt(6); u3[2,1]=1
t0orig=t_zero(M3,C3,u3)[0]; p(f"t₀(Orig) = {t0orig:.4f}")
rng=np.random.default_rng(514)
draws=[(A,B,rng.uniform(0,np.pi/2),rng.uniform(0,2*np.pi)) for A in plus for B in minus for _ in range(400)]
def uB(A,B,th,phi,k):
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=np.cos(th); u[k,1]=np.exp(1j*phi)*np.sin(th); return u
R={}
for nm,M in Ms2.items():
    for kn,k in (("e0",e0),("e8",e8)):
        h=[i for i,d in enumerate(draws) if crit(*jets(M,Cp,uB(*d,k)))[0]]
        t0=np.array([t_zero(M,Cp,uB(*draws[i],k))[0] for i in h]) if (nm!="T0" or len(h)<=2000) else np.array([])
        R[(nm,kn)]=(len(h),t0,h)
        med=np.median(t0) if len(t0) else float('nan')
        p(f"M = ({nm}), K = {kn}: Treffer {len(h)}/{len(draws)} = {len(h)/len(draws):.4f}; Median t₀ = {med:.4f}"+(f" (10/90 % {np.percentile(t0,10):.3f}/{np.percentile(t0,90):.3f}, max {t0.max():.3f})" if len(t0) else ""))
n8,t8,_=R[("T","e8")]; n0,t0e0,_=R[("T","e0")]
m8=np.median(t8) if len(t8) else float('nan'); m0=np.median(t0e0) if len(t0e0) else float('nan')
K1=(n8/len(draws)>=0.005) and (m8>=2.2) and (m8>=1.1*m0)
p(f"K1: Anteil e8 {n8/len(draws):.4f} (≥ 0,005), Median t₀(e8) {m8:.4f} (≥ 2,2), Verhältnis zu e0 {m8/m0:.4f} (≥ 1,1) ⇒ {'erfüllt' if K1 else 'nicht erfüllt'}")
nT0=R[("T0","e8")][0]; K2=nT0<=0.1*n8
p(f"K2: (T0), e8: {nT0} Treffer gegen 0,1·{n8} ⇒ {'erfüllt' if K2 else 'nicht erfüllt'}")
nS0,tS0,_=R[("TS","e0")]; nS8,tS8,_=R[("TS","e8")]
if nS0>=20 and nS8>=20:
    mS0,mS8=np.median(tS0),np.median(tS8); K3=(mS0>=2.2) and (mS8<2.0)
    p(f"K3: (T_S) Median t₀ e0 = {mS0:.4f} (≥ 2,2), e8 = {mS8:.4f} (< 2,0) ⇒ {'erfüllt' if K3 else 'nicht erfüllt'}")
else:
    K3=False; p(f"K3: zu wenige Treffer unter (T_S) (e0 {nS0}, e8 {nS8}; je ≥ 20 nötig) ⇒ nicht entscheidbar, nicht erfüllt")
verdict="trägt" if (K1 and K2 and K3) else ("trägt teilweise" if (K1 and (K2!=K3)) else "widerlegt")
p(f"Urteil nach Vorab-Regel: K1 {K1}, K2 {K2}, K3 {K3} ⇒ {verdict}")
p("")
p("Nebenbefunde:")
# Kern-Besetzung über die Zeit, Median-Treffer e8 vs e0 unter (T)
from scipy.integrate import solve_ivp
def core_occ(M,u):
    ts=np.linspace(T0_,4,301)
    sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel(),(T0_,4),u.ravel(),t_eval=ts,rtol=1e-8,atol=1e-10,method="DOP853")
    U=sol.y.T.reshape(-1,16,2); return (np.abs(U[:,core,:])**2).sum(axis=(1,2))
for kn,k in (("e0",e0),("e8",e8)):
    h=R[("T",kn)][2][:100]
    if h:
        occ=np.array([core_occ(Ms["T"],uB(*draws[i],k)) for i in h]); p(f"  (T), K = {kn}: Kern-Besetzung bei t = ½, 1, 2, 4 (Mittel erste {len(h)} Treffer): {np.round(occ[:,[0,38,113,300]].mean(axis=0),3).tolist()}")
# Takt-Bild: L(e8) im Sonden-Raum bildet e0-Starts auf e8-Starts ab?
L8p=tp(Lm[8]); p("  L(e8) bildet e0 auf ±e8 ab:",np.round(L8p[:,e0],3)[e8],"; L8 T L8⁻¹ = ±T:",np.allclose(L8p@T@L8p.T,T),np.allclose(L8p@T@L8p.T,-T))
h8=R[("T","e8")][2]
if h8:
    i=h8[0]; p("  erster e8-Treffer (Gegenprobe): Ziehung",i,"=",tuple(repr(x) for x in draws[i]),"jets",tuple(round(float(x),8) for x in jets(Ms['T'],Cp,uB(*draws[i],e8))),f"t₀ {t_zero(Ms['T'],Cp,uB(*draws[i],e8))[0]:.6f}")
open(os.path.join(OUT,'k745_out.txt'),'w').write("\n".join(lines)+"\n")
