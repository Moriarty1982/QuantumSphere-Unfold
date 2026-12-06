# Erkundung Punkt 21: Liste möglicher Kopplungen (Katalog, Zählung der freien Parameter). Keine Anpassung.
import os, sys, itertools
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)

# --- Geometrie: 16 Sonden bei k·45° ± d
d=16.2218
ang=[(k*45+s*d)%360 for k in range(8) for s in (+1,-1)]
def perm(f):
    out=[]
    for a in ang:
        b=f(a)%360; j=int(np.argmin([min(abs(b-c),360-abs(b-c)) for c in ang])); out.append(j)
    assert sorted(out)==list(range(16)); return out
gens={'rot45':lambda a:a+45,'rot90':lambda a:a+90,'spiegelE':lambda a:-a,'spiegelLicht':lambda a:90-a}
def group(names):
    G={tuple(range(16))}; P=[perm(gens[n]) for n in names]; frontier=list(G)
    while frontier:
        g=frontier.pop(); 
        for q in P:
            h=tuple(q[i] for i in g)
            if h not in G: G.add(h); frontier.append(h)
    return G
partner=perm(lambda a:a+180)
def orbits_pairs(G,diag=True):
    seen=set(); orbs=[]
    for i in range(16):
        for j in range(i if diag else i+1,16):
            if (i,j) in seen: continue
            o={tuple(sorted((g[i],g[j]))) for g in G}; seen|=o; orbs.append(o)
    return orbs
p("A. Geometrische (lageabhängige) Kopplungen der 16 Sonden, symmetrische Matrix K = Kᵀ")
p("   ohne Symmetrie: 16·17/2 =",16*17//2,"Parameter (136; davon 16 Diagonale)")
for label,names in [("D4 (Drehung 90°, Spiegel an E-Achse; enthält Spiegel an Lichtlinie = J_B)",['rot90','spiegelE']),
                    ("Z4 (nur Drehung 90°, händig)",['rot90']),
                    ("D8 (auch Drehung 45°: Achse ↔ Lichtlinie, E/B-Konvention H297)",['rot45','spiegelE'])]:
    G=group(names); orb=orbits_pairs(G); offd=[o for o in orb if all(a!=b for a,b in o)]
    hard=[o for o in offd if any(partner[a]==b for a,b in o)]
    p(f"   {label}: Gruppenordnung {len(G)}, Bahnen der Sonden {len({min(g[i] for g in G) for i in range(16)})}, "
      f"invariante Parameter {len(orb)} (Diagonale {len(orb)-len(offd)}, Kopplungen {len(offd)}); Bahnpartner-Klasse (hart) {len(hard)}, übrige {len(offd)-len(hard)}")
    if names==['rot90','spiegelE']:
        for o in offd:
            a,b=sorted(next(iter(o))); dw=min(abs(ang[a]-ang[b]),360-abs(ang[a]-ang[b]))
            p(f"      Klasse: Winkelabstand {dw:6.2f}°, {len(o)} Paare{'  (Bahnpartner, hart)' if partner[a]==b else ''}")
# Wege-Klassen aus Punkt 11 (gekreuzte Grenzen)
p("   Wege-Klassen nach gekreuzten Grenzen (Punkt 11): 8/32/32/32/16 Paare ⇒ 5 Stärken (0 = Oktant-Paar mit positiver Zeit, 4 = Bahnpartner)")
p("   Aktivierung A ∈ {−1, 0, +1} je Klasse: 3^5 = 243 Muster; Schleifenbedingung (gerade Zahl −1) nach Punkt 15")

p("")
p("B. Algebraische Kopplungen (Hermitesch: i·L für antisymmetrisches reelles L, oder reell symmetrisch)")
S=cd_mult(16); E=np.eye(16)
Lm=lambda x: np.array([S(x,E[j]) for j in range(16)]).T
p("   B1 Vierteldrehungen i·L(e_k), k = 1..15:", 15, "Generatoren; alle antisymmetrisch:", all(np.allclose(Lm(E[k]),-Lm(E[k]).T) for k in range(1,16)), "; Eigenwerte ±1, keine Nullmode")
p("      darunter i·L(e8) = X ⊗ J (Bahnpartner, Kern-Vierteldrehung, Punkt 18)")
sym=asym=other=0; nul=[]
for i in range(1,16):
    for j in range(1,16):
        if i==j: continue
        M=Lm(E[i])@Lm(E[j])
        if np.allclose(M,M.T): sym+=1
        elif np.allclose(M,-M.T): asym+=1
        else: other+=1
p(f"   B2 Doppeldrehungen L(e_i)L(e_j), i ≠ j (210): antisymmetrisch (→ i·M) {asym}, symmetrisch (reell, direkt) {sym}, gemischt {other} (die 84 Assessor-Paare; nutzbar als Hermitescher Teil (M + Mᵀ)/2)")
diag=[]
for i in range(1,8):
    for j in range(9,16):
        if j==i+8: continue
        for s in (1,-1):
            x=(E[i]+s*E[j])/np.sqrt(2); L=Lm(x); ev=np.linalg.eigvalsh(1j*L)
            diag.append(int(np.sum(np.abs(ev)<1e-9)))
p(f"   B3 Nullteiler-Kopplungen i·L(x), x = (e_i ± e_j)/√2 (Assessor-Diagonalen): {len(diag)}; Nullmoden je {sorted(set(diag))} (wie der 0-Eintrag im OP5-Selektor)")
C8=cd_mult(8); E8=np.eye(8)
phi=np.array([[C8(E8[i],E8[j]) for j in range(8)] for i in range(8)])[1:,1:,1:]
p("   B4 7D-Kreuzprodukt i(n ×), n ∈ Im 𝕆: 7 Parameter (Richtung n), Spektrum immer ±1 (je 3) + 1 Nullmode; Symmetrie G₂; 7 Fano-Geraden = 7 Drei-Moden-Kopien (Punkt 19/20)")
# 8x2
Y={'1':np.eye(2),'σ_x':np.array([[0,1],[1,0]]),'σ_z':np.diag([1,-1]),'J':np.array([[0,-1],[1,0]])}
cnt_h=0
for k in range(8):
    X=np.array([C8(E8[k],E8[j]) for j in range(8)]).T
    for n,y in Y.items():
        T=np.kron(X,y)
        if np.allclose(T,T.T) or np.allclose(T,-T.T): cnt_h+=1
p(f"   B5 Produkte 8 ⊗ 2: X = L_𝕆(e_k) (8) ⊗ Y ∈ {{1, σ_x, σ_z, J}} (4): 32 Bausteine, davon symmetrisch oder antisymmetrisch (Hermitesch machbar) {cnt_h}")
p("")
p("C. Selektor (Zeitmatrix) C = diag(τ)/4, τ ∈ {−1, 0, +1}^n: 7D 3^7 = 2187, 16D 3^16; mit D4-Symmetrie und Kern-Paar 0 nur wenige (siehe A)")
p("D. Gesetzte Skalare des OP5-Laufs: κ, ρ_vac, Anfangsdaten u (n×2, u†u = I), Stärken der gewählten Kopplungen")
open(os.path.join(OUT,'k_kopplungen_out.txt'),'w').write("\n".join(lines)+"\n")
