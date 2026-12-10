# k780 — Der Hopf-Band-Fall: doppelt verzweigte Überlagerung nachgerechnet (exakt, sympy)
# Erkundung, NICHT BLIND (Literatur-Fakten werden aus eigenen Daten nachgerechnet,
# Vorab-Kriterien im Skriptkopf). Keine H-Nummer, keine Vorhersage berührt.
#
# Auftrag: README Prüfschritt 3 — „Verzweigt man nicht längs des Unknotens,
# sondern längs des Hopf-Bandes, ist die doppelte verzweigte Überlagerung eine
# Linsenraum-Kandidatin (möglicherweise RP³ = SO(3) — der Frame-Raum über der
# Kugel). Nachrechnen, nicht setzen."
#
# Datenlage aus dem Bestand: H352/k579 — die Lichtlinie ist eine (1,1)-Kurve
# auf dem Ring-Torus, Hopf-stabil (15/15); k776 — der Verzweigungskreis ist
# die Wand (Ring A–B), die Blattvertauschung die kanonische Z2.
#
# Vorab festgelegte Prüfungen:
#   P1  Verschlingungszahl exakt: Eine (1,1)-Kurve auf dem Rand des Kern-
#       Volltorus verschlingt den Kern genau einmal (algebraischer Schnitt
#       mit einer Seifert-Scheibe des Kerns = meridionale Windung; exakte
#       ganzzahlige Homologie-Rechnung). Kern + Lichtlinie bilden damit
#       einen Hopf-Link.
#   P2  Maschine kontrolliert (Literatur): det(V + Vᵀ) = Ordnung von
#       H1(Σ(K)) für Knoten — Unknoten V = [0] → 0 (Σ = S³, k776), Kleeblatt
#       V = [[-1, 1], [0, -1]] → det = 3 (Σ = L(3,1), Literaturwert).
#   P3  Hopf-Link: Seifert-Matrix des Hülsenannulus V = [±1] (die Abstoßung
#       des Annulus-Kerns verschlingt ihn genau einmal — genau P1).
#       V + Vᵀ = [±2] → H1(Σ) = Z/2, Ordnung 2 → Σ = L(2,1) = RP³ = SO(3)
#       (Identifikation L(2,1) ≅ RP³: Standardklassifikation, Literatur).
#   P4  Kontrollfall Unlink (zwei Komponenten, verschlingen nicht):
#       Hülsenannulus mit V = [0] → H1(Σ) = Z → Σ = S² × S¹ (Literaturwert;
#       unterscheidet den Hopf-Fall sauber vom unverschlungenen Fall).
#
# Grenzen (vorab festgehalten): Die Rechnung sagt nichts darüber, OB die
# Lichtlinie im Projektansatz verzweigt — im jetzigen Ansatz (k776) verzweigt
# nur der Ring (Σ = S³). Der RP³-Fall ist die Variante „auch die Lichtlinie
# trägt Monodromie“; ihre Entscheidung braucht einen topologischen Input aus
# dem Projekt, nicht aus der Literatur. Keine j-Auswahl (Kramers-Grenze).

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

print("k780 - Hopf-Band-Fall: doppelt verzweigte Überlagerung nachgerechnet (exakt)")
print()

# --- P1: Verschlingungszahl (1,1)-Kurve vs Kern, exakt über Torus-Homologie ---
# H1(∂T) = Z·ℓ ⊕ Z·m (Länge, Meridian). Der Meridian m schneidet eine
# Seifert-Scheibe des Kerns algebraisch +1; die Verschlingungszahl einer
# Kurve c = p·ℓ + q·m mit dem Kern ist q (exakt: Schnittform auf ∂T).
ell, m = sp.symbols('ell m', commutative=False)
schnitt_mit_scheibe = sp.Matrix([[0, 1]])          # ⟨ℓ, Scheibe⟩ = 0, ⟨m, Scheibe⟩ = 1
c_lichtlinie = sp.Matrix([1, 1])                   # (1,1)-Kurve (H352/k579)
lk = (schnitt_mit_scheibe * c_lichtlinie)[0]
print(f"P1  Verschlingungszahl der (1,1)-Kurve mit dem Kern: {lk}")
assert lk == 1
# Kontrolle: die (0,1)-Kurve (Meridian) verschlingt 1, die (1,0)-Kurve (Länge) 0
assert (schnitt_mit_scheibe * sp.Matrix([0, 1]))[0] == 1
assert (schnitt_mit_scheibe * sp.Matrix([1, 0]))[0] == 0
print("    => Kern + Lichtlinie bilden exakt einen Hopf-Link (Verschlingung 1).")
print("       (P1 erfüllt, exakt)")
print()

# --- P2: Maschine det(V + Vᵀ) kontrolliert (Knoten) ---
def h1_knoten(V):
    return sp.Matrix(V) + sp.Matrix(V).T

V_unknot = [[0]]
V_trefoil = [[-1, 1], [0, -1]]                     # Standard-Seifert-Matrix Kleeblatt
d_u = sp.det(h1_knoten(V_unknot))
d_t = sp.det(h1_knoten(V_trefoil))
print(f"P2  Unknoten:  V + Vᵀ = {h1_knoten(V_unknot).tolist()},  det = {d_u}   (Literatur: 0, Σ = S³)")
print(f"    Kleeblatt: V + Vᵀ = {h1_knoten(V_trefoil).tolist()},  det = {d_t}   (Literatur: ±3, Σ = L(3,1))")
assert d_u == 0 and abs(d_t) == 3
print("    => Die Maschine liefert die Literaturwerte für beide Kontrollknoten.")
print("       (P2 erfüllt, exakt)")
print()

# --- P3: Hopf-Link — Hülsenannulus ---
V_hopf = [[1]]                                     # Abstoßung des Annulus-Kerns verschlingt ihn einmal (P1)
M_h = h1_knoten(V_hopf)
d_h = sp.det(M_h)
print(f"P3  Hopf-Link: V = {V_hopf},  V + Vᵀ = {M_h.tolist()},  det = {d_h}")
assert d_h == 2
# Smith-Normalform: H1(Σ) = Z/2
snf = smith_normal_form(M_h)
print(f"    Smith-Normalform: {snf.tolist()}  →  H1(Σ) = Z/2, Ordnung 2")
assert snf == sp.Matrix([2])
print("    => Σ(Hopf-Link) hat H1 = Z/2 → Linsenraum L(2,1) = RP³ = SO(3)")
print("       (Identifikation L(2,1) ≅ RP³: Standardklassifikation, Literatur).")
print("       (P3 erfüllt, exakt)")
print()

# --- P4: Kontrolle Unlink ---
V_unlink = [[0]]                                   # Annulus ohne Verdrillung: Abstoßung verschlingt 0
M_u = h1_knoten(V_unlink)
snf_u = smith_normal_form(M_u)
print(f"P4  Unlink: V = {V_unlink},  V + Vᵀ = {M_u.tolist()},  Smith-Normalform: {snf_u.tolist()}")
assert snf_u == sp.Matrix([0])
print("    → Präsentationsmatrix [0]: ein freier Erzeuger ohne Relation,")
print("      also H1(Σ) = Z (unendlich). Literatur: Σ(Unlink₂) = S² × S¹, H1 = Z.")
print("      Der unverschlungene Fall (unendlich) ist vom Hopf-Fall (Z/2, endlich)")
print("      sauber unterschieden — die Verschlingung 1 aus P1 ist es, die die")
print("      Torsion Z/2 erzeugt.")
print("    (P4 erfüllt, exakt)")
print()
print("Fazit: README Prüfschritt 3 nachgerechnet — verzweigt die Überlagerung")
print("nicht nur am Ring, sondern auch an der Lichtlinie (Hopf-Link), ist die")
print("doppelte verzweigte Überlagerung L(2,1) = RP³ = SO(3), der Frame-Raum.")
print("Im jetzigen Ansatz (k776: nur der Ring verzweigt) bleibt es S³; die")
print("Entscheidung zwischen den Varianten braucht einen Projekt-Input (trägt")
print("die Lichtlinie Monodromie?), keinen Literatur-Satz.")
