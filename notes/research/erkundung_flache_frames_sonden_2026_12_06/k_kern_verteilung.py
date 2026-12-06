# Erkundung Punkt 39 (Marc 21:33/21:36): Braucht es ein Austauschteilchen? Idee: der Vermittler ist eine Energieverteilung auf die anderen Sonden, angeregt vom Kern.
# Rechnung im Sonden-Raum (Zuordnung aus Punkt 35, Schnitt längs E). Start: Anregung im Kern (Sonde (0,+) = e0, Partner (4,+) = e8).
# Erzeuger H (hermitesch, H = i·A mit A reell antisymmetrisch):
#   (a) G = −½L(e8) − R(e8);  (b) linke Kanten nur auf Oktant-Paaren + Bahnpaaren (Graph aus Punkt 28);  (c) volle Zeitmatrix T aus Punkt 33 (alle 120 Paare);
#   (d) Nullteiler L(z), z = (e1 + e10)/√2 (Punkte 22/23).
# Gemessen: zeitgemittelte Besetzung je Sonde (Mittel über t ∈ [0, 200]), Anteil, der den Kern verlässt.
# Kontrolle OP5: zwei Moden allein geben J = tr C = 0 (Zwei-Sonden-Ausschluss); dritte, M-neutrale Mode = Kern-Nullmode (Punkt 22).
import os, sys, itertools
import numpy as np
from collections import Counter
from scipy.linalg import expm
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'k_kummer_halbebene.py')).read().split("open(os.path.join(OUT,'k_kummer_halbebene_out.txt')")[0]
exec(src.replace("OUT = sys.argv[1]","_o = sys.argv[1]"))
lines.clear()
l=[x for x,_,_ in sel if side(x)==sE][0]; idx=dict(zip(probes,l))
Lm=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
Rm=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
P=np.zeros((16,16))
for i,pr in enumerate(probes): P[l[i],i]=1
tp=lambda A:P.T@A@P     # Index-Raum → Sonden-Raum
G=-0.5*Lm[8]-Rm[8]
Tt=np.zeros((16,16))
for a in range(16):
    for b in range(16):
        if a!=b: Tt[b,a]=S(E[a^b],E[a])[b]        # Schritt a → b mit L(e_{a⊕b}) (linke Kante, Punkt 32/33)
A_edges=np.zeros((16,16))
for x,y in oct_edges+bp_edges:
    i,j=probes.index(x),probes.index(y); A_edges[j,i]=Tt[l[j],l[i]]; A_edges[i,j]=Tt[l[i],l[j]]
z=(E[1]+E[10])/np.sqrt(2); Lz=np.array([S(z,E[j]) for j in range(16)]).T
gens={"(a) G":tp(G),"(b) linke Kanten auf dem Sonden-Graph":A_edges,"(c) volle Zeitmatrix (120 Paare)":tp(Tt)/np.sqrt(15),"(d) Nullteiler L(z)":tp(Lz)}
core=[probes.index((0,1)),probes.index((4,1))]
ts=np.linspace(0,200,2001)
names=[f"{k}{'+' if s>0 else '−'}" for k,s in probes]
for nm,A in gens.items():
    assert np.allclose(A,-A.T)
    H=1j*A; w,V=np.linalg.eigh(H)
    psi0=np.zeros(16); psi0[core[0]]=1
    # zeitgemittelte Besetzung (exakt über Eigenzerlegung, entartete Blöcke berücksichtigt)
    c=V.conj().T@psi0
    avg=np.zeros(16)
    for e in np.unique(np.round(w,9)):
        m=np.abs(np.round(w,9)-e)<1e-9
        proj=V[:,m]@c[m]; avg+=np.abs(proj)**2
    left=1-avg[core].sum()
    reached=[names[i] for i in range(16) if avg[i]>1e-9]
    p(f"{nm}: zeitgemittelt im Kern {avg[core].sum():.3f}, auf den übrigen Sonden {left:.3f}; erreicht {len(reached)} von 16 Sonden: {reached}")
    if left>1e-9:
        p("      Verteilung außerhalb des Kerns:",{names[i]:round(avg[i],3) for i in range(16) if avg[i]>1e-9 and i not in core})
p("")
# Grenzfall zwei Sonden / zwei Sektoren: OP5 mit u n×2, u†u = 1, J = tr(u†Cu)
sy=np.array([[0,-1j],[1j,0]]); C2=np.diag([1,-1])/4
u=expm(-1j*0.3*sy)@np.eye(2)
p("Zwei Sonden (n = 2): J = tr(u†Cu) =",round(np.trace(u.conj().T@C2@u).real,12),"= tr C für jedes unitäre u ⇒ keine laufende Zeit (Zwei-Sonden-Ausschluss, OP5).")
M3=np.zeros((3,3),complex); M3[:2,:2]=sy; C3=np.diag([1,-1,0])/4
u3=np.zeros((3,2),complex); u3[:2,0]=np.array([2,-1+1j])/np.sqrt(6); u3[2,1]=1
p("Drei Moden (OP5-Original): dritte Mode ist Nullmode von M und C; J =",round(np.trace(u3.conj().T@C3@u3).real,6),"> 0 bei t = ½ (H = 2/3, ä/a = 4/9).")
Lzi=1j*Lz; ev=np.linalg.eigvalsh(Lzi); null=np.abs(ev)<1e-9
kern_null=np.allclose(Lz@E[0]*0,0) 
p("Nullteiler-Kopplung i·L(z): Nullmoden",int(null.sum()),"; L(z)·e0 =",np.round(Lz@E[0],3).tolist()[:4],"…, ‖L(z)·e0‖ =",round(np.linalg.norm(Lz@E[0]),3),
  "; Nullraum enthält Kern-Anteil:",round(np.linalg.norm(np.linalg.svd(Lz)[2][-4:][:,[0,8]]),3))
open(os.path.join(OUT,'k_kern_verteilung_out.txt'),'w').write("\n".join(lines)+"\n")
