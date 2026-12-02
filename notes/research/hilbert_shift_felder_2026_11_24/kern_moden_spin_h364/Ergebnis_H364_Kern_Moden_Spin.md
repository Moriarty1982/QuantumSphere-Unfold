# Ergebnis H364 (k592): Tragen die Kern-Moden den Spin k/2 unter einer SU(2) des Bestands, unabhängig von der Dimension?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H364_Kern_Moden_Spin.md` (Commit 98afbf7e, vor der Rechnung).
Auftrag des Autors nach dem Zwischenstand zu H363: „weiter“ (Frage nach der Stufe: warum S³ und nicht S⁷, S¹⁵).

## Urteil: trägt teilweise (im Standardmuster vollständig; in gemischten Mustern nur für einen Teil der u)

Im Standardmuster tragen die Kern-Moden w₀^k in Dimension 4, 8 und 16 unter jeder geprüften su(2) durch L(e) oder R(e)
exakt den Spin k/2, also die Casimir-Fläche des Registers. Die Setzung „M zählt auf der Stufe HS(2)“ aus H363 ist damit
nicht nötig: Die Fläche der gezählten Moden hängt nicht an der Sphäre, sondern am Spin. Nach der Regel der Vorab-Notiz ist
das kein volles „trägt“, weil in Mustern mit Spiegel-Stufen nur die u mit u² = −1 eine su(2) geben.
**Seed-Liste: Zahl der Einträge gleich** (S2 bleibt; eine Notiz aus H363 entfällt, eine kommt dazu).

## Ergebnis nach Teilen

**A (nicht blind): Dimension 4.** Die Casimir-Operatoren der Links- und der Rechts-SU(2) sind auf allen geprüften Moden
(k ≤ 4) gleich k(k+2)/4, also −Δ/4 der S³. Auf der S³ fallen Laplace-Operator und Spin zusammen.

**B (blind): Dimension 8 und 16, Standardmuster.** Für jede Basis-Einheit u (6 bzw. 14) schließen ½L(e), ½L(u) und ihr
Kommutator exakt zu einer su(2), ebenso mit R. Der dritte Erzeuger ist ½L(e)L(u), nicht ½L(eu): Es ist die su(2) zweier
antikommutierender Einheiten (die Clifford-Struktur aus H361), deshalb schließt sie auch bei den Sedenionen. Unter jeder
dieser su(2) ist w₀^k Eigenfunktion des Casimir-Operators mit k(k+2)/4 (k ≤ 4 in Dimension 8, k ≤ 3 in Dimension 16;
Wolfram exakt bis k = 3). Die Vermutung für Dimension 8 trifft zu; für Dimension 16 gab es keine.

**Kontrolle K (blind).**
- (a) Muster: In den Mustern mit Verdrehung außen und Spiegel-Stufen innen geben nur die u mit u² = −1 eine su(2)
  (2 von 6 in Dimension 8, 6 von 14 in Dimension 16; Nachtrag k592c). Für diese ist w₀^k wieder rein. Für u² = +1 gibt es
  keine su(2) (vermutlich eine so(2,1); nicht geprüft). In jedem Muster gibt es also mindestens zwei solche su(2).
- (b) Gegenprobe: Die k-te Potenz einer Richtungs-Koordinate (G-Ladung ½) trägt unter denselben su(2) ebenfalls reinen
  Spin k/2. Die su(2) unterscheidet die Kern-Moden nicht von anderen; die Auswahl der zwei Moden kommt allein aus G (H363).
- (c) Eine su(2) ohne e (innere Quaternionen): w₀^k ist dort ab k = 2 kein reiner Spin (Casimir-Mittel 1,5 statt 2;
  2,25 statt 3,75). Es kommt also darauf an, dass die su(2) durch L(e) oder R(e) läuft, die Bausteine von G.

**C: Zählung.** Mit der Fläche √(k(k+2)/3) der zwei Kern-Moden ist die Zählung in jeder Dimension die des Registers
(γ_L = 1,864700, β = 0,549406, im Fenster; bekannt). Die Werte 0,5854 und 0,6061 aus H363 gehören zum Laplace-Operator der
ganzen Sphäre, nicht zum Spin.

## Lesart

Als Matrizen tragen ½L(e), ½L(u), ½L(e)L(u) nur Spin ½ (H361). Auf Feldmoden vom Grad k wirken sie wie auf k gleiche
Quanten: w₀^k ist die vollständig symmetrische Potenz, Spin k/2. Das ist die Lesart „viele Quanten“ aus r67.3 und H362,
mit der Fläche am gemeinsamen Spin gemessen. Die Spin-Leiter der Zählregel entsteht so in jeder Dimension des Turms:
Stufe k = k Quanten im Kern-Zustand.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (blind gerechnet, Dimension 8 und 16 exakt bestätigt): Die Kern-Moden tragen unter jeder su(2) durch L(e)
  oder R(e) den Spin k/2, unabhängig von der Dimension; die Wahl der Stufe HS(2) ist für die Fläche nicht nötig.
- Gesetzt bleibt (S2): (i) dass nur die zwei Moden größter G-Ladung zählen (C1); (ii) dass die Fläche der Casimir dieser
  su(2) ist und nicht der Laplace-Operator der Sphäre oder die glatte Fläche (das ist C2 selbst); (iii) das Modenbild.
- Nachträglich: Der dritte Erzeuger ½L(e)L(u) zeigt, dass es die Clifford-su(2) aus H361 ist. Keine neue Zahl, kein
  Vergleich mit Messwerten.

## Grenzen

Geprüft sind Basis-Einheiten u, keine allgemeinen Richtungen, und k ≤ 4 (Dimension 16: k ≤ 3; Musterkontrolle k ≤ 3 bzw.
k ≤ 2). Polynome mit Gleitkomma-Koeffizienten in Python (exakt darstellbare Werte), Wolfram exakt für das Standardmuster.
In der Wolfram-Gegenprobe ist die Zeile für Dimension 4 fehlerhaft (die Richtungs-Koordinate des Skripts gibt es dort
nicht; in `k592b_out.txt` erklärt); für Dimension 4 gilt Python. Der Nachtrag k592c ist nach dem Lauf formuliert. Das
Modenbild bleibt eine Einordnung ohne Feldgleichung auf der Sphäre. Qiskit nicht einschlägig.

## Bilanz der Setzungen (H360 bis H364, alle „trägt teilweise“)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H360 | Casimir = Betrag, glatt = Komponente von g | g_j für j > ½; M zählt den Betrag | „woher die höheren Spins“ |
| H361 | Turm trägt als Matrizen Spins nur bis 3 | Spin-Leiter der Zählregel | zurück zu S2 |
| H362 | Leiter und Casimir-Fläche = Laplace-Moden auf S³ | Modenbild; Gewicht 2; kein Krümmungsterm | Gewicht 2, Krümmungsterm |
| H363 | G zeichnet je Stufe genau zwei Moden aus | nur extremale zählen; Stufe HS(2) | Regel „extremal“, Stufe |
| H364 | Kern-Moden tragen Spin k/2 in jeder Dimension | nur extremale zählen; Fläche = Casimir | C1 und C2 in der Form des Postulats |

Ist das Ziel selbst gesetzt? Ja (S2, Z1). Entsteht die Frage nur in einer gewählten Zerlegung? Die Frage nach der Stufe
ja: Sie entstand in H362, weil dort der Laplace-Operator der Sphäre statt des Spins genommen wurde, und ist mit H364 wieder
weg. Stand nach fünf Runden: Das Modell hat einen Träger für alle drei Teile von S2 (Leiter: Potenzen der Kern-Koordinate;
Gewicht 2: die zwei Moden größter G-Ladung; Fläche: Casimir der su(2) durch L(e)). Keiner der drei Teile ist dadurch
begründet: Warum nur diese Moden zählen und warum die Fläche der Casimir ist, steht weiter nur im Postulat. Die offene Wahl
ist wieder bei C1 und C2 angekommen, wo sie vor H360 war, jetzt mit benannten Trägern.

## Vorlage an den Autor (wie in der Vorab-Notiz angekündigt)

1. Den Strang anhalten (Empfehlung): S2 bleibt Postulat. Als Lesart festhalten: „M zählt je Stufe k die zwei Moden
   größter G-Ladung (k Quanten im Kern-Zustand und ihr Konjugiertes) mit der Casimir-Fläche ihres Spins k/2“.
2. Die Lesart als Companion-Runde festhalten (H360 bis H364), ohne neue Rechnung.
3. Weiter nur mit einer neuen Idee, warum M den Betrag (Casimir) und nicht die Komponente zählt; ein weiterer Test ohne
   solche Idee wäre nach dieser Bilanz eine sechste Umbenennung.

Register unverändert (Zählpostulat, β_sym), OP1 offen. H364, k592, k592b, k592c.
