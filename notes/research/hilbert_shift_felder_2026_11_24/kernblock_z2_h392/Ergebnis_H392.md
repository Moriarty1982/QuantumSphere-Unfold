# H392 · Erkundung: Entscheidet der Kernblock allein Z2 (K = ⅔ bei 45°)?

03.12.2026. **Erkundung** (keine Vorab-Notiz; das Ergebnis war analytisch absehbar und wurde vorab im Thread so angekündigt: der Kopien-Schritt ist auf dem Kern
nur −1). Auftrag: Marc wählte nach H391 die Karte „Kernblock allein weiter“. Rechnung k620 (Python `k620_kern.py` → `k620_out.txt`), Gegenprobe k620b
(Wolfram exakt über den Evaluator, `k620b_out.txt`, aus den Evaluator-Ausgaben zusammengestellt). Rechnung von einem kleinen Modell, Einordnung vom starken
Modell. Python und Wolfram stimmen überein.

**Befund: Der Kernblock allein entscheidet Z2 nicht.** Er legt aber fest, *wo* die Kandidaten liegen.
- **Gruppe auf dem Kern:** Fluss e^{tG} (t = kπ/3) gibt Drehungen um Vielfache von π/2 (ℤ₄); mit C (Spiegelung an 0°) oder J_B = X (Spiegelung an 45°) entsteht
  die Diedergruppe **D4** (Ordnung 8). J_L und ψ wirken auf dem Kern als Identität. **Die Kopien-ℤ₃ wirkt auf dem Kern nur als {+1, −1}** (U_{2π/3}|Kern = −1,
  U_{4π/3}|Kern = +1) und legt keiner Quartik oder Quadratik eine Bedingung auf.
- **D4-invariante Quartiken:** V = a(φ⁴ + χ⁴) + bφ²χ², V(θ) = a − (2a − b)/4 · sin² 2θ. Stationär genau bei θ = k·45°; Krümmung bei 45° = +2(2a − b).
  Also: **Unter D4 sind 0° und 45° die einzigen Kandidaten**, und welcher das Minimum ist, entscheidet allein das Vorzeichen von 2a − b (das Bit aus H386).
- **D4-invariante Quadratiken:** nur |z|²; ein Massenterm wählt keine Richtung.
- **Bestandsquartiken** (alle D4-invariant): ⟨z, C z⟩² (+4) und (3/2(φ² − χ²))² (+9) wollen 45°; ⟨z, J_B z⟩² und ⟨z, X z⟩² (−4) wollen 0° (mit Vorzeichen −g
  aus dem Ausintegrieren, H387, wieder 45°); |z|⁴, ⟨z, G² z⟩², ⟨z, J_L z⟩² flach; ⟨z, L8 z⟩² verschwindet. Wie H386 B2.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Kern-Gruppe aus Fluss und Spiegelungen = D4; Kopien-ℤ₃ auf dem Kern = {±1} | hergeleitet (exakt), nicht blind |
| Unter D4 nur 0° und 45° stationär, Lage = Vorzeichen von 2a − b | hergeleitet (exakt), schon r63 / H386 in anderer Form |
| Vorzeichen von 2a − b | weiterhin gesetzt (Z2) |

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile: „Kernblock allein: Symmetrie D4 lässt nur 0° und 45° zu, Kopien-ℤ₃ wirkt dort nur als ±1; Wahl bleibt das Vorzeichen 2a − b (H392)“.
- **Bilanz H386–H392:** sieben Schritte, das offene Bit ist gleich geblieben (Vorzeichen β = Kanal = Symmetrie der Kernphase). Struktur hergeleitet: Kandidaten
  nur 0°/45°, Wert ⅔ nicht angepasst, Klein-Gruppe der Kompensatoren, Restgruppe πℤ (𝕊) bzw. D4 (Kern).
- **Empfehlung:** Strang Z2 anhalten, H382–H392 als Runde v5-r10 einbauen.
