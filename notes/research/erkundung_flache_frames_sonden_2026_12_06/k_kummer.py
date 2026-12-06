# Erkundung Punkt 24 (Marc 18:55/18:57): Kummer-Fläche (16 Knoten, Konfiguration 16_6) und die 16 Sonden / 16 Sedenion-Einheiten;
# 6 Weierstraß-Punkte ↔ 6 Seed-Zahlen (angepasst / Zuordnung gewählt).
import os, sys, itertools
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)

# --- 1. 16_6 aus sechs Punkten: Knoten = gerade Teilmengen von {1..6} modulo Komplement (= J[2] ≅ F2^4)
P=range(6)
def norm(S):
    S=frozenset(S); C=frozenset(P)-S
    return min(S,C,key=lambda X:(len(X),sorted(X)))
nodes=sorted({norm(S) for k in (0,2,4,6) for S in itertools.combinations(P,k)},key=lambda X:(len(X),sorted(X)))
add=lambda A,B: norm(set(A)^set(B))
theta=[norm(())]+[norm((0,i)) for i in range(1,6)]          # Θ-Divisor: 0 und w1 − wi
tropes={frozenset(add(n,t) for t in theta) for n in nodes}
inc=[[n in T for T in tropes] for n in nodes]
p("1. Knoten:",len(nodes),"(leere Menge + 15 Paare {i,j}); Tropen (Ebenen):",len(tropes))
p("   Knoten je Trope:",sorted({len(T) for T in tropes}),"; Tropen je Knoten:",sorted({sum(r) for r in inc}),
  "; gemeinsame Knoten zweier Tropen:",sorted({len(A&B) for A,B in itertools.combinations(tropes,2)}),"⇒ Konfiguration 16_6")
# Weil-Paarung: <A,B> = |A ∩ B| mod 2
weil=lambda A,B: len(set(A)&set(B))%2

# --- 2. Sedenion-Indizes: e_a e_b = ±e_{a⊕b} ⇒ Einheiten ≅ F2^4 (wie J[2])
p("2. Sedenion-Einheiten e_0..e_15 multiplizieren über den Index als a ⊕ b (Cayley-Dickson), also ebenfalls F2^4.")
vecs=[np.array([(a>>k)&1 for k in range(4)]) for a in range(16)]
# symplektische Formen auf F2^4 (nicht ausgeartet, alternierend)
forms=[]
for bits in itertools.product([0,1],repeat=6):
    W=np.zeros((4,4),int); idx=0
    for i in range(4):
        for j in range(i+1,4): W[i,j]=W[j,i]=bits[idx]; idx+=1
    if round(np.linalg.det(W))%2==1: forms.append(W)
om=lambda W,a,b: int(vecs[a]@W@vecs[b])%2
p("   Zahl der symplektischen Formen auf F2^4 (= Kummer-Strukturen auf den 16 Indizes):",len(forms),"= |GL(4,2)|/|Sp(4,2)| = 20160/720; Sp(4,2) ≅ S6 permutiert die 6 Punkte")
# Assessor-Unterräume (Punkt 22: Blöcke von L(e_i + e_j))
ass=[(i,j) for i in range(1,8) for j in range(9,16) if j!=i+8]
subs={frozenset({0,i,j,i^j}) for i,j in ass}
p("   42 Assessor-Paare (Nullteiler) spannen",len(subs),"verschiedene 2-dim. Unterräume {0, i, j, i⊕j} (die 4×4-Blöcke aus Punkt 22 sind ihre Nebenklassen)")
allsubs={frozenset({0,a,b,a^b}) for a in range(1,16) for b in range(1,16) if a!=b}
p("   (F2^4 hat",len(allsubs),"2-dim. Unterräume; nicht Assessor:",len(allsubs-subs),", darunter die",
  len([S for S in allsubs-subs if all(x<8 for x in S)]),"Oktonion-Geraden (Fano) und",len([S for S in allsubs-subs if any(x>=8 for x in S)]),"weitere)")
iso_counts=[]
for W in forms:
    iso=[S for S in subs if all(om(W,a,b)==0 for a in S for b in S)]
    iso_counts.append(len(iso))
from collections import Counter
p("   Je Kummer-Struktur: wie viele der Assessor-Unterräume sind isotrop (Göpel) statt nicht isotrop (Rosenhain)?",dict(sorted(Counter(iso_counts).items())))
# Kern/Bahnpartner: Paare (k, k+8) = Nebenklassen von {0,8}
p("   Kern-Paar {e0, e8} (Punkt 18) = Untergruppe {0, 8}; Bahnpartner (k, k+8) = ihre 8 Nebenklassen; in jeder Kummer-Struktur ist {0,8} ein Knotenpaar,")
p("   die Translation um den Knoten 8 vertauscht die 16 Knoten paarweise (wie die harte Bahnpartner-Kopplung).")
# Fano-Geraden: isotrop?
fano=[S for S in allsubs if all(x<8 for x in S)]
fc=Counter(sum(all(om(W,a,b)==0 for a in S for b in S) for S in fano) for W in forms)
p("   Isotrope Fano-Geraden (von 7) je Kummer-Struktur:",dict(sorted(fc.items())))
best=[k for k,W in enumerate(forms) if iso_counts[k]==max(iso_counts)]
p("   Grund (lineare Algebra, nicht Struktur): jede Form hat 15 isotrope von 35 Geraden: 3 im Oktonion-Teil {0..7}, 3 durch e8, 9 unter den Assessor-Geraden.")
p("   ⇒ Nullteiler, Fano-Geraden und Kern-Paar wählen keine der 28 Kummer-Strukturen aus; die Zuordnung Sonden ↔ Knoten ist bis auf diese Wahl offen.")
p("   Größte Zahl isotroper Assessor-Unterräume:",max(iso_counts),"von",len(subs),"(bei",len(best),"Strukturen); kleinste:",min(iso_counts))

# --- 3. Sechs Seeds als Weierstraß-Punkte (angepasst)
Z={'Z1 β_sym':0.5494056,'Z2 K':2/3,'Z3 φ':0.0395773,'Z4 λ':2/3,'Z6 m_τ [GeV]':1.77686,'Z7 Δm²₃₁ [10⁻³ eV²]':2.511}
p("3. Seeds als Weierstraß-Punkte der Kurve y² = Π (x − Z_i) (angepasst, Einheiten von Z6/Z7 frei gewählt):")
for k,v in Z.items(): p(f"   {k} = {v}")
vals=list(Z.values()); dmin=min(abs(a-b) for a,b in itertools.combinations(vals,2))
p("   kleinster Abstand zweier Punkte:",dmin,"⇒ Z2 = Z4 = 2/3 fallen zusammen: Doppelwurzel, Diskriminante 0, die Kurve hat einen Knoten (geometrisches Geschlecht 1);")
p("   die Jacobische ist nicht mehr kompakt, die Kummer-Fläche entartet (keine 16 getrennten Knoten).")
# Kreuzverhältnisse (Rosenhain-Form): drei Punkte nach 0, 1, ∞
def rosenhain(pts):
    a,b,c=pts[:3]; f=lambda x:((x-a)*(b-c))/((x-c)*(b-a))
    return [f(x) for x in pts[3:]]
p("   Allgemein: sechs Punkte bestimmen die Fläche nur über 3 Kreuzverhältnisse (Rosenhain λ₁, λ₂, λ₃); 3 der 6 Werte sind frei verschiebbar (Möbius).")
p("   Die Einheiten von Z6, Z7 ändern die Kreuzverhältnisse (5 verschiedene Werte, 0/1/∞ an β, K, Z7; Rest m_τ, φ): m_τ in MeV statt GeV",
  np.round(rosenhain([0.5494056,2/3,2.511,1776.86,0.0395773]),6).tolist(),"statt",np.round(rosenhain([0.5494056,2/3,2.511,1.77686,0.0395773]),6).tolist())
# dimensionslose Variante: Z2 und Z4 getrennt? zeigen, dass jede Zuordnung mit Z2 = Z4 entartet
p("   Ohne Z2 = Z4 (z. B. nur 5 verschiedene Werte + ∞ als sechster Punkt) wäre die Fläche wieder glatt, aber das ist eine weitere Wahl.")
open(os.path.join(OUT,'k_kummer_out.txt'),'w').write("\n".join(lines)+"\n")

# Grafik: klassisches Bild der 16_6 als 4×4-Gitter (Trope = Zeile ∪ Spalte eines Knotens ohne ihn selbst)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(12.5,6))
lab=[f"e{4*r+c}" for r in range(4) for c in range(4)]
for a,(r0,c0),seeds in [(ax[0],(0,0),None),(ax[1],(1,2),["β_sym","K","φ","λ","m_τ","Δm²₃₁"])]:
    T=[(r0,c) for c in range(4) if c!=c0]+[(r,c0) for r in range(4) if r!=r0]
    for r in range(4):
        for c in range(4):
            on=(r,c) in T; me=(r,c)==(r0,c0)
            a.add_patch(plt.Circle((c,-r),0.3,color=("#f6ad55" if on else ("#2b6cb0" if me else "#e2e8f0")),ec="black"))
            a.text(c,-r,lab[4*r+c],ha="center",va="center",fontsize=10,color="white" if me else "black")
    if seeds:
        for (r,c),sd in zip(T,seeds): a.text(c,-r-0.42,sd,ha="center",va="top",fontsize=9,color="#c05621")
    a.set_xlim(-0.6,3.6); a.set_ylim(-3.9,0.6); a.set_aspect("equal"); a.axis("off")
ax[0].set_title("Kummer-Konfiguration 16₆: 16 Knoten = 16 Sonden/Einheiten\nTrope (Ebene) = Zeile ∪ Spalte ohne den Knoten selbst: 6 Knoten (orange)",fontsize=10)
ax[1].set_title("Angepasst: 6 Seeds auf die 6 Knoten einer Trope gelegt\n(Zuordnung gewählt; Z2 = Z4 = ⅔ ⇒ als Weierstraß-Punkte entartet)",fontsize=10)
fig.text(0.5,0.02,"Jeder Knoten liegt auf 6 Tropen, zwei Tropen teilen 2 Knoten. Beschriftung e_k = Darstellung; 28 gleichwertige Kummer-Strukturen auf den 16 Indizes.",ha="center",fontsize=9)
plt.tight_layout(rect=(0,0.05,1,1)); plt.savefig(os.path.join(OUT,"kummer_16_6.png"),dpi=120)
