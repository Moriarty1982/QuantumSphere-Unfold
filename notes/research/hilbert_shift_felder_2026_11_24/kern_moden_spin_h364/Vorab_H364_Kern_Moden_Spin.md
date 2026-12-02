# Vorab-Notiz H364: Tragen die Kern-Moden den Spin k/2 unter einer SU(2) des Bestands, unabhängig von der Dimension?

Datum: 2026-12-02. Nummern: H364, k592 (gegen `main`, offene PRs und Zweige geprüft; mit dem Thread zu δ_CP abgestimmt).
Auftrag des Autors nach dem Zwischenstand zu H363: „weiter“. Die Koordination nennt als nächsten Schritt: begründen, warum M
auf S³ (Dimension 4) zählt und nicht auf S⁷ oder S¹⁵, oder den fehlenden Krümmungsterm, je nachdem, was mehr verspricht.
Gewählt ist die Frage nach der Stufe; für den Krümmungsterm fehlt im Bestand eine Feldgleichung auf der Sphäre (H362).

## Kurze Bilanz vor dieser Runde (H360 bis H363, alle „trägt teilweise“)

Hergeleitet: Casimir = Betrag von g (H360); Turm trägt Spins nur bis 3 (H361); Leiter und Casimir-Fläche = Laplace-Moden der
S³ (H362); G zeichnet je Stufe genau zwei Moden aus (H363). Gesetzt geblieben: dass nur diese zwei zählen, dass M auf der S³
der Stufe HS(2) zählt, der fehlende Krümmungsterm. Das Ziel (S2, Z1) ist selbst gesetzt. Die offene Wahl ist viermal
gewandert. Diese Runde greift genau eine der drei Setzungen an (die Stufe) und kann die Zahl der Seed-Einträge nicht senken.
Fällt sie wieder „trägt teilweise“ aus, wird der Strang dem Autor zum Anhalten vorgelegt.

## Frage

H363: Auf S⁷ und S¹⁵ gibt der Laplace-Operator der Sphäre für die zwei Kern-Moden w₀^k, w̄₀^k die Fläche √(k(k+6)/7) bzw.
√(k(k+14)/15), nicht die Casimir-Fläche. Die Zählregel nennt aber die Fläche eines Spins, nicht den Laplace-Operator einer
Sphäre; beides fällt nur auf S³ = SU(2) zusammen. Gibt es im Bestand eine SU(2), unter der die Kern-Moden auch in Dimension 8
und 16 genau den Spin k/2 tragen (Casimir k(k+2)/4)? Dann wäre die Fläche der gezählten Moden in jeder Dimension die
Casimir-Fläche, und die Setzung „M zählt auf HS(2)“ entfiele.

Kandidaten des Bestands: die Linksmultiplikationen ½L(e), ½L(u), ½L(eu) einer Quaternion-Unteralgebra durch die
Verdopplungseinheit e (u eine Basis-Einheit senkrecht zu 1 und e), ebenso die Rechtsmultiplikationen. L(e) und R(e) sind
die Bausteine von G; die Kern-Koordinate w₀ ist Eigenfunktion von beiden.

## Seed-Liste

Betroffen: **S2**, nur die Notiz „Stufe HS(2)“ aus H363. Die Zahl der Einträge kann durch diesen Test nicht sinken (das
Gewicht 2 als Regel und der Krümmungsterm bleiben in jedem Fall gesetzt).

## Vorwissen geprüft

- H361: keine so(3) durch G selbst in span{L, R}; die Verdopplungseinheiten bilden eine Clifford-Algebra (Bilineare: Spin ½).
  Nicht geprüft wurde dort eine so(3) durch L(e) allein und ihre Wirkung auf Feldmoden.
- H362, H363: Modenbild, Kern-Moden, Zählungen auf S³, S⁷, S¹⁵.
- H288: in Dimension 4 ist das zweite Gewicht von G frei, ab Dimension 8 eindeutig.
- k253 (Wiki): HS(2) = ℍ, Zustände auf der Hopf-Sphäre. Autor 25.11.2026: auf HS(0), HS(1) noch keine Masse im strengeren
  Sinn. Das spricht für HS(2) als erste Stufe von M, begründet die Stufe aber nicht.
- Kein früherer Test bestimmt den Spin der Kern-Moden in Dimension 8 oder 16.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind).** Dimension 4: Die Casimir-Operatoren der Links- und der Rechts-SU(2) auf Funktionen sind beide
gleich −Δ/4 der S³ (geprüft auf Moden bis k = 4); w₀^k hat Casimir k(k+2)/4.

**Teil B (blind).** Dimension 8 und 16, Standardmuster, jede Basis-Einheit u senkrecht zu 1 und e:
(i) Schließen ½L(e), ½L(u), ½L(eu) zu einer su(2) (Rest der Kommutatoren)? Ebenso für R.
(ii) Wenn ja: Ist w₀^k (k = 1 … 4) Eigenfunktion des Casimir-Operators dieser su(2), wirkend als Vektorfelder auf
Funktionen, mit Eigenwert k(k+2)/4?
Erwartung, offen gesagt: In Dimension 8 vermute ich Schluss und reinen Spin k/2 (jede Quaternion-Unteralgebra der
Oktonionen wirkt wie ℍ auf ℍ²). Für Dimension 16 habe ich keine Erwartung; die Sedenionen sind nicht alternativ.

**Kontrolle K (blind).** (a) Alle Wandmuster mit Verdrehung in der äußersten Stufe (4 in Dimension 8, 8 in Dimension 16):
dieselbe Prüfung. (b) Gegenprobe an einer Mode, die nicht ausgezeichnet ist: die k-te Potenz einer Richtungs-Koordinate
(G-Ladung ½): trägt sie unter derselben su(2) ebenfalls reinen Spin k/2? Wenn ja, unterscheidet die su(2) die Kern-Moden
nicht (das Gewicht 2 kommt dann allein aus G, wie in H363). (c) Eine su(2) ohne e (drei Einheiten der inneren Quaternionen):
ist w₀^k dort rein? Erwartet: nein.

**Teil C.** Zählung: Gilt B (ii), ist die Fläche der zwei Kern-Moden in jeder Dimension √(k(k+2)/3), die Zählung also die
des Registers (bekannt, im Fenster). Gilt B (ii) nicht, die tatsächlichen Casimir-Erwartungswerte von w₀^k angeben und
damit zählen.

## Urteil nach Regel

- trägt: B (i) und (ii) gelten in Dimension 8 und 16 für jedes u und in allen Mustern aus K (a). Dann ist die Fläche der
  Kern-Moden unabhängig von der Stufe die Casimir-Fläche; die Setzung „Stufe HS(2)“ entfällt (ersetzt durch „Fläche = Casimir
  der SU(2) durch L(e)“, was C2 des Postulats ist).
- trägt teilweise: gilt in Dimension 8, nicht oder nur für einen Teil der u in Dimension 16.
- widerlegt: w₀^k ist schon in Dimension 8 kein reiner Spin k/2.

Register bleibt Zählpostulat, OP1 offen, unabhängig vom Ausgang.

## Werkzeugwahl

numpy (Wandprodukt wie k589/k591), sympy (Vektorfelder auf Polynomen, exakt); Wolfram Language als Gegenprobe (Schluss der
Kommutatoren exakt, Casimir auf w₀^k). Qiskit nicht einschlägig.
