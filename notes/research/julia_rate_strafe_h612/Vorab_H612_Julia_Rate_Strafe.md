# Vorab H612 (k885): Die Rate am 3-Zyklus der Julia-Abbildung als Rate der Strafe λ/|k| (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H611: „Julia-Rate für λ/|k|“ (Multiplikator bzw.
Fluchtrate am 3-Zyklus von F_c als Kandidat für die gesetzte Rate der Strafe, λ = ¼ bzw. ½).

## Vorwissen geprüft
- `notes/research/licht_vermittler_zeit_2026_11_24/` (k249): F_c(w) = 1/conj(w² + c), c = −1 + iγ; bei γ = 0 superanziehender Zyklus
  0 → −1 → ∞ → 0, bei γ ≠ 0 anziehender 3-Zyklus (Fläche ±9,902754 bei γ = ±0,05; +1,717962 bei γ = 0,237533). γ = 0,237533 ist der Zählwert
  γ_M von Frame M (Domagala–Lewandowski, `qam/editions/v5_expanded_masses.tex`), weitere Bestandswerte γ_T = 0,127384, γ_P = 0,274067
  (`openai_148_149_fulltext_2026_11_23/`). Ein Multiplikator des Zyklus ist im Bestand nicht berechnet (git grep „Multiplikator“, „multiplier“: keine
  Julia-Stelle).
- H611 (`julia_dimension_zaehlung_h611/`): F = conj∘h, h(w) = 1/(w² − 1), F∘F = h∘h, hyperbolisch, δ = 1,296, widerlegt als Zählung.
- H605–H608: Rand sin θ* = 1/(4λ); λ = ½ ⇔ „Verstimmung = Frequenz“ (H606), λ = ¼ Vollstabilitätspunkt mit Rapidität ½ ln 3 (H607) und
  Einheitsgewicht des Projektors (H608), beide in Einheiten der Frequenz |k| gesetzt. H609: λ = ¼ = 1/N mit N = 4 Koch-Kopien (nur umbenannt).

## Handrechnung (vor der Rechnung)
Bei γ = 0 hat F³ am Punkt 0 den lokalen Grad 4 (0 → −1 Grad 2 über den kritischen Punkt 0, −1 → ∞ einfacher Pol Grad 1, ∞ → 0 Grad 2 über den
kritischen Punkt ∞): F³(w) ≈ a·w̄⁴ bzw. a·w⁴ (Böttcher-Exponent 4). 1/4 = λ = ¼ wäre damit exakt, aber nur als „lokaler Grad = 2 · 2“, also dieselbe
Vier wie in H609 (nicht blind). Für γ ≠ 0 ist |μ(γ)| = Π |F′(w_i)| über den Zyklus, |F′(w)| = 2|w|/|w² + c|², stetig in γ ⇒ jeder Zielwert ist durch
Wahl von γ erreichbar (Fit); nur Bestandswerte von γ zählen.

## Frame
Rechnung in der Ebene der Abbildung (Konvention F, Karte M; T gleich nach Julia_Frames). Übergang „ein Iterationsschritt ↔ Einheit 1/|k| der
Strafe“ ist gesetzt (kein Wörterbuch im Bestand); geprüft wird nur, ob dimensionslose Raten die Zahlen ¼, ½ (λ) oder 1 (t = 2λ = 1 bei λ = ½) treffen.

## Lesarten (vorab fest)
- **R1 (γ = 0, exakt):** lokaler Grad d des superanziehenden Zyklus von F³; Rate 1/d.
- **R2 (γ ∈ {γ_M, γ_T, γ_P}):** Multiplikator |μ| des anziehenden 3-Zyklus; vier Raten r_a = |μ|, r_b = |μ|^{1/3}, r_c = −ln|μ|/3, r_d = −ln|μ|.
- **R3 (γ = 0, Julia-Menge):** Ljapunow-Exponent χ des Maßes maximaler Entropie (gleich gewichtete Urbilder, Urbildbaum wie k884, n bis 20,
  Drei-Schritt-Mittel); Raten χ, 1/χ, ln 2/χ, χ/ln 2.
- Ziele Z = {¼, ½, 1}.

## Kriterien (vorab)
- **a (Rechnung):** R1 exakt (Reihe von F³ um 0, zwei Werkzeuge); Zyklen bei γ_M, γ_T, γ_P konvergiert (Abstand < 10⁻¹²), |μ| < 1; χ mit Spannweite
  ≤ 0,01 über zwei Startpunkte; Wolfram reproduziert |μ(γ_M)| auf 10⁻⁶.
- **b1:** Eine Rate aus R2 oder R3 trifft ein Ziel aus Z mit Abstand < 10⁻³, und unter 2000 zufälligen γ ∈ [0,05; 0,40] (Saat 612, dieselben vier
  R2-Raten, dieselbe Toleranz) hat höchstens ein Anteil p ≤ 0,05 einen Treffer.
- **b2:** R1 trifft ¼ (erwartet, nicht blind); zählt allein nur als Umbenennung (dieselbe Vier wie H609).
- **c:** Eine Bestandsstelle verbindet Multiplikator, Fluchtrate oder Iterationsschritt der Julia-Abbildung mit der Strafe, dem Kompensator, λ
  oder der Frequenz |k|.
- **Urteil:** trägt = b1 und c; trägt teilweise = b1 ohne c; nur umbenannt = nur b2 (b1 nicht erfüllt); widerlegt = auch b2 nicht erfüllt;
  a nicht erfüllt ⇒ kein Urteil, Rechnung nachbessern.

## Erwartung (vor der Rechnung)
R1 gibt ¼ exakt (Umbenennung), R2/R3 ohne Treffer ⇒ nur umbenannt.

## Seed-Liste
Könnte senken: gesetzte Rate der Strafe λ/|k| (H605–H608; kein eigener Seed-Eintrag, steht hinter „Kompensator als Strafe auf das Feld“ und
u² = 0). Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, mpmath) `k885_test_h612.py` → `k885_out.txt`; Wolfram-Gegenprobe `k885b_gegenprobe.wl` (Reihe von F³ exakt, FindRoot für den Zyklus
bei γ_M, Multiplikator).
