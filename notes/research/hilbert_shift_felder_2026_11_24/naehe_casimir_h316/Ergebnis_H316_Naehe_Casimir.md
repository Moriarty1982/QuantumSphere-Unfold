# Ergebnis H316 (k540): Die Nähe von Zählpostulat und ½ ln 3 folgt nicht aus der Form der Zählregel

**Datum:** 2026-11-30. **Vorab:** `Vorab_H316_Naehe_Casimir.md` (Commit e93d2c3, vor der Rechnung).
**Urteil: widerlegt** (K1 und K2 nicht erfüllt, wie erwartet; die Zahlen an den sechs Punkten, g₀ und die Quote waren blind).
Die Nähe besteht nur bei den gesetzten Eingaben „Gewicht 2 je Spin“ und „alle Spins“. OP1 bleibt offen, das Register bleibt beim
Zählpostulat.

## Werkzeuge und Prüfungen
- `k540_test_h316.py` → `k540_out.txt` (Python, mpmath mit 35 Stellen, Summen bis k = 400). Keine Warnungen.
- `k540b_gegenprobe.wl` → `k540b_out.txt` (Wolfram Language, 30 Stellen, Summen bis k = 300). Alle Zahlen stimmen auf die gezeigten
  Stellen. Eine Warnung `Symbol::undefined2` des Dienstes, ohne Einfluss.
- Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen (wie vorab genannt): Die Verallgemeinerung auf g ≠ 2 und andere Spin-Mengen ist eine Wahl. Der Befund sagt, dass die Nähe
  nicht aus der Form der Regel folgt. Er schließt keinen Grund aus, der gerade g = 2 und alle Spins auszeichnet.

## Befund

**A und B Bleibt die Nähe bestehen? (K1 nicht erfüllt, 0 von 6 Punkten.)** D = β nach der Regel des Bestands (Casimir) minus Tiefe
der Wand-Lesart (glatt), beide mit derselben veränderten Zählregel gerechnet.

| Veränderung | β (Casimir, Regel des Bestands) | Tiefe artanh(1/γ_s) | D |
|---|---|---|---|
| Bestand: g = 2, alle Spins | 0,549406 | 0,549306 | +0,0000995 |
| g = 3/2 | 0,681918 | 0,351442 | +0,330 |
| g = 3 | 0,421243 | 0,790248 | −0,369 |
| g = 4 | 0,355018 | 0,943682 | −0,589 |
| nur halbzahlige Spins (k ungerade) | 0,441704 | 0,742959 | −0,301 |
| nur ganzzahlige Spins (k gerade) | 0,197518 | 1,175185 | −0,978 |
| ohne Spin ½ (k ≥ 2) | 0,390603 | 0,786336 | −0,396 |

Die beiden Seiten laufen gegenläufig: Mit wachsendem g fällt β nach der Regel des Bestands, und die Tiefe der Wand-Lesart steigt. D
geht deshalb quer durch null, mit der Steigung −0,514 bei g = 2. Die Nullstelle liegt bei g₀ = 2,000194. Innerhalb der halben
Fensterbreite liegt D nur für g zwischen 1,99951 und 2,00088. Bei jedem anderen Spin-Inhalt sind die Seiten um 0,3 bis 1,0 auseinander.

**C Zufallsquote (K2 nicht erfüllt).** Der Katalog einfacher geschlossener Zahlen (acht Formen, Brüche bis Nenner 12) hat 35 verschiedene
Werte zwischen 0,5 und 0,6. Von 2000 Zielen in diesem Bereich haben 136 einen Katalogwert im Abstand 10⁻⁴: p = 0,068. Bei β_sym ist
der einzige solche Wert artanh ½ = ½ ln 3 (Abstand 0,0000995); der zweitnächste, √(3/10), liegt 0,0017 entfernt.

**D Genauigkeit (nur Bericht).** D = 0,0000994966. Exakt ½ ln 3 gäbe γ* = 1,864251 statt γ_L = 1,864700; die Summe der Zählregel wäre
dort 1,000472 statt 1.

## Urteil nach den festen Kriterien
- K1 (Nähe bleibt an allen sechs Punkten): nicht erfüllt (an keinem).
- K2 (p ≤ 0,01): nicht erfüllt (p = 0,068).
- **Widerlegt.** Die Nähe ist kein Zug der Zählregel. Sie ist das Zusammentreffen zweier gegenläufiger Kurven genau beim gesetzten
  Gewicht 2 und beim vollen Spin-Inhalt, und eine einfache geschlossene Zahl in diesem Abstand ist bei etwa jedem fünfzehnten Ziel zu
  erwarten.

## Was das heißt
- H271 bleibt, was es war: eine nachträglich gefundene Nähe ohne Grund im Bestand. H314 bis H316 haben sie von drei Seiten geprüft
  (Gegenwelle, Zahlentreffer, Variation der Regel) und nichts gefunden.
- Auffällig bleibt, wie genau der Schnittpunkt bei 2 liegt (2,000194). Das ist dieselbe Nähe in anderer Schreibweise
  (D geteilt durch die Steigung) und kein zweiter Befund.
- Die beiden Lesarten bleiben zwei verschiedene Vorhersagen für m_W (80,3615 und 80,3572 GeV). Entscheiden kann sie nur eine genauere
  Messung oder ein Grund für eine der beiden Setzungen (Casimir-Fläche bzw. s = 0 an der Wand zu M).

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| D an den sechs Punkten, Gitter D(g), g₀ = 2,000194, Steigung −0,514, Band 1,99951 bis 2,00088; p = 0,068 | **hergeleitet** (zwei Werkzeuge) |
| Verallgemeinerung der Zählregel (g, Spin-Menge), Katalog geschlossener Zahlen, Schwellen | **gesetzt** (Vorab) |
| Zählregel mit Casimir-Fläche; Wand-Lesart mit s = 0 | Postulat bzw. Setzung, unverändert |
| Nähe von ½ ln 3 und β_sym | **nachträglich** (H271), unverändert |

## Bilanz H311 bis H316 (Fortschreibung der Bilanz aus H314)
- H311: Zwei in K = 2 hergeleitet; H312: HC läuft in beide Richtungen, gesetzt bleibt s = 0; H313: Rückweg gibt keine Zahl;
  H314: Gegenwelle des Zählpostulats ist Umrechnung; H315: Zahlentreffer ist Zufall; H316: Nähe folgt nicht aus der Zählregel.
- Gesetzt und unbegründet bleiben genau zwei Dinge: die Casimir-Fläche im Zählpostulat (Register) und s = 0 an der Wand zu M
  (Alternativlesart). Seit H312 ist keine der beiden Setzungen kleiner geworden.
- Das Ziel ½ ln 3 ist selbst nachträglich gefunden; die Weggabel aus H314 ist mit H315 und H316 abgearbeitet.

## Empfehlung
Strang anhalten. Wieder aufnehmen, wenn der Bestand einen Grund für die Casimir-Fläche oder für s = 0 hergibt oder eine genauere
W-Masse die beiden Zahlen trennt (Abstand 4,3 MeV).

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Vergeben
H316, k540, k540b. Nächste freie Nummern: H317, k541 (vor Vergabe gegen `main` und offene Zweige prüfen).
