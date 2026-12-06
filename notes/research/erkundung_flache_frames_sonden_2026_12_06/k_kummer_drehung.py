# Erkundung Punkt 29 (Marc 19:43, Karte „Drehung statt Vorzeichen prüfen“).
# Statt Vorzeichen je Kante trägt jede Kante eine Drehung, die die Sonde wirklich weiterbewegt:
# Oktant-Paar p → q = Bewegung um d = p⊕q, Bahnpaar = Bewegung um 8. Umlauf p → q → q⊕8 → p⊕8 → p ⇒ Umlauf-Operator H = X8·Xd·X8·Xd.
# Varianten: X = L (Linksmultiplikation, Vierteldrehung, L² = −1), X = R (rechts), gemischt; dazu L_a R_a (beidseitig) und Rahmenwechsel.
import os, sys
import numpy as np
from collections import Counter
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)
S=cd_mult(16); E=np.eye(16)
L=[np.array([S(E[a],E[b]) for b in range(16)]).T for a in range(16)]
R=[np.array([S(E[b],E[a]) for b in range(16)]).T for a in range(16)]
def spec(H):
    ev=np.linalg.eigvals(H); c=Counter(int(round(abs(np.angle(z))/np.pi*180)) for z in ev)
    return ", ".join(f"{k}°×{n}" for k,n in sorted(c.items()))
D=[d for d in range(1,16) if d!=8]
p("Vorab: L_a² = R_a² = −1 für a ≠ 0 (Vierteldrehung in 8 Ebenen):",all(np.allclose(L[a]@L[a],-np.eye(16)) and np.allclose(R[a]@R[a],-np.eye(16)) for a in range(1,16)))
p("L8 antivertauscht mit allen L_d (d ≠ 0, 8):",all(np.allclose(L[8]@L[d],-L[d]@L[8]) for d in D),
  "; R8 mit allen R_d:",all(np.allclose(R[8]@R[d],-R[d]@R[8]) for d in D),
  "; L8 vertauscht mit allen R_d:",all(np.allclose(L[8]@R[d],R[d]@L[8]) for d in D))
p("")
p("Umlauf-Operator H = X8·Xd·X8·Xd, Drehwinkel der 16 Eigenwerte (0° = Zeit positiv, 180° = Umkehr), alle 14 Bewegungen d:")
for nm,A,B in [("alle Kanten links (L8, Ld)",L,L),("alle Kanten rechts (R8, Rd)",R,R),("Bahnpaar rechts, Oktant links (R8, Ld)",R,L),("Bahnpaar links, Oktant rechts (L8, Rd)",L,R)]:
    c=Counter(spec(A[8]@B[d]@A[8]@B[d]) for d in D)
    p(f"   {nm}: {dict(c)}")
# gemischt: welcher Unterraum ist +1?
ok=True
for d in D:
    H=R[8]@L[d]@R[8]@L[d]
    plus=[i for i in range(16) if np.allclose(H@E[i],E[i])]
    minus=[i for i in range(16) if np.allclose(H@E[i],-E[i])]
    ok&= sorted(plus)==sorted({0,8,d,d^8}) and len(minus)==12
p("   gemischt: +1 genau auf {e0, e8, e_d, e_d⊕8} (= der Kern-Kreis durch d), −1 auf den 12 übrigen, für alle d:",ok)
# Vergleich mit Tafel-Vorzeichen (Punkt 28): Umlauf auf e_p mit Kanten-Vorzeichen sgn[c_i,c_i+1]
sgn=np.zeros((16,16),int)
for a in range(16):
    for b in range(16):
        v=S(E[a],E[b]); sgn[a,b]=int(round(v[a^b]))
agree=0; tot=0
for a in range(16):
    for b in range(16):
        if b in (a,a^8): continue
        h=sgn[a,b]*sgn[b,b^8]*sgn[b^8,a^8]*sgn[a^8,a]
        d=a^b; H=R[8]@L[d]@R[8]@L[d]
        agree+= int(np.allclose(H@E[a],h*E[a])); tot+=1
p(f"   gemischte Lesart trifft das Tafel-Vorzeichen aus Punkt 28 auf e_p: {agree} von {tot}")
p("")
p("Rahmenwechsel je Sonde (beliebige Drehung g_p): H ↦ g_p H g_p⁻¹. Ist H = −1, bleibt es −1 (zentral) — keine Wahl der Rahmen hebt den Umlauf auf.")
p("Zweimal umlaufen: H² = +1 in jeder Variante:",all(np.allclose(np.linalg.matrix_power(A[8]@B[d]@A[8]@B[d],2),np.eye(16)) for A,B in [(L,L),(R,L)] for d in D))
p("")
dg=all(np.allclose(L[a]@R[a],np.diag(np.diag(L[a]@R[a]))) for a in range(1,16))
p("Beidseitig L_a R_a (x ↦ e_a x e_a): diagonal, also e_p ↦ ±e_p ohne Bewegung:",dg,"; Winkel:",spec(L[3]@R[3]),
  "⇒ Umlauf trivial +1, aber die Kante bewegt die Sonde nicht (wieder nur ein Vorzeichen).")
open(os.path.join(OUT,'k_kummer_drehung_out.txt'),'w').write("\n".join(lines)+"\n")
