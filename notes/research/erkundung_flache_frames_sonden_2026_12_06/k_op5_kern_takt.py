# Erkundung Punkt 41 (Marc 21:40: „wenn beides durch ist, wende es bitte auf op5 an“): Kern-Verteilung (Punkt 39) und Takt exp(πG) = L(e8) (Punkt 40) im OP5-Lauf.
# OP5-Lauf im Sonden-Raum (wie Punkt 38): i u' = [M + C/t³] u, u 16×2, u†u = I, J = tr(u†Cu), a³ = J/t; C = diag(τ)/4, τ = +1 obere Hälfte, −1 Sedenion-Seite, 0 Kern-Paar.
# Start = Zwei-Sonden-Bild: Spalte 1 auf einer Sonde A (τ = +1), Spalte 2 auf einer Sonde B (τ = −1) ⇒ J(½) = 0 (Zwei-Sonden-Ausschluss);
# mit Kern-Beimischung: Spalte 1 = cos θ·e_A + sin θ·e_(0,+).
# Teil A (stetig): M = i·G (Kern abgeschlossen), M = i·T (volle Zeitmatrix, Kern verteilt, Punkt 39c), M = i·(G + T).
# Teil B (Takt): zwischen den Takten nur C/t³, an jedem Takt Sprung u ↦ L(e8) u (= exp(πG)); Taktabstand Δ in OP5-Zeit frei (keine Skala), gescannt.
import os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'k_kern_verteilung.py')).read().split("ts=np.linspace(0,200")[0]
exec(src.replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
tau=np.array([0 if pr in ((0,1),(4,1)) else (1 if pr not in sE else -1) for pr in probes]); Cp=np.diag(tau)/4
L8p=tp(Lm[8]); Gp=tp(G); Tp=tp(Tt)/np.sqrt(15)
p("τ (Sonden-Reihenfolge):",tau.tolist())
p("Antivertauschen mit C: L8 C L8⁻¹ = −C:",np.allclose(L8p@Cp@L8p.T,-Cp),"; G C = −C G:",np.allclose(Gp@Cp,-Cp@Gp),"; T C = −C T:",np.allclose(Tp@Cp,-Cp@Tp))
p("  ⇒ ein Takt L(e8) kehrt J um: J ↦ −J (Kern τ = 0 bleibt).")
c0=probes.index((0,1))
plus=[i for i in range(16) if tau[i]==1]; minus=[i for i in range(16) if tau[i]==-1]
T0,T1=0.5,8.0
def jets(M,u,t=T0):
    Ht=M+Cp/t**3; ud=-1j*Ht@u; udd=-Ht@Ht@u
    J=np.trace(u.conj().T@Cp@u).real
    Jd=np.trace(ud.conj().T@Cp@u+u.conj().T@Cp@ud).real
    Jdd=np.trace(udd.conj().T@Cp@u+2*ud.conj().T@Cp@ud+u.conj().T@Cp@udd).real
    return J,Jd,Jdd
def start(A,B,th,side=0):
    # side 0: Kern-Anteil in Spalte A (τ = +1) ⇒ J(½) = −sin²θ/4; side 1: in Spalte B (τ = −1) ⇒ J(½) = +sin²θ/4
    u=np.zeros((16,2),complex); u[A,0]=1; u[B,1]=1
    col,idx=(0,A) if side==0 else (1,B)
    u[idx,col]=np.cos(th); u[c0,col]=np.sin(th); return u
def run(M,u,ts):
    sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y.reshape(16,2)).ravel(),(ts[0],ts[-1]),u.ravel(),t_eval=ts,rtol=1e-9,atol=1e-11)
    U=sol.y.T.reshape(-1,16,2); return np.einsum('tia,ij,tja->t',U.conj(),Cp,U).real
ts=np.linspace(T0,T1,301)
p("")
# Spiegelbild: eine Sonde allein
def single(i,M):
    v=np.zeros(16,complex); v[i]=1
    sol=solve_ivp(lambda t,y:(-1j*(M+Cp/t**3)@y),(T0,T1),v,t_eval=ts,rtol=1e-9,atol=1e-11)
    return np.einsum('it,ij,jt->t',sol.y.conj(),Cp,sol.y).real
for nm,M in {"i·G":1j*Gp,"i·T":1j*Tp,"i·(G+T)":1j*(Gp+Tp)}.items():
    Js=np.array([single(i,M) for i in plus+minus])
    dev=max(np.abs(Js[k]*tau[(plus+minus)[k]]-Js[0]).max() for k in range(14))
    p(f"Eine Sonde allein, M = {nm}: J_i(t) = τ_i·f(t) mit gemeinsamem f für alle 14 Sonden (Abweichung {dev:.1e}); f(½) = ¼, min f = {Js[0].min():+.4f}")
p("  ⇒ Zwei-Sonden-Start (A oben, B unten) gibt J(t) = f(t) − f(t) ≡ 0 für alle t, auch mit Kern-Verteilung T (Spiegelbild der zwei Sonden).")
p("")
p("Teil A (stetig), alle 7×7 Paare (A oben, B unten), θ = Kern-Beimischung (Spalte A: J(½) < 0, Spalte B: J(½) > 0):")
Ms={"i·G":1j*Gp,"i·T":1j*Tp,"i·(G+T)":1j*(Gp+Tp)}
for th,side in ((0.0,0),(np.pi/6,0),(np.pi/6,1),(np.pi/4,1)):
    for nm,M in Ms.items():
        J0s=[];pos=[];crit=0;dur=[]
        for A in plus:
            for B in minus:
                u=start(A,B,th,side); J,Jd,Jdd=jets(M,u); J0s.append(J)
                Jt=run(M,u,ts); first_pos=ts[np.argmax(Jt>1e-9)] if (Jt>1e-9).any() else None
                pos.append(first_pos is not None and (Jt>1e-9).mean())
                if J>1e-12:
                    H=(Jd/J-1/T0)/3; acc=(Jdd/J-(Jd/J)**2+1/T0**2)/3+H**2
                    crit+=(H>0 and acc>0)
                frac=(Jt>1e-9).mean(); dur.append(frac)
        p(f"   θ = {np.degrees(th):4.0f}° ({'A' if side==0 else 'B'}), M = {nm:8s}: J(½) Mittel {np.mean(J0s):+.4f}; Anteil der Zeit [½, 8] mit J > 0 im Mittel {np.mean(dur):.2f} "
          f"(max {np.max(dur):.2f}); OP5-Kriterien bei t = ½ (J,H,ä > 0) {crit}/49")
from collections import Counter
p("   Genauer für θ = 45° (B): Vorzeichen (H, ä) bei t = ½ und kleinstes J bis t = 60:")
for nm,M in Ms.items():
    c=Counter(); mins=[]
    for A in plus:
        for B in minus:
            u=start(A,B,np.pi/4,1); J,Jd,Jdd=jets(M,u)
            H=(Jd/J-1/T0)/3; acc=(Jdd/J-(Jd/J)**2+1/T0**2)/3+H**2
            c[("H>0" if H>0 else "H<0","ä>0" if acc>0 else "ä<0")]+=1
            mins.append(run(M,u,np.linspace(0.5,60,1200)).min())
    p(f"     M = {nm:8s}: {dict(c)}; J'/J(½) = {Jd/J:+.4f} (H > 0 braucht > 2); min J bis t = 60: {min(mins):+.4f} (alle 49 Paare gleich: {np.ptp(mins)<1e-9})")
p("")
# Teil B: Takt
p("Teil B (Takt): nur C/t³ zwischen den Takten (diagonal ⇒ J bleibt konstant), an jedem Takt u ↦ L(e8) u.")
def kicked(u,Delta,Mcont=None):
    t=T0; out=[(t,np.trace(u.conj().T@Cp@u).real)]
    while t+Delta<=T1+1e-12:
        if Mcont is None:
            ph=np.exp(-1j*np.diag(Cp)*(-(1/(2*(t+Delta)**2))+1/(2*t**2)))   # exp(−i ∫C/t³ dt), C diagonal
            u=ph[:,None]*u
        else:
            sol=solve_ivp(lambda s,y:(-1j*(Mcont+Cp/s**3)@y.reshape(16,2)).ravel(),(t,t+Delta),u.ravel(),rtol=1e-9,atol=1e-11)
            u=sol.y[:,-1].reshape(16,2)
        u=L8p@u; t+=Delta
        out.append((t,np.trace(u.conj().T@Cp@u).real))
    return np.array(out)
rng=np.random.default_rng(3)
for th in (0.0,np.pi/4):
    u=start(plus[1],minus[2],th,1)
    o=kicked(u,0.5)
    p(f"   θ = {np.degrees(th):.0f}°, Takt Δ = 0,5, nur C: J nach Takt 0…6 =",np.round(o[:7,1],4).tolist())
p("   Zufällige Anfangsdaten (200), Takt allein: J wechselt bei jedem Takt das Vorzeichen; Mittel über zwei Takte:")
vals=[]
for _ in range(200):
    z=rng.normal(size=(16,2))+1j*rng.normal(size=(16,2)); u,_=np.linalg.qr(z)
    o=kicked(u,0.5); vals.append(np.abs(o[1:,1]+o[:-1,1]).max())
p(f"     max |J_n + J_(n+1)| = {max(vals):.2e} ⇒ J_(n+1) = −J_n exakt; über einen Doppeltakt (= exp(2πG) = −1) bleibt J fest.")
p("")
p("Teil C (Takt + stetige Kern-Verteilung T zwischen den Takten), Start mit Kern-Anteil in Spalte B (θ = 45°), alle 49 Paare; Δ gescannt:")
for Delta in (0.25,0.5,1.0,1.5):
    fr=[];ends=[]
    for A in plus:
        for B in minus:
            o=kicked(start(A,B,np.pi/4,1),Delta,Mcont=1j*Tp)
            Jt=o[:,1]; fr.append((Jt>1e-9).mean())
            # gemittelt über Doppeltakte (Vorzeichenwechsel herausgenommen): J̃_n = (−1)^n J_n
            sgn=(-1)**np.arange(len(Jt)); ends.append(((sgn*Jt)[1:]>1e-9).mean())
    p(f"   Δ = {Delta:4.2f}: Anteil Takte mit J > 0 {np.mean(fr):.2f}; mit (−1)^n·J > 0 (Takt-Vorzeichen herausgerechnet) {np.mean(ends):.2f}")
p("")
p("Einordnung (Erkundung, nicht blind, keine Vorab-Notiz):")
p("  - Kern-Verteilung (T) allein hebt den Zwei-Sonden-Ausschluss NICHT auf: jede Sonde läuft mit J_i = τ_i·f(t), die zwei Sonden spiegeln sich, J ≡ 0.")
p("    Berichtigung der Lesart aus Punkt 39: die Verteilung ersetzt die dritte OP5-Mode nicht von selbst.")
p("  - J > 0 entsteht erst, wenn der Kern (τ = 0) Anteil von der Sonde mit τ = −1 übernimmt (Spalte B). Das ist die Rolle der dritten Mode im OP5-Original.")
p("    Mit T (volle Zeitmatrix) bleibt J dann bis t = 60 positiv (für alle 49 Paare gleich): ein stabiler Zeitpfeil. Bei t = ½ ist aber H < 0 (J'/J ≈ −0,52, nötig > 2),")
p("    ä > 0: keine Expansion am Start. Mit G allein oder G + T kippt J ins Negative.")
p("  - Takt L(e8) kehrt J bei jedem Schritt exakt um (L8 antivertauscht mit C). Ein fester Zeitpfeil (a³ = J/t > 0) passt nur zum Doppeltakt exp(2πG) = −1,")
p("    also zur Spinor-Lesart „voller Takt = zwei Schritte“. Taktlänge Δ in OP5-Zeit bleibt frei (keine Skala).")
p("  Register, Seed-Liste unverändert, OP5 offen.")
open(os.path.join(OUT,'k_op5_kern_takt_out.txt'),'w').write("\n".join(lines)+"\n")
