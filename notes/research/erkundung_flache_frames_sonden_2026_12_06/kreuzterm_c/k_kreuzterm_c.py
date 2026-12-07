# Erkundung (nach Punkt 70/75, Marc Karte „C/t³ im Kreuzterm“): J im Takt-Lauf von H529 (W_k alle π/2) in erster Ordnung in C/t³.
# Ab dem ersten Takt t₁ = ½ + π/2: u(t) = R(s)(1 + δ(s)) u_n je Intervall, R(s) = exp(A s), A = S/√15 (A² = −1),
# δ(s) = −i [C̄ I0(s) + B̃ Ic(s) + D̃ Is(s)], C̄ = (C − ACA)/2, B̃ = (C + ACA)/2, D̃ = (CA − AC)/2,
# I0 = ∫₀ˢ dσ/(a+σ)³, Ic = ∫₀ˢ cos2σ/(a+σ)³ dσ, Is = ∫₀ˢ sin2σ/(a+σ)³ dσ (a = Taktzeit; geschlossen über Ci/Si, Wolfram).
# Vergleich: exakter Lauf (H529), Ordnung 0 (C nach dem ersten Takt weggelassen), Ordnung 1. Gemessen: t₀ und Lage relativ zur Stufe 6,78.
import os, numpy as np
from scipy.integrate import quad
MYDIR=os.path.dirname(os.path.abspath(__file__))
K761=os.path.join(MYDIR,'..','takt_wk_op5_h529','k761_takt_wk_op5_h529.py')
src=open(K761).read().split('res={}')[0]
__file__=K761
exec(src.replace("__file__=_me; OUT=OUT0","OUT=MYDIR"))
lines.clear()
A=S/np.sqrt(15); Cr=Cp.real
Cb=(Cr-A@Cr@A)/2; Bt=(Cr+A@Cr@A)/2; Dt=(Cr@A-A@Cr)/2
def R(s): return np.cos(s)*np.eye(16)+np.sin(s)*A
# Kontrolle Zerlegung
sg=0.7; assert np.allclose(R(-sg)@Cr@R(sg),Cb+np.cos(2*sg)*Bt+np.sin(2*sg)*Dt)
D=np.pi/2; TK=[T0_+n*D for n in range(1,5)]+[T1_]   # Takte 2,07; 3,64; 5,21; 6,78
def Ivals(a,s):
    I0=(1/a**2-1/(a+s)**2)/2
    Ic=quad(lambda x:np.cos(2*x)/(a+x)**3,0,s,epsabs=1e-14,epsrel=1e-12)[0]
    Is=quad(lambda x:np.sin(2*x)/(a+x)**3,0,s,epsabs=1e-14,epsrel=1e-12)[0]
    return I0,Ic,Is
SG=np.linspace(0,D,301)
TAB={a:[Ivals(a,s) for s in SG] for a in TK[:-1]}
def Jlin(u0,u1): return np.trace(u0.conj().T@Cr@u0).real+2*np.trace(u0.conj().T@Cr@u1).real
def path(u1,K,order):
    """u1 = exakter Zustand direkt nach dem ersten Takt (t₁). Rückgabe Zeiten, J (Ordnung 0 oder 1)."""
    ts=[];Js=[]; z0=u1.copy(); z1=np.zeros_like(u1)
    for n in range(4):
        a=TK[n]; send=min(D,T1_-a)
        for j,s in enumerate(SG):
            if s>send+1e-12: break
            Rs=R(s); I0,Ic,Is=TAB[a][j]; d=-1j*(Cb*I0+Bt*Ic+Dt*Is)
            y0=Rs@z0; y1=Rs@(z1+d@z0) if order==1 else 0*y0
            ts.append(a+s); Js.append(Jlin(y0,y1) if order==1 else np.trace(y0.conj().T@Cr@y0).real)
        Rs=R(send); I0,Ic,Is=TAB[a][j if s<=send+1e-12 else j-1]
        d=-1j*(Cb*I0+Bt*Ic+Dt*Is)
        z1=K@(Rs@(z1+d@z0)) if order==1 else z1; z0=K@(Rs@z0)
        if a+send>=T1_-1e-9: break
    return np.array(ts),np.array(Js)
def tzero(ts,Js):
    i=np.where(Js<=0)[0]
    if not len(i): return T1_
    i=i[0]; 
    if i==0: return ts[0]
    return ts[i-1]+(ts[i]-ts[i-1])*Js[i-1]/(Js[i-1]-Js[i])
from scipy.integrate import solve_ivp
def exact_to_t1(u):
    f=lambda s,y:(-1j*(M0+Cp/s**3)@y.reshape(16,2)).ravel()
    sol=solve_ivp(f,(T0_,TK[0]),u.ravel(),rtol=1e-10,atol=1e-12,method="DOP853"); return sol.y[:,-1].reshape(16,2)
idxk={k:int(np.argmax(P[k])) for k in range(16)}
rows=[]
p("Kontrolle: R(−σ) C R(σ) = C̄ + cos2σ B̃ + sin2σ D̃: True; I0 geschlossen, Ic/Is per Quadratur (Wolfram: Ci/Si-Form, k_kreuzterm_c_b.wl)")
p("Stärke von C/t³ an den Takten: C/t³ ∈ ±",[round(0.25/a**3,4) for a in TK[:-1]])
for k in range(9,16):
    Wm=Wk(k)
    for i in hits:
        A_,B_,th,ph=draws[i]; u=uB(A_,B_,th,ph,e8)
        sb=int(S[idxk[k],B_]) if B_!=idxk[k] else 0
        t_ex=t0_kicked(u,Wm,D)
        if t_ex<TK[0]+1e-9: continue
        u1=Wm@exact_to_t1(u)
        if np.trace(u1.conj().T@Cr@u1).real<=0: continue
        t_0=tzero(*path(u1,Wm,0)); t_1=tzero(*path(u1,Wm,1))
        rows.append((k,sb,t_ex,t_0,t_1))
r=np.array(rows)
p(f"Läufe mit J > 0 nach dem ersten Takt: {len(r)} (von 7 × {len(hits)})")
for lab,m in (("alle",np.ones(len(r),bool)),("S_B = −1",r[:,1]==-1),("S_B = +1",r[:,1]==1)):
    q=r[m]
    p(f"  {lab:9s} n = {len(q):3d} | |t₀(Ordn. 0) − t₀(exakt)| Median {np.median(abs(q[:,3]-q[:,2])):.3f}, 90 % {np.percentile(abs(q[:,3]-q[:,2]),90):.3f} | |t₀(Ordn. 1) − t₀(exakt)| Median {np.median(abs(q[:,4]-q[:,2])):.4f}, 90 % {np.percentile(abs(q[:,4]-q[:,2]),90):.4f}")
up=r[r[:,2]>6.0]
p(f"Obere Stufe (t₀ exakt > 6): n = {len(up)}, t₀ exakt {up[:,2].min():.3f}–{up[:,2].max():.3f}; Ordnung 0: {up[:,3].min():.3f}–{up[:,3].max():.3f}; Ordnung 1: {up[:,4].min():.3f}–{up[:,4].max():.3f}")
p(f"  Stufen-Zuordnung (t₀ > 6 ja/nein) gleich wie exakt: Ordnung 0 {np.mean((r[:,3]>6)==(r[:,2]>6)):.3f}, Ordnung 1 {np.mean((r[:,4]>6)==(r[:,2]>6)):.3f}")
p(f"  Abstand zur Stufe t₀ − 6,78 (obere Läufe): exakt Median {np.median(up[:,2]-TK[3]):.3f}; Ordnung 0 {np.median(up[:,3]-TK[3]):.3f}; Ordnung 1 {np.median(up[:,4]-TK[3]):.3f}")
open(os.path.join(MYDIR,'k_kreuzterm_c_out.txt'),'w').write("\n".join(lines)+"\n")
