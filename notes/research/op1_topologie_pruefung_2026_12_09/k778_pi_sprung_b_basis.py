# k778 — Der transversale π-Sprung in der B±-Basis (exakt, sympy)
# Erkundung, NICHT BLIND (Strukturprüfung, Vorab-Kriterien im README-Nachtrag).
#
# Vorhersage der Überlagerungsstruktur (k776/k777): Ein einzelner Durchgang
# durch die Wand (transversal) ist die Blattvertauschung — ein Deck-Transport
# der Ordnung 2 — und kippt die antisymmetrische Paar-Superposition: relative
# Phase π zwischen B+ und B−.
#
# Räumtrennung (Korrektur gegenüber dem ersten Entwurf, siehe README):
#   Strangraum:  C, A sind die σ_x-Eigenvektoren (Pole ±b_C); ihre
#                Superpositionen Φ± = (C ± A)/√2 liegen auf der b_S-Achse.
#   Paarraum:    Basis |CC⟩, |AA⟩; B± = (CC ± AA)/√2 (Dephasierung-Notiz).
#                Die Monodromie wirkt hier als Austausch CC ↔ AA (σ_x im
#                Paarraum) — derselbe Austausch, unter dem in der Notiz der
#                Kraus-Operator √p|B+⟩⟨B−| das Vorzeichen wechselt.
# Vorab-Annahmen (vor der Auswertung festgehalten):
#   I1  Blatt e₊ = CC-Konfiguration, Blatt e₋ = AA-Konfiguration (k776 P2
#       liefert nur die Vertauschung selbst; die Zuordnung ist Identifikation).
#   I2  Die Monodromie ist Blattvertauschung (Austausch), nicht Phasendrehung
#       eines Einzelblatts. Die Alternative M' = diag(+1,−1) auf (CC,AA)
#       würde B+ ↔ B− tauschen statt π zu geben und ist durch k776 P2
#       ausgeschlossen (Decktransformation, kein Phasentransport).
#
# Vorab festgelegte Prüfungen:
#   P8  Im Paarraum wirkt die Monodromie M als Austausch CC ↔ AA, also
#       diag(+1, −1) in der B±-Basis: B+ bleibt, B− kehrt das Vorzeichen —
#       relative Phase π zwischen den Sektor-Superpositionen.
#   P9  Im Strangraum liegen Φ± = (C ± A)/√2 exakt auf der b_S-Achse
#       (⟨σ_z⟩ = ±1, ⟨σ_x⟩ = 0): dieselbe Achsenlage wie im Kugelbild.
#   P10 Der Port-Weight p₊ = (1 + b_C)/2 ist unter der Monodromie invariant
#       (b_C bleibt) — der nichtselektive HC sieht den π-Sprung nicht;
#       verträglich mit der dokumentierten Nichtselektivität und mit H121.
#   P11 Konsequenz für messbare Kanäle: Der Vorzeichenwechsel lebt ausschließlich
#       in der B−-Amplitude (Kohärenz αβ* → −αβ* in der B±-Basis); alle
#       Besetzungswahrscheinlichkeiten bleiben einzeln erhalten oder werden als
#       Paar vertauscht. Die dokumentierte HC-Portmessung dephasiert die B±-Basis
#       (löscht die CC–AA-Kohärenz), die Paaroperator-Notiz misst nur
#       Wahrscheinlichkeiten/Dämpfungsfaktoren — beide sind π-blind.
#       Testbar bleibt der Sprung nur interferometrisch in kohärenten
#       Paarkanälen (Wand in einem Arm, Rekombination, Projektion auf B±) —
#       Prüfauftrag für v5-r48.

import sympy as sp

print("k778 - Der transversale π-Sprung in der B±-Basis (exakt)")
print()

sx = sp.Matrix([[0, 1], [1, 0]])          # Monodromie/Blattvertauschung (k776 P2)
sz = sp.Matrix([[1, 0], [0, -1]])         # Parität

# ============ Paarraum: Basis |CC⟩, |AA⟩ ============
cc = sp.Matrix([1, 0])                    # |CC⟩
aa = sp.Matrix([0, 1])                    # |AA⟩

# Monodromie als Blattvertauschung (I1, I2): CC ↔ AA
M = sx
assert M * cc == aa and M * aa == cc
assert M**2 == sp.eye(2) and M == M.T and M == M.H   # Ordnung 2, unitär+hermitesch

Bp = (cc + aa) / sp.sqrt(2)
Bm = (cc - aa) / sp.sqrt(2)

# --- P8: Monodromie auf B± ---
mbp = sp.simplify(M * Bp)
mbm = sp.simplify(M * Bm)
print("P8  M·B+ = B+ :", sp.simplify(mbp - Bp) == sp.zeros(2, 1))
print("    M·B- = -B-:", sp.simplify(mbm + Bm) == sp.zeros(2, 1))
assert sp.simplify(mbp - Bp) == sp.zeros(2, 1)
assert sp.simplify(mbm + Bm) == sp.zeros(2, 1)
print("    => Monodromie = diag(+1, −1) in der B±-Basis: B− trägt die")
print("       Eigenphase −1, relative Phase π zwischen den Paar-")
print("       Superpositionen. (P8 erfüllt, exakt)")
print()

# --- P9: Strangraum — Φ± auf der b_S-Achse ---
C = sp.Matrix([1, 1]) / sp.sqrt(2)        # Pol +b_C (σ_x-Eigenwert +1)
A = sp.Matrix([1, -1]) / sp.sqrt(2)       # Pol −b_C (σ_x-Eigenwert −1)
assert sx * C == C and sx * A == -A       # σ_x wirkt hier als diag(+1,−1) auf {C,A}
for name, v in [("Φ+", (C + A) / sp.sqrt(2)), ("Φ-", (C - A) / sp.sqrt(2))]:
    vz = sp.simplify((v.conjugate().T * sz * v)[0])
    vx = sp.simplify((v.conjugate().T * sx * v)[0])
    print(f"P9  ⟨σ_z⟩({name}) = {vz},  ⟨σ_x⟩({name}) = {vx}")
    assert vz == (1 if name == "Φ+" else -1) and vx == 0
print("    => Φ± liegen exakt auf der b_S-Achse (Sektorachse, Kugelbild):")
print("       die Achsenlage des Kugelbilds reproduziert sich im Strangraum.")
print("       (P9 erfüllt, exakt)")
print()

# --- P10: Port-Weight invariant (Strangraum, allgemein) ---
th = sp.symbols('theta', real=True)
psi = sp.Matrix([sp.cos(th / 2), sp.sin(th / 2)])   # allg. reiner Zustand
bc = sp.simplify((psi.conjugate().T * sx * psi)[0])  # ⟨σ_x⟩ = b_C
psi2 = sx * psi
bc_nach = sp.simplify((psi2.conjugate().T * sx * psi2)[0])
print(f"P10 allgemein: b_C(ψ) = {bc},  b_C(σ_x ψ) = {bc_nach}")
assert sp.simplify(bc - sp.sin(th)) == 0
assert sp.simplify(bc_nach - bc) == 0
print("    (äquivalent algebraisch: b_C(σ_xψ) = ψ†σ_x³ψ = ψ†σ_xψ, da σ_x² = 1)")
print("    => p₊ = (1 + b_C)/2 ist invariant: der nichtselektive HC-Port")
print("       sieht den π-Sprung nicht. (P10 erfüllt, exakt)")
print()

# --- P11: Wo lebt das Vorzeichen? ---
alpha, beta = sp.symbols('alpha beta', real=True)
psi_p = alpha * Bp + beta * Bm            # Zustand im Paarraum
rho = psi_p * psi_p.conjugate().T
rho_nach = sp.simplify(M * rho * M)

koh_b = sp.simplify((Bp.conjugate().T * rho * Bm)[0])   # ⟨B+|ρ|B−⟩ (B±-Basis)
# Kohärenz in der B±-Basis nach Monodromie:
# einfacher: direkt die Amplituden — ψ' = M ψ
psi_nach = sp.simplify(M * psi_p)
a_n = sp.simplify((Bp.conjugate().T * psi_nach)[0])
b_n = sp.simplify((Bm.conjugate().T * psi_nach)[0])
print("P11 ψ = α·B+ + β·B−  →  M·ψ =")
print(f"    α' = {a_n},   β' = {b_n}")
assert sp.simplify(a_n - alpha) == 0 and sp.simplify(b_n + beta) == 0
koh_nach = sp.simplify((Bp.conjugate().T * rho_nach * Bm)[0])
print(f"    ⟨B+|ρ|B−⟩ = {sp.simplify(koh_b)},   danach = {koh_nach}")
assert sp.simplify(koh_nach + koh_b) == 0
# Besetzungswahrscheinlichkeiten: in B±-Basis unverändert, in (CC,AA)-Basis vertauscht
pBp = sp.simplify((Bp.conjugate().T * rho * Bp)[0])      # |α|²
pBp_n = sp.simplify((Bp.conjugate().T * rho_nach * Bp)[0])
pBm = sp.simplify((Bm.conjugate().T * rho * Bm)[0])      # |β|²
pBm_n = sp.simplify((Bm.conjugate().T * rho_nach * Bm)[0])
pcc = sp.simplify((cc.conjugate().T * rho * cc)[0])
paa = sp.simplify((aa.conjugate().T * rho * aa)[0])
pcc_n = sp.simplify((cc.conjugate().T * rho_nach * cc)[0])
paa_n = sp.simplify((aa.conjugate().T * rho_nach * aa)[0])
assert sp.simplify(pBp_n - pBp) == 0 and sp.simplify(pBm_n - pBm) == 0
assert sp.simplify(pcc_n - paa) == 0
assert sp.simplify(paa_n - pcc) == 0
print("    => α bleibt, β kehrt das Vorzeichen: der π-Sprung lebt NUR in der")
print("       B−-Amplitude (Kohärenz αβ* → −αβ*). Besetzungen: B±-Basis")
print("       unverändert, (CC,AA)-Basis vertauscht als Paar — keine")
print("       Einzelmessung von Wahrscheinlichkeiten sieht ihn.")
print("    => Die dokumentierte HC-Portmessung dephasiert die B±-Basis")
print("       (Dephasierung-Notiz: löscht die CC–AA-Kohärenz), die")
print("       Paaroperator-Notiz misst nur Dämpfungsfaktoren — beide π-blind.")
print("       Testbar nur interferometrisch: Überlagerung aus Wand-Arm und")
print("       wandfreiem Arm, Rekombination, Projektion auf B±.")
print("       (P11 erfüllt, exakt) — Prüfauftrag v5-r48.")
print()
print("Fazit: Der transversale π-Sprung ist exakt diag(+1,−1) auf B± (Eigenphase")
print("−1 des antisymmetrischen Paarkanals), unsichtbar für den nichtselektiven")
print("HC-Port und für Wahrscheinlichkeitsmessungen, sichtbar nur in kohärenten")
print("Paarkanälen mit Wand-Durchgang in einem Arm.")
