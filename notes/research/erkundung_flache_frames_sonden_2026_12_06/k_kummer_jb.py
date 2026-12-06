# Erkundung Punkt 37 (Marc 20:54, Karte „Sonden-Tausch = J_B prüfen“).
# σ_L = Tausch der zwei Sonden auf allen Lichtlinien-Halbachsen (k = 1, 3, 5, 7), Punkt 36. Vergleich mit J_B:
#   (a) J_B im Bestand als Operator: J_B = L(e8)·C, C = diag(1^8, −1^8) (H386, H389, k617, k685): e_a ↦ ±e_{a⊕8}.
#   (b) J_B im Bild als Frame-Tausch auf dem Dublett (E, B): σ_x = Spiegel an der Lichtlinie L1 (r51, frame_bridge_commutant.py): (k, s) ↦ (2 − k, −s).
# Geprüft: Zyklen-Struktur, ob σ_L als Index-Abbildung eine Algebra-Symmetrie ist (F2-linear, Vorzeichen-Automorphismus), Verhalten gegen G und J_B.
import os, sys, itertools
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'k_kummer_halbebene.py')).read().split("open(os.path.join(OUT,'k_kummer_halbebene_out.txt')")[0]
exec(src.replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
selE=[l for l,_,_ in sel if side(l)==sE]
L=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
R=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
C16=np.diag([1]*8+[-1]*8); JB=L[8]@C16; G=-0.5*L[8]-R[8]
p("J_B = L(e8)·C: J_B² =",("+1" if np.allclose(JB@JB,np.eye(16)) else ("−1" if np.allclose(JB@JB,-np.eye(16)) else "?")),
  "; bildet jedes e_a auf ±e_{a⊕8} ab:",all(abs(JB[a^8,a])==1 for a in range(16)),"; J_B G J_B⁻¹ = −G:",np.allclose(JB@G@np.linalg.inv(JB),-G),
  "; = G:",np.allclose(JB@G@np.linalg.inv(JB),G))
sL=lambda k,s:(k,-s) if k%2==1 else (k,s)
mL1=lambda k,s:((2-k)%8,-s)
rot180=lambda k,s:((k+4)%8,s)
def cyc(f): 
    c=Counter()
    for pr in probes:
        if f(*pr)!=pr: c['getauscht']+=1
    return c['getauscht']//2
p("Transpositionen auf den 16 Sonden: σ_L",cyc(sL),"; Spiegel an L1 (Frame-Tausch σ_x)",cyc(mL1),"; Drehung 180° (Bahnpaar = Index ⊕ 8, also J_B als Operator)",cyc(rot180))
p("   ⇒ σ_L ist weder J_B als Operator (Bahnpaar-Tausch, 8 Transpositionen) noch der Spiegel an L1 (8 Transpositionen).")
p("   Bei k = 1 stimmen σ_L und der Spiegel an L1 überein (beide tauschen M ↔ T); an E, B und L2 verschieden.")
# Index-Abbildung π = l∘σ_L∘l⁻¹: Algebra-Symmetrie?
vec=lambda a:np.array([(a>>i)&1 for i in range(4)])
res=Counter()
for l in selE:
    idx=dict(zip(probes,l)); inv={v:k for k,v in idx.items()}
    pi=[idx[sL(*inv[a])] for a in range(16)]
    lin=all(pi[a^b]==pi[a]^pi[b] for a in range(16) for b in range(16))
    plus8=all(pi[a^8]==pi[a]^8 for a in range(16))
    # Vorzeichen-Automorphismus? suche ε mit ε_{ab}... prüfe ob Strukturkonstanten bis auf Vorzeichen-Umeichung erhalten: Produkt-Indizes reichen (π linear nötig)
    P=np.zeros((16,16)); 
    for a in range(16): P[pi[a],a]=1
    commG=np.allclose(P@np.abs(G)@P.T,np.abs(G))
    commJB=np.allclose(P@np.abs(JB)@P.T,np.abs(JB))
    res[(lin,plus8,commG,commJB)]+=1
p("σ_L als Index-Abbildung π (je Zuordnung): (F2-linear, π(a⊕8) = π(a)⊕8, |G| erhalten, |J_B| erhalten):",dict(res))
p("   F2-linear ist nötig für jede Vorzeichen-Permutation, die die Sedenion-Multiplikation erhält ⇒ σ_L ist keine Algebra-Symmetrie.")
# Vertauscht σ_L mit dem Bahnpaar-Tausch (Drehung 180°) und mit dem Spiegel an L1?
comp=lambda f,g:(lambda k,s:f(*g(k,s)))
p("σ_L vertauscht mit Drehung 180° (J_B als Operator):",all(comp(sL,rot180)(*pr)==comp(rot180,sL)(*pr) for pr in probes),
  "; mit Spiegel an L1:",all(comp(sL,mL1)(*pr)==comp(mL1,sL)(*pr) for pr in probes))
# Bleiben Spiegel an L1 und Drehung 180° in der Auswahl (HC, Schnitt längs E)?
selset={l for l,_,_ in sel}
for nm,f in (("Spiegel an L1",mL1),("Drehung 180°",rot180),("σ_L",sL),("σ_L ∘ Spiegel an L1",comp(sL,mL1))):
    r=Counter()
    for l in selE:
        idx=dict(zip(probes,l)); l2=tuple(idx[f(*pr)] for pr in probes)
        r[(l2 in selset) and side(l2)==sE]+=1
    p(f"   {nm}: bleibt in der Auswahl (HC-Regel + Schnitt längs E): {dict(r)}")
open(os.path.join(OUT,'k_kummer_jb_out.txt'),'w').write("\n".join(lines)+"\n")
