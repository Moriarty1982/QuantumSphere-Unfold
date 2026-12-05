# Vorab H484 · Führt die Viertelphase das P-Paar in das Kern-Paar über, sodass C1 und Z2 eine Aussage in zwei Lesarten sind?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k715 (Python, sympy/numpy), Gegenprobe k715b (Wolfram, exakt). Ordner
`viertelphase_paare_h484/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: mögliche nächste Frage aus `fixpunkt_p_h483/Ergebnis_H483.md`; der Autor hat sie am 05.12.2026 (23:47 MEZ) auf der Karte gewählt
(„Viertelphase prüfen (H484)“).

**Blindheit: überwiegend nicht blind.** K1 ist eine 2×2-Rechnung und vor der Rechnung auf Papier klar (V = diag(1, i) macht aus t ↦ 1/t die
Abbildung t ↦ −1/t und aus (x₀ ± x_e)^k die Potenzen (x₀ ± i·x_e)^k). Blind sind K2 (ob eine Abbildung des Bestands im Turm so wirkt und
was sie mit der Leiter und mit G macht), K3(b) und K4.

## Vorwissen geprüft
- **H483** (`fixpunkt_p_h483/`): J_B = Tausch x₀ ↔ x_e auf der Leiter (t ↦ 1/t), κ = x_e ↦ −x_e; feste Frame-Zustände: J_B → t = ±1
  ((x₀ ± x_e)^k, Wellengleichung, keine feste Frequenz), κ·J_B → t = ±i (w₀^k, conj(w₀)^k, harmonisch, Kern-Moden von C1).
- **H472** (`zwei_gewichte_h472/`): Viertelphase = Weyl-Element (Verdrehungseinheit i) der Tiefen-sl(2), gibt D ↦ −D, w ↦ 2 − w; i·C ist die
  Spiegelung an der 45°-Achse; „Kern unter i fest ⇔ 45° ⇔ Z2“. **H317**: t = it.
- **H479** (`ruhender_strahl_wand_h479/`): Lesarten D1 (e₈ ↦ j, Spiegel) und DW (G-verträglich) unterscheiden sich genau um die Viertelphase am
  e₈-Anteil; unter D1 sind die Koide-Strahlen die Seiten e±, unter DW ruht kein reeller Strahl.
- **H471**: K = ⅔ − N/(3·Spur²), N = Minkowski-Norm der Ebene (1, J) von S2; K = ⅔ ⇔ lichtartig. **H360**: Casimir = Betrag von ½ + (j + ½)J.
- **H386, H380**: J_B auf dem Kern 1 : 1 ⇒ K = ⅔ aus S1 und einem Vorzeichen; Z2 ⇔ „Kern fair unter der Zeitumkehr“.
- **H392**: Kern-Gruppe D4 (Kernblock allein), nur 0° und 45° stationär. **H297**: D (z ↦ iz) tauscht M und T.
- **H474, H362, H364**: Gewicht 2 = harmonische Moden des Kerns; Laplace-Moden der Hopf-Sphäre; Kern-Moden tragen Spin k/2 unter L(e).
- Nicht gefunden: eine Prüfung, ob die Viertelphase die zwei Paare aus H483 ineinander überführt und ob sie eine Symmetrie der Strukturen
  ist, die C1 und Z2 festlegen.

## Hypothese
Auf der Kern-Ebene gibt es zwei quadratische Formen: Q_M = x₀² − x_e² (Einheit mit Quadrat +1, Ebene (1, J) von Koide, Nullrichtungen
t = ±1) und Q_E = x₀² + x_e² (Einheit e mit Quadrat −1, Uhr G, Nullrichtungen t = ±i). Die Viertelphase V = diag(1, i) am e-Anteil führt
die eine in die andere über. Behauptung: (1) V führt J_B in κ·J_B und das P-Paar in das Kern-Paar über. (2) Z2 („der Kern-Zustand ist
lichtartig für Q_M“, Grad 1) und C1 („gezählt werden die Potenzen der Nullrichtungen von Q_E“, alle Grade) sind dieselbe Bedingung „fester
Frame-Zustand des Frame-Tauschs“, gelesen mit den zwei Einheiten. (3) Eine einzige Aussage wären sie nur, wenn V eine Symmetrie des Bestands
ist oder der Bestand eine der zwei Lesarten für beide Größen benutzt.

## Aufbau und Kriterien
Kern-Ebene, Sym^k (k = 1 … 8) und Turm (n = 4, k ≤ 5; n = 8, k ≤ 3) wie in k713/k714. V = diag(1, i) auf (x₀, x_e); im Turm
V_C = ½(1 + C) + i·½(1 − C) mit C = diag(1, −1) auf den Hälften (wirkt auf dem Kern wie V).
- **K1 (Algebra, nicht blind):** V·J_B·V⁻¹ = Phase × κ·J_B; V·κ·V⁻¹ = κ; V² = κ; Ordnung der von V und J_B auf t erzeugten Gruppe (erwartet
  8, Diedergruppe); V bildet {(x₀ ± x_e)^k} auf {(x₀ ± i·x_e)^k} ab; V tauscht Wellengleichung und Laplace-Gleichung; Wirkung auf die
  Wand-Algebra (i, j, k) und auf u². **Erfüllt**, wenn alles exakt gilt (k = 1 … 8).
- **K2 (ist V eine Symmetrie? blind):** (a) Bildet V_C die Leiter S_k auf sich ab (Reste)? (b) V_C·G·V_C⁻¹ auf dem Kern und auf den
  Richtungen: gleich ±G, oder was sonst (Eigenwerte)? (c) Ist V_C ein Automorphismus oder Antiautomorphismus des Produkts (Rest über
  Basispaare)? (d) Vertauscht V_C mit J_B, κ, L(e), R(e)? **Erfüllt**, wenn V_C die Leiter erhält und G bis aufs Vorzeichen erhält.
- **K3 (zwei Größen, zwei Formen):** (a) Koide als Funktion des Kern-Winkels: K = ⅔ genau bei t = ±1 (Nullrichtungen von Q_M), mit der
  Formel aus H471; Wert von K an den Bildern t = ±i unter V. (b) Zählung in der Spiegel-Lesart: Sind (x₀ ± x_e)^k die Zustände größten
  Gewichts des Schubs (Eigenwert ±k von ρ_k(k)), und ändern Fläche (Casimir der sl(2)) und Zählsumme sich, wenn man das P-Paar statt des
  Kern-Paares zählt? **Erfüllt**, wenn (a) gilt und (b) dieselbe Zahl β = 0,5494056 gibt.
- **K4 (benutzt der Bestand eine Lesart für beide? blind, Textprüfung mit Fundstellen):** Liste der Ergebnisse, die die Kern-Moden als
  w₀^k brauchen (Uhr G, S6, harmonisch) und derer, die Z2 als 45°-Strahl brauchen (J_B, Koide), jeweils mit Fundstelle; Prüfung, ob eine
  Größe des Registers sich ändert, wenn C1 in der Spiegel-Lesart oder Z2 in der Lesart mit der Uhr geführt wird. **Erfüllt**, wenn alle
  Registergrößen, die an C1 und Z2 hängen, in einer der zwei Lesarten allein folgen.
- **K5 (Kontrolle):** N = 2: β = 0,5494056; K(45°) = ⅔ exakt.

## Urteil, vorab festgelegt
- **trägt:** K1 bis K4 erfüllt. Dann sind C1 und Z2 eine Aussage, und der Autor kann entscheiden, ob ein Eintrag der Seed-Liste entfällt.
- **trägt teilweise:** K1 und K3 erfüllt, K2 oder K4 nicht. Dann ist die Darstellung „beide sind lichtartig für die Form ihrer Lesart, V führt
  sie ineinander über“ exakt, aber V ist keine Symmetrie, und der Bestand braucht beide Lesarten nebeneinander.
- **widerlegt:** K1 oder K3 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test Z2 oder den Teil C1 von S2 nur bei „trägt“ (einer aus dem anderen). Bei „trägt
teilweise“ bleibt die Zahl gleich.

## Grenzen, vorab
Kern-Ebene und Leiter wie in H482/H483; „Frame-Zustand“ ist eine Fassung, keine Regel des Bestands. V_C ist die naheliegende Fortsetzung von
V auf den Turm (Funktion von C); andere Fortsetzungen (Funktion von κ) werden in K2 mitgeprüft, wenn sie sich auf den Richtungen unterscheiden.
