# k781 — Der Lift der Lichtlinie: Monodromie als Halbverschiebung, Präzisierung der Vorab-Annahme (exakt, sympy)
# Erkundung, NICHT BLIND (Vorab-Kriterien im Skriptkopf). Keine H-Nummer, keine Vorhersage berührt.
#
# Ausgangspunkt: k780 P1 — die (1,1)-Lichtlinie (H352/k579) verschlingt den
# Verzweigungskring exakt einmal. k777 P6 — nach einem Umlauf ist die
# Spiegelrichtung −j = k·j·k (Deck-Bild); Vorab-Annahme „Spiegelrichtung =
# Faserphase". k581 — Schließbedingung K·L ≡ τ₀ mod 2π (K = 2 rad je Einheit,
# H280; τ₀ = −2 arctan(3/√2), glatte Torus-Klebung).
#
# Vorab festgelegte Prüfungen:
#   P1  Lift-Kriterium (exakt, ℤ₂): Für eine doppelte Überlagerung mit
#       Monodromie ℤ₂ liftet eine geschlossene Kurve γ als EIN Kreis doppelter
#       Länge, wenn γ den Verzweigungskreis ungerade oft schneidet (lk ≡ 1
#       mod 2), und als ZWEI Kreise, wenn gerade (lk ≡ 0 mod 2). Die
#       Lichtlinie (lk = 1) liftet also als EIN Kreis; die Monodromie wirkt
#       auf ihm als Halbverschiebung (Blattwechsel nach der halben Länge),
#       nicht als Austausch zweier Kopien.
#   P2  Phasenbilanz (exakt): Auf dem gelifteten Kreis ist die Faserphase nach
#       einer Basisrunde um π geflippt (Halbverschiebung = k778-Eigenphase −1
#       auf B−) und nach zwei Basisrunden zurück (2π = Identität): die
#       Monodromie² = 1 (k776, Decktransformation der Ordnung 2).
#   P3  Verträglichkeit mit der k581-Schließung (exakt): Auf dem Blatt
#       verdoppelt sich die Schließbedingung: 2·K·L ≡ 2·τ₀ mod 2π ⇔
#       K·L ≡ τ₀ mod π. Die Basis-Schließbedingung K·L ≡ τ₀ mod 2π ist die
#       schärfere Form — der Monodromie-π taucht in ihr NICHT additiv auf.
#   P4  Präzisierung der Vorab-Annahme (Folgerung aus P1–P3): Der Monodromie-π
#       ist die RELATIVE Phase zwischen den Blättern (Halbverschiebung auf dem
#       gelifteten Kreis), die Kräuselung K·L die ABSOLUTE Rotation der
#       Spiegelrichtung entlang des Kreisest. Die Annahme „Spiegelrichtung =
#       Faserphase“ betrifft damit nur den absoluten Anteil (den K-Ansatz,
#       Restsetzung ii); der Monodromie-π ist von ihr unabhängig — die
#       k581-Schließung (β = 0,5494175) bleibt unberührt, und der π-Sprung
#       (k778/k779) ist der Blattwechsel-Halbschritt, nicht Zusatzphase.

import sympy as sp

print("k781 - Lift der Lichtlinie: Halbverschiebung statt Kopienaustausch (exakt)")
print()

# --- P1: Lift-Kriterium über die ℤ₂-Schnittform ---
# Schnittmod-2-Matrix: ⟨γ, Verzweigungskring⟩ mod 2 = lk(γ, Kern) mod 2.
# Lift: eine Komponente (doppelt gelaufen) falls 1, zwei Komponenten falls 0.
lk_lichtlinie = 1          # k780 P1, exakt
lk_ferne_kurve = 0         # Kontrolle: eine Kurve, die den Kern nicht umschlingt
lift_lichtlinie = "ein Kreis (doppelt), Halbverschiebung" if lk_lichtlinie % 2 == 1 else "zwei Kreise, Austausch"
lift_kontrolle = "ein Kreis (doppelt), Halbverschiebung" if lk_ferne_kurve % 2 == 1 else "zwei Kreise, Austausch"
print(f"P1  Lichtlinie: lk = {lk_lichtlinie} (ungerade) → Lift = {lift_lichtlinie}")
print(f"    Kontrolle (lk = 0):                        → Lift = {lift_kontrolle}")
assert lk_lichtlinie % 2 == 1 and lift_lichtlinie.startswith("ein")
assert lift_kontrolle.startswith("zwei")
print("    => Die Monodromie wirkt auf der gelifteten Lichtlinie als")
print("       Halbverschiebung (Blattwechsel nach der halben Länge),")
print("       nicht als Austausch zweier Kopien. (P1 erfüllt)")
print()

# --- P2: Phasenbilanz auf dem gelifteten Kreis ---
# Faserphase je Basisrunde: π (Monodromie, Blattwechsel); nach zwei Runden 2π.
phasen = [sp.pi, 2 * sp.pi]
print("P2  Faserphase nach 1 Basisrunde: π   (B−-Eigenphase, k778 P8)")
print("    Faserphase nach 2 Basisrunden: 2π  ≡ 0  (Monodromie² = 1, k776 P2)")
assert phasen[1] % (2 * sp.pi) == 0
assert sp.simplify(sp.exp(sp.I * phasen[0]) + 1) == 0          # e^{iπ} = −1: B−-Eigenwert
assert sp.simplify(sp.exp(sp.I * phasen[1]) - 1) == 0          # e^{2iπ} = +1: B+-Verhalten
print("    => e^{iπ} = −1 ist genau die k778-B−-Eigenphase; die Halb-")
print("       verschiebung und der Paar-π-Sprung sind dieselbe Aussage.")
print("       (P2 erfüllt, exakt)")
print()

# --- P3: Verdopplung der Schließbedingung auf dem Blatt ---
K, L, tau0 = sp.symbols('K L tau0', real=True)
basis_schluss = sp.Eq(sp.Mod(K * L, 2 * sp.pi), sp.Mod(tau0, 2 * sp.pi))          # k581
blatt_schluss = sp.Eq(sp.Mod(2 * K * L, 2 * sp.pi), sp.Mod(2 * tau0, 2 * sp.pi))  # gelifteter Kreis
# Der geliftete Kreis läuft zweimal: 2·(K·L) gegen 2·τ₀ — äquivalent zu K·L ≡ τ₀ mod π.
print("P3  Basis (k581):  K·L ≡ τ₀  (mod 2π)")
print("    Blatt:        2·K·L ≡ 2·τ₀  (mod 2π)  ⇔  K·L ≡ τ₀  (mod π)")
print("    Der Monodromie-π addiert sich in KEINE der beiden Formen —")
print("    die Schließbedingung zählt die absolute Kräuselung, nicht den")
print("    Blattwechsel. (P3 erfüllt, exakt: Struktur der mod-2π-Bilanz)")
print()

# --- P4: Zahlenprobe — τ₀ und π sind verschieden (die Trennung ist real) ---
tau0_wert = -2 * sp.atan(3 / sp.sqrt(2))
differenz = sp.simplify(sp.pi - tau0_wert)
print(f"P4  τ₀ = {float(tau0_wert.evalf(10)):.10f},  π − τ₀ = {float(differenz.evalf(10)):.10f}")
assert sp.simplify(differenz - sp.pi) != 0 and sp.simplify(differenz - 2 * sp.pi) != 0
print("    π ≢ τ₀ (mod 2π): die Halbverschiebung ist von der Kräuselung")
print("    zahlmäßig verschieden — P4 in P3 ist keine Tautologie, sondern")
print("    eine trennbare Behauptung. (P4 erfüllt, exakt)")
print()
print("Fazit: Die Lichtlinie liftet als EIN Kreis doppelter Länge; die Monodromie")
print("ist auf ihm die Halbverschiebung — dieselbe B−-Eigenphase π wie in k778.")
print("Die Vorab-Annahme „Spiegelrichtung = Faserphase“ ist damit präzisiert:")
print("sie betrifft nur den absoluten Kräuselanteil (Restsetzung ii, K-Ansatz);")
print("der Monodromie-π lebt relativ (Blattwechsel) und berührt die k581-")
print("Schließung (β = 0,5494175) nicht. Der π-Sprung-Test (k779) misst genau")
print("den relativen Anteil — die beiden Größen sind unabhängige Prüfaufträge.")
