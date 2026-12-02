# Ergebnis H362 (k590): Trägt die Sphäre des Modells die Spin-Leiter der Zählregel?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H362_Sphaere_Spinleiter.md` (Commit 237d8813, vor der Rechnung).
Auftrag des Autors nach H361: „was müsste das modell denn haben um höhere spinstufen zu ermöglichen und brauchen wir die
überhaupt?“, dann „dann mach das“.

## Urteil: trägt teilweise

Die Sphäre des Modells liefert die Leiter aller Spins und die Casimir-Fläche, sobald man die Zählregel als Zählung von
Feldmoden auf der Hopf-Sphäre S³ liest. Das Gewicht 2 und die Wahl des Operators (ohne Krümmungsterm) bleiben gesetzt.
**Seed-Liste: Zahl der Einträge gleich** (S2 bleibt, enger gefasst).

## Antwort auf die zwei Fragen des Autors

- **Was müsste das Modell haben?** Einen Raum, auf dem die Drehgruppe wirkt und auf dem Felder leben, nicht nur die Algebra
  des Turms. Den hat es: die Hopf-Sphäre S³ = SU(2) der Stufe HS(2). Funktionen auf ihr zerfallen in Stufen k = 2j = 1, 2,
  3, … ohne Ende. Der Turm selbst (H361) trägt nur Spins bis 3.
- **Brauchen wir die höheren Spins?** Für den Wert des Registers ja. Ohne sie gibt die Zählregel kein β (nur j = ½: γ = 1),
  mit Spins bis 3 liegt sie außerhalb des Fensters (H361), erst ab Spin 5 innen. Wer die höheren Spins streicht, braucht
  eine andere Herkunft für β_sym; im Bestand gibt es keine.

## Ergebnis nach Teilen

**A (nicht blind, exakt): Leiter und Fläche.** Auf S³ hat der Laplace-Operator auf Stufe k den Eigenwert k(k+2) = 4j(j+1)
mit (k+1)² Moden (k = 1 … 6 ausgezählt; neun Moden direkt mit dem Laplace-Beltrami-Operator in Hopf-Koordinaten geprüft,
Reste 0). Also √(λ_k/λ_1) = √(k(k+2)/3) = c_k: genau die Casimir-Fläche des Registers, auf die tiefste Mode normiert.
Derselbe Operator mit Krümmungsterm, −Δ + 1, hat (k+1)² = 4(j+½)²: die glatte Fläche. Auf S²: l(l+1) mit 2l+1 Moden,
−Δ + ¼ = (l+½)². „Casimir oder glatt“ ist auf der Sphäre die Wahl „Laplace-Operator ohne oder mit Krümmungsterm“.

**B (blind außer B1, B6): 14 Modenzählungen gegen das Fenster [0,549074; 0,549784].**

| Nr. | Raum, Operator | Gewicht | γ | β | Fenster |
|---|---|---|---|---|---|
| B1 | S³, Laplace | 2 | 1,864700 | 0,549406 | innen (Register) |
| B2 | S³, Laplace | (k+1)² | 1,532195 | 0,458445 | außerhalb |
| B3 | S³, Laplace | k+1 | 2,151501 | 0,604468 | außerhalb |
| B4 | S³, Laplace | 2(k+1) | 1,398693 | 0,407692 | außerhalb |
| B5 | S³, Laplace | 4 | 1,288429 | 0,355018 | außerhalb |
| B6 | S³, −Δ + 1 | 2 | 2 | 0,577350 | außerhalb (Hopf-Wert) |
| B7 | S³, −Δ + 1 | (k+1)² | 1,654389 | 0,496519 | außerhalb |
| B8 | S³, −Δ + 1 | k+1 | 2,335974 | 0,632831 | außerhalb |
| B9 | S², Laplace, l ≥ 1 | 2 | 1,765583 | 0,526142 | außerhalb |
| B10 | S², Laplace, l ≥ 1 | 2l+1 | 1,538416 | 0,460551 | außerhalb |
| B11 | S² mit Monopol q = ½ | 2 | 1,689206 | 0,506247 | außerhalb |
| B12 | S² mit Monopol q = ½ | 2j+1 | 1,915579 | 0,560384 | außerhalb |
| B13 | „viele Quanten“, c_k = k | 2 | 1,584963 | 0,475704 | außerhalb |
| B14 | „viele Quanten“, c_k = k | k+1 | 1,771553 | 0,527620 | außerhalb |

Nur B1 liegt im Fenster. Keine andere natürliche Zählung trifft; das Fenster wählt also. Kontrolle der Rechnung: B3 ist
die Zählung mit Gewicht 2j+1 und gibt den Wert von Ghosh und Mitra aus H47 (0,604468) wieder.

**C (Kontrolle, blind): das Gewicht 2.** Stufe k zerfällt nach der Ladung p − q der Faser-U(1) in k+1 Räume mit je k+1
Moden (Bigrad (p, q), p + q = k; k = 1 … 7 ausgezählt).

- Auswahl „Faser-extremal“ (Ladung ±k): 2(k+1) Moden, nicht 2. Kriterium nicht erfüllt.
- Auswahl „Faser- und Lage-extremal“: vier Moden z₁^k, z₂^k, z̄₁^k, z̄₂^k. Als komplex konjugierte Paare gezählt sind das
  für jedes k genau 2. Nach dem Wortlaut der Vorab-Notiz ist das Kriterium damit erfüllt, aber nur mit einer Zählweise:
  Einzeln gezählt sind es 4 (B5, außerhalb). In einem Faser-Sektor allein (holomorph) sind es die zwei Moden m = ±j.
- Ohne Wahl gibt die Sphäre also nicht 2, sondern (k+1)² (B2, außerhalb). Das Gewicht 2 hat einen Träger (die zwei
  Pol-Moden eines Faser-Sektors), aber die Auswahl „ein Faser-Sektor, dort nur m = ±j“ ist dieselbe Setzung C1 wie bisher.
- Überlapp: Die Mode z₁^k hat mit der um θ gedrehten Mode den Überlapp cos^k(θ/2) (Spin-k/2-kohärent). Der Schluss aus
  r67.3, Σ 2X^k = 1 mit X = cos²(θ/2), gibt X = ⅓, cos(θ/2) = 1/√3: den Hopf-Wert, wie erwartet, nicht das Register.

**D (Einordnung): Sphäre gegen „viele Quanten“.** Die symmetrischen Produkte von k Spin ½ sind die holomorphen Polynome
vom Grad k in (z₁, z₂), also genau ein Faser-Sektor der Stufe k auf S³ (k+1 von (k+1)² Moden). Stufe k auf S³ trägt
Spin (k/2, k/2) unter den zwei SU(2), die Faser-U(1) liegt in der zweiten. Beide Wege haben dieselbe Darstellung und
dieselbe Casimir-Fläche; sie unterscheiden sich nur in der Vielfachheit. Die Summe der Einzelflächen (c_k = k, B13, B14)
trifft nicht: „Viele Quanten“ trägt die Regel nur, wenn die Fläche am gemeinsamen Spin gemessen wird, nicht je Quant.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (A exakt, nicht blind; B, C, D blind gerechnet): Liest man M als Zähler von Laplace-Moden auf der Hopf-Sphäre,
  folgen die Leiter aller Spins und die Casimir-Fläche. Die glatte Fläche ist derselbe Operator mit Krümmungsterm +1.
  Unter 14 Zählungen liegt nur die des Registers im Fenster.
- Gesetzt bleibt (S2, enger gefasst): (i) dass M Moden der Hopf-Sphäre zählt (neue Lesart, im Bestand steht dafür keine
  Feldgleichung auf S³); (ii) das Gewicht 2 (ein Faser-Sektor, m = ±j) gegen (k+1)², k+1 oder 4; (iii) der Operator ohne
  Krümmungsterm.
- Nachträglich: Der Term +1 ist auf der Einheits-S³ der Krümmungsterm R/6 mit R = 6, also die konforme Kopplung in vier
  Dimensionen; die glatte Fläche k+1 ist dann die Frequenz eines konform gekoppelten Feldes auf ℝ × S³ (Lehrbuchwissen,
  hier nicht nachgerechnet). In dieser Lesart heißt „Casimir oder glatt“: minimal oder konform gekoppelt. Der
  Überlapp-Winkel cos θ = −⅓ ist der Tetraederwinkel. Keine neue Zahl, kein Vergleich mit Messwerten.

## Grenzen

Die Lesart „M zählt Laplace-Moden auf S³“ ist eine Einordnung, keine Herleitung aus der Feldgleichung. Teil A prüft
Dimensionen bis k = 6 und neun Moden direkt; der allgemeine Satz ist Lehrbuchwissen. In Teil C sind die Zahlen der
Lage-extremalen Moden (4, 2 Paare, 2 im holomorphen Sektor) aus der Darstellungstheorie eingesetzt, ausgezählt sind die
Dimensionen der Bigrad-Räume. Die Lesart der Regel für Gewichte mit w₁ ≠ 2 (Basis w₁) ist die Verallgemeinerung aus H355.
Wolfram bestätigt Dimensionen, Eigenwerte (zonale Moden) und alle 14 Zählungen; zwei Warnungen `MatrixRank::matrix` bei
Grad 1 (leere Matrix) sind in `k590b_out.txt` erklärt. Qiskit nicht einschlägig.

## Bilanz der Setzungen (H360, H361, H362, alle „trägt teilweise“)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H360 | Casimir = Betrag, glatt = Komponente von g | g_j für j > ½; M zählt den Betrag | „woher die höheren Spins“ |
| H361 | Turm trägt Spins nur bis 3, G keinen | Spin-Leiter der Zählregel | zurück zu S2 |
| H362 | Leiter und Casimir-Fläche = Laplace-Moden auf S³ | M zählt Moden auf S³; Gewicht 2; kein Krümmungsterm | Gewicht 2 (C1) und Kopplung an die Krümmung |

Ist das Ziel selbst gesetzt? Ja (S2, Z1). Entsteht die Frage nur in einer gewählten Zerlegung? Teilweise: „Casimir oder
glatt“ ist jetzt keine Frage an die Algebra mehr, sondern die Frage, ob das gezählte Feld an die Krümmung der Sphäre
koppelt. Die offene Wahl ist dreimal gewandert und nicht kleiner geworden: S2 hatte drei Teile (Gewicht, Fläche, Leiter)
und hat wieder drei (Modenbild, Gewicht, Krümmungsterm). Eine stillschweigend gewählte Weggabelung: Die Rechnung nimmt die
runde Einheits-S³; eine Faser anderer Länge (gequetschte Hopf-Sphäre) würde die Eigenwerte um einen Term in der
Faser-Ladung verschieben und ist nicht geprüft.

## Weggabel für den Autor

1. Die Frage ruhen lassen (Empfehlung): S2 bleibt Postulat; festgehalten ist die Lesart „Laplace-Moden der Hopf-Sphäre,
   ein Faser-Sektor, Pol-Moden m = ±j, ohne Krümmungsterm“.
2. Das Gewicht 2 angehen: Wählt die Linkshändigkeit von G (H267) einen Faser-Sektor aus, und warum zählen dort nur die
   Pol-Moden? Ein klar umrissener Test mit Kontrolle (die anderen Sektoren und Gewichte liegen als B2 bis B5 fest).
3. Den Krümmungsterm angehen: Folgt aus der Feldgleichung, ob das gezählte Feld minimal oder konform koppelt? Dafür fehlt
   im Bestand eine Feldgleichung auf S³; das wäre zuerst eine Erkundung.

Register unverändert (Zählpostulat, β_sym), OP1 offen. H362, k590, k590b.
