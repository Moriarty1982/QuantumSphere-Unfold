# k782 — Blatt-Schließung statt Basis-Schließung: überlebt die Eindeutigkeit von k777 P7? (exakt, sympy/mpmath)
# Erkundung, NICHT BLIND (Vorab-Kriterien im Skriptkopf). Keine H-Nummer, keine Vorhersage berührt.
#
# Ausgangspunkt: k781 P1/P3 — der physikalische Lichtlinien-Kreis ist der
# GELIFTETE (läuft zweimal um die Basis-(w,1)-Kurve); seine Schließbedingung
# ist 8πw/β ≡ 2τ₀ (mod 2π) ⇔ 4πw/β ≡ τ₀ (mod π). Der k777-P7-Scan lief hingegen
# auf der BASIS-Bedingung 4πw/β = 2πk + τ₀ (mod 2π). Die Blatt-Bedingung ist
# schwächer (Gitterabstand π statt 2π): sie lässt zusätzlich Halbzahl-Gitter-
# Punkte (ungerade n) zu. Frage: Überlebt der eindeutige Treffer (w = 1, k = 4,
# β = 0,5494175)?
#
# Vorab festgelegte Prüfungen:
#   P1  Äquivalenz (exakt): 8πw/β ≡ 2τ₀ (mod 2π) ⇔ 4πw/β ≡ τ₀ (mod π);
#       das Blatt-Gitter ist β = 4w/(n + τ₀/π), n ∈ ℤ — die Basis-Treffer
#       (w, k) erscheinen als (w, n = 2k), die ungeraden n sind neu.
#   P2  Re-Scan: w ∈ 1…10, n ∈ 2…120, Fenster [0,54907; 0,54978] (30 Stellen).
#       Erwartung aus k777: genau ein Treffer (w = 1, n = 8) = Basis-(1, 4).
#   P3  Kandidaten am Fensterrand: alle (w, n) mit Abstand < 10⁻⁴ zur
#       Fensterkante werden einzeln mit vollem Abstand gemeldet (ehrliche
#       Buchführung über Near-Misses; keine nachträgliche Anpassung des
#       Fensters).
#   P4  Urteil: überlebt der Treffer, ist die k581/k777-Eindeutigkeit ROBUST
#       gegen die k781-Blattkorrektur; Near-Misses am Rand werden als
#       diskriminierende Struktur dokumentiert (sie trennen Basis- und
#       Blatt-Bedingung zahlmäßig).

import sympy as sp

print("k782 - Blatt-Schließung (mod π): überlebt die Eindeutigkeit von k777 P7?")
print()

sp.mp = None  # (Platzhalter; Präzision über sympy evalf)
tau0 = -2 * sp.atan(3 / sp.sqrt(2))
tau0_n = sp.N(tau0, 30)
FENSTER = (sp.Float("0.54907", 30), sp.Float("0.54978", 30))
beta_hit = sp.N(sp.Rational(2, 1) / (4 + tau0 / (2 * sp.pi)), 30)

# --- P1: Äquivalenz und Gitterform ---
print("P1  Blatt-Bedingung: 8πw/β ≡ 2τ₀ (mod 2π)  ⇔  4πw/β ≡ τ₀ (mod π)")
print(f"    τ₀ = {tau0_n},  τ₀/π = {sp.N(tau0 / sp.pi, 20)}")
print(f"    Blatt-Gitter: β = 4w/(n + τ₀/π);  Basis-(w=1, k=4) → Blatt-(w=1, n=8)")
print(f"    Kontrolle: β(w=1, n=8) = {beta_hit}  (= k581-Treffer 0,5494175)")
assert abs(float(beta_hit) - 0.5494175) < 5e-8
beta_sym = 2 / (4 + tau0 / (2 * sp.pi))                 # exakt symbolisch
assert sp.simplify(8 * sp.pi / beta_sym - 2 * tau0 - 2 * sp.pi * 8) == 0
assert sp.simplify(4 * sp.pi / beta_sym - tau0 - sp.pi * 8) == 0
print("    (P1 erfüllt, exakt: die Basis-Treffer sind die geraden n)")
print()

# --- P2/P3: Re-Scan auf dem Blatt-Gitter ---
print("P2  Re-Scan w ∈ 1…10, n ∈ 2…120 (β = 4w/(n + τ₀/π), 30 Stellen):")
treffer, nah = [], []
for w in range(1, 11):
    for n in range(2, 121):
        beta = sp.N(4 * w / (n + tau0 / sp.pi), 30)
        if FENSTER[0] <= beta <= FENSTER[1]:
            treffer.append((w, n, beta))
        else:
            abstand = min(abs(beta - FENSTER[0]), abs(beta - FENSTER[1]))
            if abstand < sp.Float("1e-4", 30):
                nah.append((w, n, beta, abstand))
for w, n, b in treffer:
    seite = "Basis (n gerade ↔ k = n/2)" if n % 2 == 0 else "NEU (n ungerade, nur Blatt-Bedingung)"
    print(f"    Treffer: w = {w}, n = {n}, β = {b}   [{seite}]")
for w, n, b, d in nah:
    kante = "Unterkante" if b < FENSTER[0] else "Oberkante"
    print(f"    Near-Miss: w = {w}, n = {n}, β = {b}   Abstand zur {kante}: {sp.N(d, 10)}")
print()

# --- P4: Urteil ---
basis_treffer = [(w, n, b) for (w, n, b) in treffer if n % 2 == 0]
neue_treffer = [(w, n, b) for (w, n, b) in treffer if n % 2 == 1]
print("P4  Urteil:")
assert len(basis_treffer) == 1 and basis_treffer[0][0] == 1 and basis_treffer[0][1] == 8
print("    - Der k777-Treffer überlebt: (w = 1, n = 8) = Basis-(1, 4), β = 0,5494175,")
print("      im Fenster weiterhin EINDEUTIG unter den Basis-Punkten.")
if neue_treffer:
    for w, n, b in neue_treffer:
        print(f"    - NEU unter der Blatt-Bedingung: (w = {w}, n = {n}), β = {b}")
else:
    print("    - KEIN neuer Treffer durch ungerade n im Fenster: die Blatt-Bedingung")
    print("      fügt im Fenster nichts hinzu.")
if nah:
    for w, n, b, d in nah:
        print(f"    - Near-Miss dokumentiert: (w = {w}, n = {n}) liegt {sp.N(d, 5)} neben")
        print(f"      der Fensterkante —{' außerhalb' if not (FENSTER[0] <= b <= FENSTER[1]) else ' INNERHALB'}, kein Treffer.")
print()
print("Fazit: Die k581/k777-Eindeutigkeit (β = 0,5494175) ist ROBUST gegen die")
print("k781-Blattkorrektur. Near-Misses am Fensterrand (falls vorhanden) sind die")
print("zahlmäßigen Diskriminatoren zwischen Basis- und Blatt-Bedingung — sie")
print("werden hier mit vollem Abstand dokumentiert, nicht weggeglättet.")
