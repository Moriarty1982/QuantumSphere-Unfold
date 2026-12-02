# Ergebnis H363 (k591): Wählt G auf der Sphäre des Modells genau zwei Moden je Stufe aus?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H363_Gewicht_Zwei_G.md` (Commit de8bd1f0, vor der Rechnung).
Auftrag des Autors nach H362: „weiter“ (Option 2 der Weggabel: Gewicht 2 über G).

## Urteil: trägt teilweise

G hat auf jeder Stufe der Sphäre genau zwei Moden mit größter Ladung. Das Gewicht 2 bekommt damit einen Träger, der keinen
von Hand gewählten Faser-Sektor braucht. Es hängt aber nicht an der Hand von G, die Regel „nur diese zwei Moden zählen“
bleibt gesetzt, und Auswahl und Casimir-Fläche passen nur in Dimension 4 zusammen.
**Seed-Liste: Zahl der Einträge gleich** (S2 bleibt, mit einer Notiz).

## Ergebnis nach Teilen

**A (nicht blind): genau zwei extremale Moden.** G = −½L(e) − R(e) ist im Standardmuster antisymmetrisch, erzeugt also eine
Bewegung der Einheitssphäre. Ladungen (Wolfram exakt): 3/2 einfach (Kern-Ebene span{1, e}), ½ einfach, dreifach, siebenfach
(Dimension 4, 8, 16), gegensinnig zum Kern. Auf Stufe k haben genau zwei Moden den größten Betrag der G-Ladung, 3k/2: w₀^k
und sein Konjugiertes, w₀ die Kern-Koordinate. Abgezählt für k = 1 … 5 in allen drei Dimensionen; direkt auf den
harmonischen Polynomen nachgerechnet in Dimension 4 (k ≤ 5: 4, 9, 16, 25, 36 Moden) und Dimension 8 (k ≤ 3: 8, 35, 112).

**B (nicht blind): Es hängt nicht an der Hand.** Für aL(e) + bR(e):

| (a, b) | Dimension 4 | Dimension 8 und 16 |
|---|---|---|
| (1, 0), (0, 1): nur links oder nur rechts | 2(k+1) Moden | viele (8, 20, 40, … bzw. 16, 72, 240, …) |
| (½, 1): G | 2 | 2 |
| (1, ½): gespiegelte Gewichte | 2 | 2 |
| (1, 1) | 2 | 2 |
| (½, −1), (1, −1): gegensinnig | 2 | viele (6, 12, 20, … bzw. 14, 56, 168, …) |

Genau 2 gibt es, sobald L und R beide und gleichsinnig eingehen (ab > 0; in Dimension 4 genügt a, b ≠ 0): Dann hat der
Kern die Ladung a + b, die Richtungen a − b, und die größte Ladung ist einfach. Die Linkshändigkeit (a ≠ b, −3 : 1) wird
dafür nicht gebraucht; die gespiegelte Kombination gibt dieselbe Auswahl. Eine einseitige Multiplikation (reine Hand) gibt
gerade nicht 2.

**Kontrolle K (blind): alle Wandmuster.** G ist in 2 von 4 (Dimension 4), 4 von 8 und 8 von 16 Mustern antisymmetrisch,
nämlich genau wenn die äußerste Verdopplung eine Verdrehung ist (e² = −1; wie H278). In allen diesen 14 Mustern ist das
Spektrum dasselbe und die Auswahl gibt genau 2. Kriterium K erfüllt. An einer Spiegelwand (e² = +1) hat G reelle
Eigenwerte ±½, ±3/2: ein Schub, keine Bewegung der Sphäre; dort ist das Modenbild nicht anwendbar.

Lage des Paars: Es ist ein konjugiertes Paar in der Kern-Ebene (m_L = m_R = ±j), nicht die zwei Pol-Moden eines
Faser-Sektors, wie H362 sie von Hand gesetzt hatte (die hätten die G-Ladungen 3k/2 und k/2). Beide Lesarten geben die
Zahl 2. Der Fluss von G ist selbst keine Hopf-Faserung (Ladungen 3/2 und ½); L(e) und R(e) einzeln sind es.

**C (blind): Zählung mit Gewicht 2 auf der Sphäre, auf der G wirkt.**

| Sphäre | Fläche | γ | β | Fenster |
|---|---|---|---|---|
| S³ (Dimension 4) | √(k(k+2)/3) | 1,864700 | 0,549406 | innen (Register, nicht blind) |
| S⁷ (Dimension 8) | √(k(k+6)/7) | 2,042675 | 0,585392 | außerhalb |
| S¹⁵ (Dimension 16) | √(k(k+14)/15) | 2,161548 | 0,606134 | außerhalb |
| G-Ladung selbst oder Kreis der Kern-Ebene | k | 1,584963 | 0,475704 | außerhalb |

Nur die S³ gibt das Register. In der vollen Algebra (Oktonionen, Sedenionen), in der G nach H288 seine Gewichte eindeutig
hat, gibt dieselbe Zählung andere Werte.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (A, B aus den bekannten Ladungen, nicht blind; K und C blind): G zeichnet je Stufe genau zwei Moden aus, in
  jedem Muster mit Verdrehung; Grund ist die einfache, größte Ladung des Kerns, nicht die Hand.
- Gesetzt bleibt (S2): (i) dass nur die Moden mit größter G-Ladung zählen (das ist C1 in neuer Form: m = ±j heißt jetzt
  „extremal unter G“); (ii) dass die Zählung auf der S³ der Stufe HS(2) läuft und nicht auf der Sphäre der vollen Algebra;
  (iii) Modenbild und fehlender Krümmungsterm aus H362.
- Nachträglich: Die Kern-Ebene span{1, e} ist dieselbe Ebene, in der H288 die Wandtiefe ½ ln 3 abliest und H290 den Kern
  ℂ der Sprache ℂ ⊕ ℂ⁷ hat. Die zwei gezählten Moden je Stufe sind in dieser Lesart die Potenzen des Kerns und ihr
  Konjugiertes. Keine neue Zahl, kein Vergleich mit Messwerten.

## Grenzen

Teile A und B standen vor der Rechnung fest (in der Vorab-Notiz offengelegt). Für Dimension 4 mit ab < 0 hatte die
Vorab-Notiz keinen Wert genannt; dort gibt es ebenfalls 2. Die Abzählung in Dimension 16 und für k ≥ 4 in Dimension 8 läuft
über die Ladungen der Monome, nicht über die Operatoren auf den Polynomräumen. Wolfram bestätigt die Spektren exakt, die
direkte Abzählung in Dimension 4 (k ≤ 4) und Dimension 8 (k = 1) und die Zahlen in C; die direkte Rechnung für Dimension 8,
k = 2 lief in Wolfram nicht durch (`Eigenvalues::lconv`, in `k591b_out.txt` erklärt), dort gilt nur Python. Die Lesart „G
wirkt auf Feldmoden der Sphäre“ ist eine Einordnung; im Bestand steht dafür keine Feldgleichung auf der Sphäre. Qiskit nicht
einschlägig.

## Bilanz der Setzungen (H360 bis H363, alle „trägt teilweise“)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H360 | Casimir = Betrag, glatt = Komponente von g | g_j für j > ½; M zählt den Betrag | „woher die höheren Spins“ |
| H361 | Turm trägt Spins nur bis 3, G keinen | Spin-Leiter der Zählregel | zurück zu S2 |
| H362 | Leiter und Casimir-Fläche = Laplace-Moden auf S³ | Modenbild; Gewicht 2; kein Krümmungsterm | Gewicht 2 und Krümmungsterm |
| H363 | G zeichnet je Stufe genau zwei Moden aus | nur extremale Moden zählen; S³ statt S⁷ oder S¹⁵ | Regel „extremal“ und Wahl der Stufe HS(2) |

Ist das Ziel selbst gesetzt? Ja (S2, Z1). Entsteht die Frage nur in einer gewählten Zerlegung? Das Gewicht 2 hat jetzt
zwei gleichwertige Träger (Pol-Moden eines Faser-Sektors, extremale Moden von G); keiner erklärt, warum die übrigen Moden
nicht zählen. Die offene Wahl ist viermal gewandert. Neu sichtbar geworden ist eine Weggabelung, die bisher stillschweigend
gewählt war: Die Zählregel passt zur Sphäre der Quaternion-Stufe (S³), die Feldgleichung mit eindeutigem G lebt auf der
Oktonion- und Sedenion-Stufe. Dass M auf HS(2) zählt, ist eine eigene Setzung.

## Weggabel für den Autor

1. Die Frage ruhen lassen (Empfehlung): S2 bleibt Postulat. Festgehalten ist die Lesart „Laplace-Moden der Hopf-Sphäre
   der Stufe HS(2), je Stufe die zwei Moden größter G-Ladung, ohne Krümmungsterm“. Nach vier Runden mit „trägt teilweise“
   ist die offene Wahl nicht kleiner geworden.
2. Die Stufe prüfen: Gibt es im Bestand einen Grund, dass M auf HS(2) zählt (etwa weil nur dort die Algebra assoziativ ist
   und die Sphäre eine Gruppe)? Klar umrissen, aber mit der Gefahr einer weiteren Umbenennung.
3. Den Krümmungsterm (H362, Option 3): braucht zuerst eine Feldgleichung auf der Sphäre; Erkundung.

Register unverändert (Zählpostulat, β_sym), OP1 offen. H363, k591, k591b.
