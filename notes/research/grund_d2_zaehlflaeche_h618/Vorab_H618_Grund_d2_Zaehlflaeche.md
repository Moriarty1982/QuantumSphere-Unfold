# Vorab H618 (k891): Grund für d = 2 der Zählfläche von M (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H617: „Grund für d = 2 bei M“ (Folgetest aus H615).

## Frage
In der Moran-Lesart der Zählgleichung (Σ_j g(j) r_j^D = 1, r_j = 2^{−a(j)/a(½)}, a(j) = √(j(j+1)), D = γ/γ_T) heißt „Gewicht 2 je Spin“
„zwei Kopien je Skala“, und das ist die größte ganze Kopienzahl, die auf eine Fläche d = 2 passt (D_2 = γ_L ≤ 2 < D_3 = 2,2688). Woher kommt
d = 2? Kandidat: d ist die Dimension m des Kerns, auf dem M zählt (Kern span{1, e₈}, m = 2; H474: Gewicht 2 = Zahl der harmonischen Moden je
Grad auf dem 2-dimensionalen Kern). Hypothese H618: Die zwei „2“ sind eine: die Zählfläche hat die Dimension des Zählkerns, d = m.

## Vorwissen geprüft
- `notes/research/op1_moran_geometry_2026_11_17/` (Erkundung): 2 = größte ganze Kopienzahl auf der Fläche, D = 2 genau bei w = 2,30; mit j + ½
  gibt w = 2 genau D = 2, linear w = 3; Leiter T/M/P ↔ d = 1/2/3 im Regelraum; P (D = 2,15) passt nur in den Raum.
- H474 (k704): Gewicht 2 = dim H_k(Kern) für k ≥ 1; Dimensionen auf ℝ^m: m = 1: 1, 1, 0, …; m = 2: 1, 2, 2, …; m = 3: 2k + 1; m = 4: (k + 1)²;
  konstant nur bei m = 2. C1 („M zählt nur den Kern“) bleibt gesetzt.
- H589 (k862): ½ ln 3 = artanh(1/dim V), dieselbe 2 wie das Gewicht (H474).
- H610, H615: Packregel w_max(d) = größtes w mit D_w ≤ d (heuristisch); d = 2 trägt 2, d = 3 trägt 5.
- H617: Gewichtsfamilie 2^{1−s}(2j + 1)^s, Leiter nicht geometrisch.
Neu ist allein die Frage, ob die harmonische Zählung eines m-dimensionalen Kerns allgemein in Moran-Dimension m liegt, also ob d = m eine Regel
ist und nicht nur bei m = 2 zufällig gilt.

## Frame
Zählung in Einheiten des T-Quants (Moran-Form, Casimir-Fläche wie im Register). Ablesung β² = (D − 1)/(D + 1), Fenster A (k358):
β ∈ [0,549069; 0,549779]. Keine Abbildung zwischen Frames.

## Lesarten (vorab fest)
- **Kern-Leiter:** g_m(j) = h(m, 2j) = dim der harmonischen homogenen Polynome vom Grad k = 2j auf ℝ^m, h(m, k) = C(k+m−1, m−1) − C(k+m−3, m−1),
  für m = 1, …, 6, alle j ≥ ½. D_m = D(g_m) aus Σ_j g_m(j) r_j^D = 1.
- **Bestand:** Liest eine Bestandsstelle die Dimension der Zählfläche (Moran-d bzw. Fläche des Horizonts) als Dimension des Kerns, auf dem M zählt?

## Kriterien (vorab)
- **a (nicht blind):** m = 2 gibt g = 2, D_2 = γ_L = 1,8647 ≤ 2, w_max(2) = 2: Kern-Leiter und Moran-Packung stimmen bei m = 2 überein.
- **b1 (blind):** D_m ∈ (m − 1, m] gilt genau für m = 2 unter m = 1, …, 6 (die harmonische Zählung liegt nur beim 2-dimensionalen Kern in
  ihrer eigenen Dimension; d = 2 wäre damit durch „Zählfläche = Zählkern“ ausgezeichnet). Wenn auch ein anderes m die Bedingung erfüllt
  oder m = 2 sie nicht erfüllt: nicht erfüllt.
- **b2 (blind):** Für m = 3 oder 4 liegt β(D_m) im Fenster A oder |D_m − D_P| < 10⁻³ (D_P = 2,151501, P über die Kern-Leiter).
- **c:** Fundstelle für L-Bestand.
- **Urteil:** trägt = b1 und c; trägt teilweise = b1 oder b2 oder c; nur umbenannt = nur a; widerlegt = a nicht erfüllt.

## Erwartung (vor der Rechnung)
Unklar für b1: h(m, k) wächst wie k^{m−2}, r_j fällt exponentiell; D_3 könnte zwischen 2 und 3 liegen, dann fällt b1. Erwartet: nur umbenannt
oder trägt teilweise; c wohl nicht (die Moran-Erkundung liest d als Horizontfläche).

## Seed-Liste
Könnte senken: S2 (C1 „M zählt nur den Kern“ bzw. Zählfläche). Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, scipy brentq, mpmath) `k891_test_h618.py` → `k891_out.txt`; Wolfram-Gegenprobe `k891b_gegenprobe.wl` (D_m für m = 1…6).
