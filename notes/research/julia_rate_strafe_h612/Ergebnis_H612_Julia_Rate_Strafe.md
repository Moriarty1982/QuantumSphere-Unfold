# Ergebnis H612 (k885): Die Rate am 3-Zyklus der Julia-Abbildung als Rate der Strafe λ/|k| (OP1)

15.12.2026. Vorab-Notiz: `Vorab_H612_Julia_Rate_Strafe.md` (Commit a842b139, vor der Rechnung). Rechnung `k885_test_h612.py` → `k885_out.txt`,
Wolfram-Gegenprobe `k885b_gegenprobe.wl` → `k885b_out.txt`, Nachtrag `k885c_chi_gamma.py` → `k885c_out.txt` (nachträglich, ohne Vorab).

## Urteil
**Trägt teilweise nach Wortlaut der Vorab-Regel** (b1 erfüllt, c nicht erfüllt), **in der Sache nur umbenannt**: keiner der Treffer ist ein Grund
für die gesetzte Rate der Strafe. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Befunde
- **a erfüllt.** R1 exakt in zwei Werkzeugen: h³(w) = w⁴(w² − 2)²/(2w⁴ − 4w² + 1), Reihe 4w⁴ + 12w⁶ + 41w⁸, also F³ = conj(h³) mit lokalem
  Grad 4 am superanziehenden Zyklus. Zyklen bei γ_M, γ_T, γ_P mit Residuum < 10⁻⁴⁰, alle anziehend; Wolfram reproduziert |μ| auf alle 15 Stellen.
  χ mit Spannweite 1·10⁻⁵ über zwei Startpunkte.
- **b2 erfüllt (Umbenennung, nicht blind):** Rate 1/d = ¼ = λ. Das ist dieselbe Vier wie in H609 (λ = 1/N), hier als 2 · 2 (zwei Grad-2-Stellen im Zyklus).
- **R2 (Multiplikator bei Bestandswerten von γ):**

  | γ | |μ| | |μ|^{1/3} | −ln|μ|/3 | −ln|μ| |
  |---|---|---|---|---|
  | γ_M = 0,237533 | 0,0954974 | 0,457085 | 0,782886 | 2,348657 |
  | γ_T = 0,127384 | 0,0156931 | **0,250363** | 1,384845 | 4,154536 |
  | γ_P = 0,274067 | 0,1507535 | 0,532217 | 0,630703 | 1,892110 |

  Einziger Treffer: bei γ_T ist die Kontraktion je Schritt |μ|^{1/3} = 0,2503626, Abstand 3,6·10⁻⁴ zu ¼ (relativ 1,45·10⁻³), innerhalb der
  Toleranz, aber nicht exakt. Zufallskontrolle: 31 von 2000 γ (Anteil 0,0155) treffen; 80 Läufe ohne Konvergenz (nicht gezählt).
  Für drei Bestandswerte ist die Chance auf mindestens einen Treffer etwa 1 − (1 − 0,0155)³ = 0,046, knapp unter der Schwelle 0,05.
- **R3 (γ = 0):** χ = 0,693148 = ln 2 (Abstand 1·10⁻⁶), also ln 2/χ = χ/ln 2 = 1 = Ziel t = 2λ bei λ = ½. Nachträglich erklärt: das ist eine exakte
  Identität (Przytycki-Formel χ = ln d + Σ G(c_j) − (1/d) ln|Res|; die Hebung (y², x² − y²) hat Resultante 1, beide kritischen Hebungen laufen auf
  dem Zyklus mit Norm 1, also G = 0), Dimension des Maßes maximaler Entropie = 1 wie bei Polynomen. Nachtrag k885c: bei γ ≠ 0 ist χ > ln 2
  (γ_M 0,72252, γ_T 0,70291, γ_P 0,72993). Der Treffer „1“ ist also ln d / ln d, keine Rate der Strafe.
- **b1 erfüllt nach Wortlaut** (Treffer in R2 und R3, p = 0,0155 ≤ 0,05).
- **c nicht erfüllt:** Im Bestand stehen Julia-Bilder nur als Randauslese bzw. Diagnose (k249, Julia_Frames, v470/14–15,
  `sec:closure-liquid-crystal-holographic-julia-boundary`); kein Multiplikator, keine Fluchtrate und kein Ljapunow-Exponent einer Julia-Abbildung,
  keine Verbindung zu Strafe, Kompensator, λ oder |k|. „Lyapunov“ im Bestand meint Ljapunow-Funktionale der Abschlusskette, nicht Exponenten.

## Einordnung
- Hergeleitet (exakt): lokaler Grad 4 bei γ = 0, χ = ln 2 bei γ = 0 (numerisch, Begründung nachträglich).
- Gesetzt: Wörterbuch „ein Iterationsschritt ↔ Einheit 1/|k|“, Ziele ¼, ½, 1, Wahl der Raten.
- Nachträglich: Erklärung von χ = ln 2, Nachtrag k885c, Look-elsewhere über drei γ.
- In der Sache: ¼ aus R1 ist die Vier aus H609 unter neuem Namen; der γ_T-Treffer ist nicht exakt und liegt im Rahmen des Zufalls über 3 × 4 Raten;
  der R3-Treffer ist eine allgemeine Identität (ln 2 / ln 2). Die Rate der Strafe bleibt in Einheiten von |k| gesetzt (H606–H608).
- Bemerkenswert, ohne Befund: der Treffer liegt beim T-Wert γ_T (ABCK, nur j = ½), nicht bei γ_M. Ein Folgetest wäre nur mit Vorab-Notiz und
  einer Lesart sinnvoll, warum T die Rate der Strafe trägt.

## Grenzen
Numerische Zyklen bei drei γ; Zufallskontrolle nur für R2; χ-Identität nicht formal bewiesen, nur über die Formel begründet und numerisch auf 10⁻⁶.
β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0 unverändert, OP1–OP5 offen.
