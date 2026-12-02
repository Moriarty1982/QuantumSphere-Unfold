# H372 · Sind die Wand zu M und die Tiefe des Kerns dieselbe Wand? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H372.md` (vor der Rechnung committet, a7bb477). Hauptrechnung Wolfram (`k600_wand.wl` → `k600_out.txt`),
Gegenprobe Python (`k600b_gegenprobe.py` → `k600b_out.txt`).

**Urteil: trägt teilweise.** Die Wand zu M kann die Kerntiefe τ = ln r nur sein, wenn der Kern als Feld zweiter Ordnung die Konstante c = 0
trägt. Dann ist die Grundmode k = 0 genau null (Jordan-Lösung a + bτ, Verhältnis = Tiefe, ½ ln 3 = 0,549306 im Korridor), aber der Kern
zählt k(k+2) statt (k+1)². Die Zählung (k+1)² verlangt c = 1, und dann ist die Grundmode ein Spiegel mit tanh(½ ln 3) = ½ (außerhalb).
„(k+1)²“ und „u² = 0 an der Wand zu M“ sind damit zwei Werte einer einzigen Konstanten c. Beides zugleich an derselben Wand geht nicht.

## Befunde

| Teil | Befund | Werkzeug |
|---|---|---|
| A Flach ↔ Zylinder | r³Δ₄(r⁻¹g) = (∂_τ² − 1 + Δ_{S³})g exakt (Stichproben k = 0…3). Also (∂_τ² − Δ_{S³} − c)g = 0 ⇔ (Δ₄ + (1 − c)/r²)(g/r) = 0. c = 1 ist die harmonische Gleichung (Gewicht 1, H370), c = 0 das inverse Quadratpotential 1/r² mit genau der Hardy-Konstanten (d−2)²/4 = 1 von d = 4: Die Exponenten fallen bei α = −1 zusammen, r⁻¹ ln r ist Lösung. | Wolfram exakt; Python |
| B Grundmode | Verhältnis bei τ = ½ ln 3: c = 0 → 0,549306 (im Korridor [0,549074; 0,549784]); c = 1 → 0,5; c = 9/4 (Spinor-Gewicht 3/2, H368) → 0,451479. Nur c = 0 liegt im Korridor. | Wolfram; Python |
| C Schnitt | (k+1)² für alle k nur bei c = 1; Null bei k = 0 nur bei c = 0; Null bei k ≥ 1 nur bei c = −k(k+2) < 0 (dann Verdrehung unterhalb). Die Mengen sind getrennt. | Wolfram exakt |
| D Erste Ordnung | Für den H367-Operator ist der τ-Erzeuger M = Γ₈H_⊥. Bei k = 0 ist M = 0: kein Fluss, nur eine konstante Mode, keine Jordan-Lösung. Für k ≥ 1 hat M die reellen Raten ±k und ±(k+2) (Spiegel, nicht nilpotent); die Kernkompression C M² C hat die Werte 0 und k(k+2) = k·(k+2), also gerade c = 0. Gleich für die Tripel {1,2,3}, {1,2,4} (Wolfram) und alle 35 Tripel (Python). | Wolfram; Python |

## Einordnung

1. **Die Null-Lesart ist der Hardy-Grenzfall.** u² = 0 für die Grundmode heißt im flachen Raum: Der Kern sieht das Potential 1/r² mit dem
   kritischen Gewicht, bei dem die zwei Exponenten r⁻¹ zusammenfallen. Das ist eine bekannte Grenze (Hardy-Ungleichung), hier aber die
   genaue Übersetzung von „Verhältnis = Tiefe“ aus H276 in die Kerntiefe.
2. **c = 0 steht im Bestand, aber nur als Kompression.** Die native Kompression aus H367 gibt dem Kern k(k+2), also c = 0. Das Feld erster
   Ordnung selbst hat bei k = 0 überhaupt keinen Tiefenfluss (M = 0); die Jordan-Lösung a + bτ entsteht erst, wenn man den Kern als eigenes
   Feld zweiter Ordnung liest. Für k ≥ 1 sind die echten Raten k und k+2; der Kern sieht ihr Produkt.
3. **Der Widerspruch sitzt an einer Stelle.** Die zwei offenen Wahlen des Strangs (Tiefe = ln r mit Gewicht 1 für (k+1)², H370/H371; u² = 0
   an der Wand zu M für ½ ln 3, H276/H318) sind dieselbe Konstante c mit den Werten 1 und 0. Die Wand zu M ist also entweder nicht die
   Kerntiefe, oder die Zählung des Kerns ist k(k+2) statt (k+1)². Der Bestand entscheidet das nicht.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Kern zweiter Ordnung auf dem Zylinder: Rate² = k(k+2) + c; c = 1 harmonisch, c = 0 Hardy-Grenzfall | **hergeleitet** (exakt) |
| Nur c = 0 legt die Grundmode in den Korridor; (k+1)² nur bei c = 1 | **hergeleitet** |
| Feld erster Ordnung: bei k = 0 kein Fluss, sonst Raten k, k+2; Kernkompression k(k+2) | **hergeleitet** (alle 35 Tripel) |
| Wand zu M = Kerntiefe | **nicht vereinbar mit (k+1)²**; nur mit c = 0 |
| Wert von c | **gesetzt** (eine Konstante trägt beide bisherigen Setzungen) |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg. Neu festgehalten: Die Setzung in S2 („Tiefen-Erzeuger = D, Gewicht 1 je Kernkomponente“, d. h. c = 1)
und die Null-Lesart der Wand zu M (hinter Z1/OP1) schließen sich für dieselbe Wand aus; beide hängen an derselben Konstanten c.

## Grenzen

Flacher Raum ℝ⁴ bzw. Zylinder mit Einheitsradius, ohne Wandmodell der Frames. Teil A mit Stichproben k ≤ 3 (die Identität ist allgemein),
Teil D mit k ≤ 3. Kein Parameter an β angepasst; der Korridor stammt aus H276.

## Weggabel

- (a) Strang ruhen lassen und H368–H372 als Runde v5-r07 einbauen (Empfehlung: die beiden offenen Wahlen sind jetzt eine Konstante c, ein
  weiterer Test im Bestand findet keinen Grund für einen der beiden Werte).
- (b) Die Wand zu M ausdrücklich als andere Wand als die Kerntiefe führen und prüfen, welche Wand des Bestands sie dann ist (H275, H318).
- (c) Den Kern mit c = 0 (Zählung k(k+2)) gegen die Zählregel S2 rechnen: Was ändert sich an β_sym, wenn der Kern k(k+2) statt (k+1)²
  zählt? (Prüft S2 direkt.)
