# Ergebnis H618 (k891): Grund für d = 2 der Zählfläche von M (OP1)

15.12.2026. Vorab-Notiz `Vorab_H618_Grund_d2_Zaehlflaeche.md` (Commit 742a8bc2, vor der Rechnung). Rechnung `k891_test_h618.py` →
`k891_out.txt` (1 PASS, 2 FAIL), Wolfram-Gegenprobe `k891b_gegenprobe.wl` → `k891b_out.txt` (gleich auf 15 Stellen). Modell: Claude Opus 5.5
(Cloud-Thread).

**Urteil: Nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2 und c nicht erfüllt).**

## Befunde
- **Kern-Leiter** g_m(j) = h(m, 2j) (harmonische Moden vom Grad 2j auf ℝ^m), Casimir-Fläche, Moran-Dimension D_m:

  | m | Gewichte j = ½, 1, 3/2, 2 | D_m | in (m − 1, m] | β(D_m) |
  |---|---|---|---|---|
  | 1 | 1, 0, 0, 0 | 0 | nein | – |
  | 2 | 2, 2, 2, 2 | 1,864699764609 (= γ_L) | ja | 0,5494056410 (= β_sym) |
  | 3 | 3, 5, 7, 9 | 2,578510636112 | ja | 0,6641598227 |
  | 4 | 4, 9, 16, 25 | 3,064389925270 | ja | 0,7126859258 |
  | 5 | 5, 14, 30, 55 | 3,438027321510 | nein | 0,7411810351 |
  | 6 | 6, 20, 50, 105 | 3,743397358070 | nein | 0,7605006759 |

- **a erfüllt (nicht blind):** m = 2 gibt Gewicht 2, D_2 = γ_L ≤ 2 < D_3(Moran, w = 3) = 2,268794; Kern-Leiter und Moran-Packung stimmen bei m = 2
  überein.
- **b1 nicht erfüllt:** Die harmonische Zählung liegt für m = 2, 3, 4 in ihrer eigenen Dimension (m − 1, m], für m = 5, 6 darunter. „Zählfläche =
  Zählkern“ zeichnet d = 2 also nicht aus. Jede Kern-Leiter passt in ihre Dimension (D_m ≤ m für alle m), sie füllt sie aber nie.
- **b2 nicht erfüllt:** m = 3: β = 0,664, |D_3 − D_P| = 0,427; m = 4: β = 0,713, Abstand 0,913. P (Gewicht 2j + 1) ist nicht die Kern-Leiter bei
  m = 3 (dort 4j + 1 mit k = 2j).
- **c nicht erfüllt:** Keine Bestandsstelle liest die Dimension der Zählfläche als Dimension des Kerns. Runde r29.3 führt die Dimensionsleiter
  T/M/P = ℝ¹/ℝ²/ℝ³ als Raum, in dem die Zählung als Fraktal Platz hat; H474 führt die 2 als Zahl der Kern-Moden. Beide Lesarten stehen getrennt.

## Einordnung
Die 2 in „zwei Kopien je Skala auf einer Fläche“ und die 2 in „zwei harmonische Moden je Grad auf dem Kern“ (H474) sind bei m = 2 dieselbe
Zahl, aber die Zuordnung d = m ist keine Regel, die d = 2 auswählt: auch die 3- und 4-dimensionalen Kerne lägen in ihrer eigenen Dimension. Die
Auswahl d = 2 steckt weiter in C1 („M zählt nur den Kern“, Kern span{1, e₈} ist 2-dimensional). Neu und blind: die Kern-Leiter mit ihren Werten
D_3 = 2,5785, D_4 = 3,0644 (Sättigungsband m = 2…4).

## Hergeleitet / gesetzt
Hergeleitet: D_m, Tabelle, Identität D_2 = γ_L. Gesetzt: Abbildung Grad k = 2j, Casimir-Fläche, Packregel, C1. Nichts rückwärts bestimmt.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). S2 (Zählregel, C1) bleibt gesetzt; β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0
unverändert, OP1–OP5 offen.

## Grenzen
Abbruch der Summe bei j = 2000 (Python) bzw. 300 (Wolfram), Restterme unter 10⁻¹⁰⁰. Nur die Abbildung k = 2j geprüft.

## Möglicher Folgetest
Warum zählt M nur den Kern (C1) und nicht einen 3- oder 4-dimensionalen Teilraum (z. B. Quaternion-Unteralgebra), obwohl deren harmonische
Zählung ebenfalls in die eigene Dimension passt?
