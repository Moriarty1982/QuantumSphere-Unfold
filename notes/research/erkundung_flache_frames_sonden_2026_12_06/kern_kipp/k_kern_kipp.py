# Erkundung Punkt 70 (Marc Karte „Warum kippt der Kern-Anteil?“, nach Runde v5-r41): J nach dem Kern-Anteil θ entwickeln.
# J = J0 + J1 + J2 mit J0 = D_A + D_B (θ-frei), J1 = 2cs Re(e^{iφ} x_B) (linear, Kreuzterm B-Spalte mit e8-Spalte), J2 = s²(f − D_B + g8) (quadratisch).
# Danach führende Ordnung ohne C/t³: Takt = Spiegelung einer Komponente, Kreuzterm geschlossen.
import os, numpy as np
from collections import defaultdict
_me=os.path.abspath(__file__); HERE=os.path.dirname(_me); KIPP_DIR=HERE
src=open(os.path.join(HERE,'..','takt_regel','k_takt_regel.py')).read().split("# (3) Klassen-Tabelle")[0]
__file__=os.path.join(HERE,'..','takt_regel','k_takt_regel.py')
exec(src.replace("HERE=os.path.dirname(_me)","HERE=os.path.join(os.path.dirname(_me),'..','takt_regel')"))
__file__=_me; HERE=os.path.dirname(_me)
lines.clear()
p("Punkt 70 (Erkundung). Zerlegung J = J0 + J1 + J2 für die 7 × 122 H529-Läufe (Klassen wie Punkt 66; Mittel über t ∈ (2,1; min(t₀, 6,7)) nach dem ersten Takt, vor dem Takt über (½; 2,07)):")
_,X80=kc(E[e8],0); g80=Jc(X80).real; _,XB0=kc(E[ik[10]],0); x0=Jc(XB0,X80)
stat=defaultdict(list)
for kk in range(9,16):
    for i in hits:
        a,b=inv[draws[i][0]],inv[draws[i][1]]
        cl=('P' if a==kk-8 else int(Si[kk,a]), 'k' if b==kk else int(Si[kk,b]))
        th,ph_=draws[i][2],draws[i][3]; c,s=np.cos(th),np.sin(th)
        J0=curves[('A',cl[0])]+curves[('B',cl[1])]; J1=2*c*s*np.real(np.exp(1j*ph_)*xs[cl[1]]); J2=s*s*(f-curves[('B',cl[1])]+g8); J=J0+J1+J2
        U1=2*c*s*np.real(np.exp(1j*ph_)*x0); U2=s*s*(f+g80)
        i0=np.where(J<=0)[0]; tz=tg[i0[0]] if len(i0) else 8.0
        w=(tg>2.1)&(tg<min(tz,6.7)); v=(tg>0.5)&(tg<2.07)
        stat[cl].append((tz>5, np.mean(J0[w]) if w.any() else np.nan, np.mean(J1[w]) if w.any() else np.nan, np.mean(J2[w]) if w.any() else np.nan, np.mean(U1[v]), np.mean(U2[v])))
for cl,v in sorted(stat.items(),key=str):
    v=np.array(v,dtype=float)
    p(f"  (A, B) = {str(cl):10s} oben {int(v[:,0].sum()):3d}/{len(v):3d} | nach Takt: J0 {np.nanmean(v[:,1]):+.4f}  J1 {np.nanmean(v[:,2]):+.4f}  J2 {np.nanmean(v[:,3]):+.4f} | vor Takt: J1 {np.mean(v[:,4]):+.4f}  J2 {np.mean(v[:,5]):+.4f}")
p("  ⇒ Vor dem Takt trägt der lineare Kreuzterm J1 (Treffer-Auswahl wählt φ so). Nach dem Takt bleibt J1 positiv genau bei S_B = −1 (+0,010 bis +0,012),")
p("    bei S_B = +1 wird er klein oder negativ. J0 ist in den Klassen (−1,+1) und (+1,−1) etwa gleich (+0,013/+0,014), entscheidet also nicht; J2 ist klein.")
p("")
p("Führende Ordnung ohne C/t³ (Index-Raum, A = S/√15, A² = −1): ein Viertel Fluss von ½ bis zum Takt gibt v_X = A e_X;")
p("  der Takt W_k wirkt darauf als Spiegelung: S[e_k, e_X] = −1 ⇒ Vorzeichen von e0 kehrt um, S[e_k, e_X] = +1 ⇒ Vorzeichen von e_k kehrt um. Für e8 gilt S[e_k, e8] = +1 (alle k).")
Ai=Si/np.sqrt(15); Ci=np.diag(tau_i)/4
def Rs(s): return np.cos(s)*np.eye(16)+np.sin(s)*Ai
ok=True
for k in range(9,16):
    W=np.eye(16); W[0,0]=0; W[k,k]=0; W[k,0]=1; W[0,k]=-1
    for X in [x for x in range(1,16) if x not in (k,)]:
        v=Ai[:,X].copy(); r=v.copy(); j=0 if Si[k,X]==-1 else k; r[j]=-r[j]; ok&=np.allclose(W@v,r)
p("  Spiegel-Modell exakt für alle k und alle Start-Sonden X ≠ e_k (auch X = e8):",ok,"; S[e_k, e8] = +1 für alle k:",all(Si[k,8]==1 for k in range(9,16)))
p("  Kreuzterm x(s) = (R(s) v_B)ᵀ C (R(s) v_8) nach dem Takt (s = Zeit seit dem Takt), Wolfram exakt (k_kern_kipp_b.wl):")
p("    ohne Takt:      (−1 − cos 2s + √15 sin 2s)/120      (Amplitude 4/120 > Mittel 1/120 ⇒ Vorzeichenwechsel)")
p("    S_B = +1:       (19 − 49 cos 2s + 17√15 sin 2s)/1800 (Amplitude √6736 ≈ 82,1 > 19 ⇒ Vorzeichenwechsel)")
p("    S_B = −1:       (−79 − 11 cos 2s − 9√15 sin 2s)/1800 (Amplitude √1336 ≈ 36,6 < 79 ⇒ nie null)")
ss=np.linspace(0,np.pi,2001); mx=0
for k in range(9,16):
    W=np.eye(16); W[0,0]=0; W[k,k]=0; W[k,0]=1; W[0,k]=-1
    for b in [x for x in range(9,16) if x!=k]:
        vB=W@Ai[:,b]; v8=W@Ai[:,8]
        L=np.array([vB@Rs(s).T@Ci@Rs(s)@v8 for s in ss])
        F=(19-49*np.cos(2*ss)+17*np.sqrt(15)*np.sin(2*ss))/1800 if Si[k,b]==1 else (-79-11*np.cos(2*ss)-9*np.sqrt(15)*np.sin(2*ss))/1800
        mx=max(mx,np.abs(L-F).max())
p(f"    numerisch für alle k, B nachgeprüft: größte Abweichung {mx:.1e}")
p("  Folge von Takten (alle π/2), Kreuzterm je Intervall min/max ·1800:")
ssf=np.linspace(0,np.pi/2,400)
for k,b in ((9,10),(9,11)):
    W=np.eye(16); W[0,0]=0; W[k,k]=0; W[k,0]=1; W[0,k]=-1
    vB=Ai[:,b].copy(); v8=Ai[:,8].copy(); out=[]
    for n in range(4):
        vB=W@vB; v8=W@v8
        L=np.array([vB@Rs(s).T@Ci@Rs(s)@v8 for s in ssf]); out.append((round(L.min()*1800,1),round(L.max()*1800,1)))
        vB=Rs(np.pi/2)@vB; v8=Rs(np.pi/2)@v8
    p(f"    k = {k}, B = e{b} (S_B = {int(Si[k,b]):+d}): {out}")
p("  ⇒ Bei S_B = −1 bleibt das Vorzeichen in den Intervallen nach Takt 1, 2, 3 fest und wechselt erst im vierten (ab t = ½ + 4·π/2 = 6,78):")
p("    das ist genau die obere Stufe der t₀ (6,78–6,95). Bei S_B = +1 wechselt es schon im ersten Intervall.")
open(os.path.join(KIPP_DIR,'k_kern_kipp_out.txt'),'w').write("\n".join(lines)+"\n")
