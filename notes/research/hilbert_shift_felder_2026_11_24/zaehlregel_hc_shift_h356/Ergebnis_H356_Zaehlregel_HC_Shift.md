# Ergebnis H356 (k584): Ist die zweite Zählregel der Hilbert-Shift des HC?

Datum: 2026-12-02. Vorab-Notiz: `Vorab_H356_Zaehlregel_HC_Shift.md` (Commit 80bc5b2a, vor der Rechnung).
Anlass: Frage des Autors, ob die zweite Zählregel der Hilbert-Shift des HC ist („die Koeffizienten kommen mir verdächtig
bekannt vor“).

## Urteil: trägt teilweise

Die glatte Fassung der zweiten Zählregel ist exakt die Kette des fairen HC. Die Register-Fassung mit Casimir-Fläche ist
es nicht. Teil A war nicht blind (Ergebnis stand analytisch fest), Teile B und C blind.

## Was gerechnet wurde

**Teil A (nicht blind, exakt; sympy, Wolfram, Qiskit).**

- Der Term der glatten Regel, 2·x^(k+1), ist die Wahrscheinlichkeit, dass k + 1 Ausgänge eines symmetrischen HC mit
  Ausgangswahrscheinlichkeit x in Folge gleich sind; die 2 vorn zählt die zwei Ausgänge. Summe 2x²/(1 − x).
- Die Schlussbedingung „Summe = 1“ hat genau die Lösung x = ½. Das ist der faire HC, also der erste Stoß aus HS(0)
  (H324: exakt ½ : ½). Mit x = 2^(−γ/2) ist das γ = 2 (Hopf-Wert).
- Die Terme sind dann ½, ¼, ⅛, …, also 2^(−k) = 1/dim A_k der Stufe k des Hilbert-Shift-Turms (k253). Der Spin
  j = k/2 zählt die Verdopplungen. Qiskit: k + 1 Hadamard-Schritte geben „alle gleich“ mit 2^(−k) für k = 1 … 6.
- Schiefe Kette (a, b = (1 ± m)/2, H345): Summe = 4/(1 − m²) − 3 (Rest 0), gleich 1 nur bei m = 0. Ein HC mit
  endlicher Stärke m schließt die Zählung also nicht; nur der faire.
- Die Überlappform aus r67.3 (Terme 2β^(2k)) schließt bei β² = ⅓ und ist eine andere Kette mit derselben Summe.

**Teil B (blind): Casimir-Regel gegen einen festen Katalog von 26 Kettenverteilungen.**

- Casimir-Verteilung p_k = 2·2^(−γ_L c_k): 0,549161; 0,242315; 0,111136; 0,051683; … Die Verhältnisse laufen von 0,441
  auf 0,474, die Verteilung ist nicht geometrisch.
- Kleinste Totalvariation 0,0492 (faire Kette, m = 0); Schwelle 10⁻³ um den Faktor 49 verfehlt. Nächster Eintrag 0,069
  (m = ⅓, erster Treffer gemischt). Alle Einträge mit m = β_sym oder 2β_sym/(1 + β_sym²) liegen bei 0,14 und mehr.
- Maßstab (zählt nicht): die beste frei angepasste geometrische Kette (q = 0,4509) erreicht 0,0058, also auch nicht die
  Schwelle.

**Teil C (blind, eine Zahl).** Zählung über das |G|-Spektrum der HC-Gewichte (sieben Richtungen ½, ein Kern 3/2):
7x + x³ = 1 gibt x = 0,142444, γ = 5,6231, β = 0,835479. Außerhalb des Fensters [0,549074; 0,549784], wie im Überschlag
der Vorab-Notiz erwartet.

**Teil D (nachträglich, Einordnung).** Die HC-Gewichte aus H345 sind ½ ± 1 = 3/2 und −½. Im glatten Paket ist ½ = 1/γ
und das Verhältnis der Beträge 3 = γ + 1; tanh(½ ln 3) = ½. Das ist dieselbe ½ wie in H288 (Gewicht des Spin-Lifts) und
keine neue Zahl. Die bekannten Koeffizienten sind also wirklich dieselben, aber über H288 schon verbucht.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): glatte Regel = Kette gleicher Ausgänge eines symmetrischen HC; Schluss genau beim fairen HC;
  Terme = 1/Dimension der Turmstufen; schiefe Kette schließt nicht.
- Gesetzt: die Lesart „Spin j = k/2 entspricht k Verdopplungen des Turms“ und „Zählen = Ausgänge in Folge gleich“.
  Der Bestand enthält keine Regel, die M eine solche Kette zuschreibt. Gesetzt bleibt auch die glatte Fläche j + ½
  statt der Casimir-Fläche.
- Widerlegt (blind): Casimir-Regel als HC-Kette des Katalogs; Zählung über das |G|-Spektrum.
- Nachträglich: Die Abweichung der Casimir-Verteilung von der fairen Kette sitzt ganz im ersten Term,
  TV = p₁ − ½ = 2^(1−γ_L) − ½ = 0,0492. Der erste Term 0,549161 ist der Beinahe-Treffer aus r67.4a (≈ β_sym = 0,549406).
  Das ist keine neue Gleichung, nur dieselbe Nähe in anderer Schreibweise.

## Bilanz der Setzungen (H355 und H356, beide „trägt teilweise“)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H355 | Hopf-Wert verlangt Gewicht 2; 2, ½, 3 eine Zahl | Hopf-Wert als Ziel, gleiche Zählung in M und T, glatte Fläche | von „warum 2“ zu „warum glatte Fläche und Hopf-Wert“ |
| H356 | glatte Regel = faire HC-Kette, Terme 1/dim A_k | Lesart Spin = Zahl der Verdopplungen; glatte Fläche | dieselbe Stelle: glatte Fläche statt Casimir |

Die offene Wahl ist in beiden Tests dieselbe: glatte Fläche j + ½ (Hopf-Wert, β = 1/√3, außerhalb des Fensters) gegen
Casimir-Fläche (Register, im Fenster). Die HC-Lesart erklärt die glatte Fassung vollständig, aber gerade nicht die
Fassung, die das Register trägt. Das Ziel ½ ln 3 bleibt selbst gesetzt (H287). Die Frage entsteht nicht nur in einer
gewählten Zerlegung: Der Unterschied der zwei Fassungen ist eine Zahl (erster Term 0,549 gegen ½).

## Weggabel für den Autor

1. Strang anhalten (Empfehlung): Die HC-Lesart ist festgehalten; sie ändert keine Zahl im Register.
2. Den ersten Term prüfen: Gibt der Bestand einen Grund, warum der erste Schritt der Kette (Spin ½) mit 2^(1−γ_L)
   statt ½ zählt, also einen schiefen ersten Stoß bei sonst fairer Kette? Das wäre ein eigener Test mit Vorab-Notiz.
3. Die Lesart „Spin = Zahl der Verdopplungen“ gegen den Turm prüfen (ob j = k/2 im Bestand an A_k hängt).

## Grenzen

OP1 bleibt offen. Das Register bleibt beim Zählpostulat, β_sym unverändert. Kein Vergleich mit Messwerten außer dem
festen Fenster in Teil C. Werkzeuge: Python (sympy, mpmath, Qiskit) und Wolfram Language; alle Zahlen stimmen überein.
Wolfram meldete nur N::meprec bei Termen der Größe 10⁻¹⁷⁰ (siehe `k584b_out.txt`).

H356, k584, k584b. Nächste freie Nummern: H357, k585 (vor Vergabe gegen `main` und offene Zweige prüfen).
