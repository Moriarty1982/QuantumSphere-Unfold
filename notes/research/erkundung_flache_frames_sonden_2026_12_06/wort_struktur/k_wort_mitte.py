# Erkundung Punkt 60, Teil 2: Mitte Q_L(c)Q_R(c) = exp(π/2 (L+R)(ĉ)), Regel der Indizes, Kontrollen
import os, itertools, collections
import numpy as np
from scipy.linalg import expm
_SELF=os.path.abspath(__file__); HERE=os.path.dirname(_SELF); D0=os.path.dirname(HERE)
src=open(os.path.join(D0,'k_gemischt.py')).read().split('p("")\np("Alle 16 Seitenmuster')[0].replace("_C=os.path.abspath(__file__)","_C=os.path.join(D0,'k_gemischt.py')")
exec(src); lines.clear()
def p(*a): s_=" ".join(str(x) for x in a); print(s_,flush=True); lines.append(s_)
I=np.eye(16)
def LZ(z): i,j,s=z; return (L[i]+s*L[j])/np.sqrt(2)
def RZ(z): i,j,s=z; return (R[i]+s*R[j])/np.sqrt(2)
sp=collections.Counter(); spm=collections.Counter()
for z in sorted(zd):
    S_=LZ(z)+RZ(z); D_=LZ(z)-RZ(z)
    sp[tuple(np.round(np.sqrt(np.abs(np.linalg.eigvalsh(-(S_@S_)))),6))]+=1
    spm[tuple(np.round(np.sqrt(np.abs(np.linalg.eigvalsh(-(D_@D_)))),6))]+=1
p("Frequenzen von L(ẑ)+R(ẑ):",dict(sp))
p("Frequenzen von L(ẑ)−R(ẑ):",dict(spm))
z=sorted(zd)[0]; Mid=expm(np.pi/2*LZ(z))@expm(np.pi/2*RZ(z))
p(f"Mitte Q_L Q_R für ẑ = {z}: ganzzahlig {np.allclose(Mid,np.rint(Mid))}, Einträge {sorted(set(np.round(np.abs(Mid.ravel()),4)))}")
# Regel: die beiden Werte x,y der Indizes i⊕j: unten k = x⊕y, oben k ∈ {x,y}
vals=range(9,16); rule={}
for x,y in itertools.combinations(vals,2): rule[(x,y)]=sorted({x^y,x,y})
p("Regel (Lesart): ein Index-Paar {x, y} ⊂ {9..15} gibt W_k genau für k ∈ {x⊕y, x, y}; das ist V = {0, x⊕y, x, y} aus Punkt 53 ohne 0. Beispiele:",
  {f"{x},{y}":v for (x,y),v in list(rule.items())[:5]})
p("e8 ist nie x⊕y (x⊕y ≤ 7) und nie ein Index-Wert i⊕j (9..15) ⇒ kein W_8 aus gespiegelten Wörtern; nur −1 auf (e0, e8).")
open(os.path.join(HERE,'k_wort_mitte_out.txt'),'w').write("\n".join(lines)+"\n")
ok=True
for z in sorted(zd):
    i,j,s=z; zv=(E[i]+s*E[j])/np.sqrt(2)
    Mid=expm(np.pi/2*LZ(z))@expm(np.pi/2*RZ(z))
    H=I-2*np.outer(E[0],E[0])-2*np.outer(zv,zv)
    ok&=np.allclose(Mid,H)
p("Mitte Q_L(ĉ)Q_R(ĉ) = −1 auf der Ebene (e0, ĉ), +1 sonst (Halbdrehung durch die Zeit in Richtung des Nullteilers), alle 84:",ok)
open(os.path.join(HERE,'k_wort_mitte_out.txt'),'w').write("\n".join(lines)+"\n")
