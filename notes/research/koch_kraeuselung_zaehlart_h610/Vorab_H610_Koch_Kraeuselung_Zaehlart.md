# Vorab H610 (k883): Die Koch-Kräuselung als Zählart (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Idee des Autors: „jetzt schau mal ob du die oberflächenkräuselung die da entsteht als
zählart benutzen kannst. die dimension der kurve ist ja nicht ganzzahlig“. Anschluss an H609 (Koch-Lesart der Strafe, nur umbenannt).

## Vorwissen geprüft
- `notes/research/op1_moran_geometry_2026_11_17/` (Erkundung, nicht blind): Die Zählgleichung Σ_j g(j) e^{−2πγ a(j)} = 1 ist in Einheiten des
  T-Quants exakt die Moran-Gleichung Σ_j g(j) r_j^D = 1, r_j = 2^{−a(j)/a(½)}, a(j) = √(j(j+1)); γ_L = D_M = 1,8647 (Gewicht 2), T: D = 1,
  P: 2,1515. „Zwei Kopien je Skala“ ist die größte ganze Kopienzahl, deren Fraktal auf eine Fläche passt (Σ w r² ≤ 1; w = 3 gibt D = 2,2688,
  Σ 3r² = 1,304). Dimensionsleiter T/M/P ↔ d = 1/2/3. β² = (D − 1)/(D + 1).
- Lineares Spektrum a(j) = j gibt D_M = log₂ 3 (Sierpinski-Dreieck); H493 (lineare Fläche = halbe einseitige Rate).
- H609: ½ ln 3 = ln 2/D_Koch (Identität), D_Koch = log 4/log 3 = 2/log₂ 3; λ = ¼ ↔ 4 Kopien, Verhältnis 3.
- H271, H316 (½ ln 3 als Alternativlesart, nicht blind), H280/H283 (Kräuselung der Wand = Schraube mit Ganghöhe π, keine fraktale Kräuselung).
- Im Bestand keine Fundstelle, die den Horizont oder den Rand einer Punktierung als Koch-Fläche/-Kurve liest (zu prüfen in Teil c).

## Frame
Zählung im Frame M (Konvention F), in Einheiten des T-Quants; der Vergleich mit dem m_W-Fenster geht über β² = (D − 1)/(D + 1) wie in der
Moran-Erkundung (β_sym ↔ D = γ_L). Fenster A (k358, 2σ von m_W) in β: [0,549069; 0,549779], in D: [1,86318; 1,86636].

## Drei Lesarten (vorab fest)
- **K1 Einbettung:** Die gekräuselte Fläche ist eine Koch-Fläche (Koch-Kurve × Strecke) der Dimension d_K = 1 + D_Koch = 2,261860.
  Packbedingung Σ_j w r_j^{d_K} ≤ 1 (Volumenargument in d_K, heuristisch für nicht ganzes d). Größte ganze Kopienzahl w je Skala?
- **K2 gekräuseltes Spektrum:** Der Rand jeder Punktierung ist gekräuselt; ihr Maß wird a(j)^e mit e ∈ {D_Koch/2, D_Koch, 1/D_Koch, 2/D_Koch}
  (Linie im Flächen-Maß, Linie im Längen-Maß, Umkehrungen), Gewichte g ∈ {2, 2j + 1}: 8 Varianten, je D aus der Moran-Gleichung, dann β.
- **K3 Koch als Regel:** Die Koch-Regel „4 Kopien auf Skala 1/3“ selbst als Zählgleichung in T-Einheiten: 4·r^D = 1 mit r = Skala eines
  Koch-Schritts in T-Einheiten; zwei Lesarten der Skala: r = 1/3 (D = D_Koch) und r = 2^{−log₂3} = 1/3 (gleich), also nur D_Koch selbst und
  1 + D_Koch; dazu β aus D.

## Kriterien (vorab)
- **a (nicht blind):** K1 gibt w = 2 als größte ganze Kopienzahl (Handwert: D(w = 3) = 2,2688 > d_K um 0,007); K3 gibt nur D_Koch bzw. 1 + D_Koch.
- **b1:** Mindestens eine der 8 K2-Varianten bzw. der K3-Werte legt β ins Fenster A, und unter 2000 zufälligen Dimensionen δ ∈ [1, 2] statt
  D_Koch (dieselben 8 Formeln, Saat 610) trifft höchstens ein Anteil p ≤ 0,05 das Fenster mindestens so oft (Toleranz 0).
- **b2:** Eine Variante gibt β = ½ ln 3 oder D = γ_L exakt (Abstand < 10⁻⁹), also eine Identität statt eines Treffers.
- **c:** Eine Bestandsstelle liest den Horizont, den Rand einer Punktierung oder die Wand als fraktal gekräuselt (Koch/Moran mit nicht ganzer
  Dimension), nicht nur als Schraube (H280).
- **Urteil:** trägt = b2 und c; trägt teilweise = b1 oder b2; nur umbenannt = nur a; widerlegt = a nicht erfüllt (K1 lässt w ≠ 2 zu).

## Erwartung (vor der Rechnung)
Nur umbenannt: K1 bestätigt w = 2 knapp, K2 trifft das schmale Fenster (Breite in D 0,0032) wahrscheinlich nicht, c nicht erfüllt.

## Seed-Liste
Könnte senken: die Zählregel (Postulat „Gewicht 2 je Spin, Casimir-Fläche“, hinter β_sym/Z1). Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, scipy brentq, mpmath) Hauptrechnung `k883_test_h610.py` → `k883_out.txt`; Wolfram-Gegenprobe `k883b_gegenprobe.wl` (D_Koch-Identitäten
exakt, K1-Packsummen, zwei K2-Varianten numerisch).
