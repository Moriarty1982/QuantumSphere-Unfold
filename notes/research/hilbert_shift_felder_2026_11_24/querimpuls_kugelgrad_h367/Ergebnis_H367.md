# H367 · Bindet die Feldgleichung den Querimpuls an den Grad der Kugel?

**02.12.2026 · Vorab b2de274 · k595 (Wolfram), k595b (Python) · überwiegend nicht blind · Urteil: trägt teilweise.** Werden drei Querimpulse des H270-Symbols als Drehimpulse der Kugel S³ quantisiert, empfängt der Feldkern über den Austausch mit den Richtungen exakt den Laplace-Wert k(k+2), auf jedem Grad, ohne freien Faktor. Die Dirac-Zahl (k+1)² erscheint auf dem Kern nur, wenn der Tiefenimpuls p₈ den Betrag eins hat. Das ist der freie Faktor b aus H366 unter neuem Namen.

## Ansatz

H_T(k, p₈) = Σ_{a∈T} iΓ_a ⊗ 2J_R,a + p₈ iΓ₈ ⊗ 1 auf ℂ¹⁶ ⊗ ℂ^{k+1}, Γ_μ = L(e_μ) (H270 bei θ = 0), Einheitsradius, T ein Tripel aus {1,…,7}. C = span{1, e₈} ist der Feldkern, A = 1 − C die 14 Richtungen, B = C H_T A der Austausch.

## Befunde (alle 35 Tripel, beide Orientierungen, J_R und J_L)

| Größe | Ergebnis | Lesart |
|---|---|---|
| H_T² auf der ganzen Faser | Minimalpolynom (x − k² − p₈²)(x − (k+2)² − p₈²), Vielfachheiten 8(k+2) und 8k | Dirac-Quadrate mit Verschiebung a = 0 (Spinpartner-Erkundung). Der kubische Zusatz a = 1 entsteht nicht. |
| Austausch BB† | **= k(k+2) C exakt**, unabhängig von p₈, Tripel, Orientierung, J_R oder J_L | Der Kern sieht über den Austausch den skalaren Laplace-Operator der Kugel. Der Faktor ist 1, er kommt aus der Quantisierung, nicht aus einer Wahl. |
| C H_T² C | = (k(k+2) + p₈²) C | Bei p₈² = 1 steht auf dem Kern (k+1)². Der Wert von p₈ ist nicht festgelegt. |
| B†B auf den Richtungen | Rang 2(k+1), Eigenwert k(k+2) | Gleicher Austausch von der Richtungsseite. |
| A H_T² A (nachträglich) | k² + p₈², (k+2)² + p₈², auf dem Austauschträger k(k+2) + 4 + p₈² | Auf dem Austauschträger hat (AHA)² den Wert 4; die Richtungen sehen dort Laplace + 4, nicht (k+1)². |

Kontrollen: k = 0 gibt auf dem Kern 0 (bzw. p₈²). Kommutierende Impulse mit |p⊥|² = k(k+2) geben BB† = k(k+2) C wie in H366. Gerade und Nicht-Gerade verhalten sich gleich, denn jede Wahl von drei Einheiten erfüllt dieselben Clifford-Relationen.

**Warum der Kern genau Laplace sieht:** Die Querterme Γ_aΓ_b (a ≠ b) bilden den Kern in die Richtungen ab, also C Γ_aΓ_b C = 0. Der Krümmungsterm des Dirac-Operators fällt bei der Kompression auf den Kern heraus, übrig bleibt die Summe der Quadrate 4J_R² = k(k+2). Gleichwertig ist das gewichtete Mittel der beiden Dirac-Zweige: (k²(k+2) + (k+2)²k)/(2k+2) = k(k+2).

## Urteil nach Vorab-Kriterien

- Relative Einheit nativ fest: ja (Koeffizient 1 aus dem Kommutator bzw. der Quantisierung).
- Nativer Port mit k(k+2) für alle k: ja, der Feldkern.
- (k+1)² auf dem anderen Port ohne Zusatz: nein. Auf den Richtungen erscheint k(k+2) + 4, auf dem Kern (k+1)² nur bei p₈² = 1.

Damit **trägt teilweise**. Für Marcs Bild aus H365 („M zählt mit Laplace, die Spinorseite mit Dirac“) liefert H367 eine konkrete Fassung: Laplace ist das, was der Kern über den Querimpuls empfängt; Dirac-Quadrate trägt die ganze Faser. Die Zahl (k+1)² des H365-Vergleichs hängt dagegen an p₈² = 1, also an einer Setzung „Tiefenimpuls gleich Kehrwert des Radius“.

**Gesetzt in diesem Test:** Zuordnung von drei Querrichtungen zu den linksinvarianten Feldern von S³, Einheitsradius, Quantisierung p_a → 2J_R,a. **Hergeleitet:** BB† = k(k+2) C für jede solche Zuordnung. **Nachträglich:** Wert k(k+2) + 4 auf dem Austauschträger der Richtungen.

## Werkzeuge und Grenzen

Wolfram Language (MCP-Kernel 15.0.1) ist die Hauptrechnung: Cayley-Dickson-Produkt eigenständig programmiert, 1050 Fälle (35 Tripel × 2 Orientierungen × k = 0…4 × p₈ ∈ {0, 1, 3}) maschinengenau mit Toleranz 10⁻⁹, Spektren für k ≤ 3. Python/SymPy prüft unabhängig mit der Tabelle des Repos exakt: 140 Fälle mit symbolischem p₈ (k = 1, 2), BB† bis k = 6, Zerlegung von A H² A. Beide stimmen überein. Qiskit ist hier nicht geeignet (keine Schaltung, nur Spektren). Ausgaben: [Wolfram](k595_out.txt), [Python](k595b_out.txt). Ein HDL-Guard ist nicht beteiligt.

## Seed-Bilanz

**Zahl gleich:** 7 Zahlen, 2 Bits, 11 Setzungen. S2/C2 (Fläche = Casimir) hat einen weiteren Träger: Die Casimir-Fläche ist der Austausch des Feldkerns mit den Richtungen bei quantisiertem Querimpuls. Gesetzt bleiben die Zuordnung der Querrichtungen zur Kugel und C1. Z1 bleibt gesetzt, OP1 offen. Kein Parameter wurde an β angepasst.

## Bilanz H360–H367 und Weggabel

Sechs Tests trugen teilweise, H365 und H366 waren für die Kugelleiter widerlegt. Die offene Wahl ist von „welcher Operator“ über „welcher Faktor b“ (H366) zu „welcher Tiefenimpuls p₈“ (H367) gewandert. Die Seed-Liste blieb gleich. Weggabel beim Autor: Strang anhalten und H355–H367 als Companion-Runde v5-r06 festhalten (Empfehlung) / prüfen, ob die Feldgleichung p₈ an den Radius bindet (etwa über die Tiefe ½ ln 3 aus H288) / Strang ruhen lassen.

[H270](../op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md) · [H365](../dirac_laplace_frames_h365/Ergebnis_H365.md) · [H366](../hc_portterm_h366/Ergebnis_H366.md) · [Spinpartner](../hc_portterm_h366/Erkundung_Spinpartner.md)
