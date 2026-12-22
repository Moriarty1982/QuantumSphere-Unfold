---
test: H637
blind: partial
not_blind: [Kriterien a, b1, b2, b3 (Sätze S1 bis S5 der Handrechnung vor der Vorab-Notiz), Struktur hinter c (S6: Formel der Richtungsalgebra, Zahlen 3, 15, 255, 65 535 und ihre Aufteilung nach r), Abgleich der Formel mit den Gesamtzahlen aus H138 vor der Vorab-Notiz (207 ≤ 255, 79 ≤ 81, o₆ = 5, 18 Winkel), Erwartung zum Urteil („trägt teilweise“ stand in der Vorab-Notiz)]
---
# Ergebnis H637 (k912): Hängen die drei HC-Klassen −1, 0, +1 mit den genau drei Kopien zusammen?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H637_HC_Klassen_Kopien.md` (Commit 0eec770, vor der Rechnung). Rechnung und
Gegenprobe Commit 2b54345. Idee des Autors vom 22.12.2026: „der HC erzeugt doch drei verschiedene Klassen −1, 0, 1, vielleicht
gibt es genau deswegen nur drei Kopien. Also dass die Klasse irgendwie da mit rein spielt.“ Bild: `k912_kopien_klassen.png`
(Skript `k912_bild.py`).

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel** (a, b1 und c erfüllt; b2, b3 und d nicht erfüllt). In der Sache sind es zwei
Teile.

1. **Zur Frage des Autors: nur umbenannt.** Die HC-Größe s beschreibt die drei Kopien exakt (eine Richtung ist genau dann
   eine Kopie, wenn s̄² = s gilt), und mit der HC-Achse als Bezug trägt jede Kopie eine eigene Klasse (0, +, −). Die Klasse
   spielt also mit hinein. Die Zahl drei folgt aber nicht aus den drei Klassen. Sie kommt wie in H138 aus der
   Abschlussbedingung. Die Klassen beschriften die drei Lösungen, sie erzeugen sie nicht.
2. **Im Turm: hergeleitet und blind bestätigt.** Die Zahl der Kopien auf der Stufe HS(n) ist 4^R − 1 mit R = 2^(n−4), also
   3, 15, 255, 65 535. Auf HS(6) gibt es genau 255 Kopien, davon 81 oktonionisch. H138 hatte dort „mindestens 207“ und
   „mindestens 79“. Alle 207 damals gefundenen Richtungen liegen in der vorhergesagten Menge, und eine neue Suche findet keine
   Richtung außerhalb.

Die Erwartung der Vorab-Notiz ist eingetreten.

## Zahlen

**a, Klassen der drei Kopien in den Sedenionen (nicht blind).** Richtung v = (cos θ, sin θ), s = e^{2iθ}.

| Kopie | s | Re s | Im s | Klasse nach Re s (Bezug Blockachse) | Klasse nach Im s (Bezug HC-Achse) | Anteil auf den zwei HC-Achsen |
|---|---|---|---|---|---|---|
| 0° | 1 | 1 | 0 | + | 0 | 50 % : 50 % |
| 60° | ω | −½ | +0,8660 | − | + | 93,3 % : 6,7 % |
| 120° | ω̄ | −½ | −0,8660 | − | − | 6,7 % : 93,3 % |

a-Re ist nicht erfüllt: Zwei Kopien teilen sich die Klasse −, die Klasse 0 kommt nicht vor. a-Im ist erfüllt: Jede Klasse kommt
genau einmal vor. Damit ist a nach Wortlaut erfüllt. Die drei Kopien tragen die drei Klassen genau dann je einmal, wenn die
Bezugsachse bei 15°, 45°, 75°, 105°, 135° oder 165° liegt (Python im Raster 0,01° und exakt, Wolfram mit Reduce). Die HC-Achse
45° gehört dazu, die Blockachse 0° nicht.

**b1, Abschluss in der HC-Größe (nicht blind).** M₄(z, w) = conj(zw) exakt (alle vier Strukturkonstanten). Der volle
Abschlussdefekt verschwindet im Raster 0,01° nur bei 0°, 60° und 120°; der kleinste Defekt daneben ist 3,4·10⁻³. Wolfram:
Abschluss ⇔ t₂(3t₁² − t₂²) = 0 ⇔ s̄² = s (beide Äquivalenzen exakt wahr). Für alle Richtungen gilt
s(M(v, w)) = conj(s(v) s(w)) (2000 Zufallspaare, größte Abweichung 3,7·10⁻¹⁶). Die Abbildung s ↦ s̄² hat die festen Punkte
0, 1, ω, ω̄; in x = Re s allein hat x ↦ 2x² − 1 die festen Punkte 1 und −½, das sind dieselben drei Geraden. b1 ist erfüllt.

**b2, Dreier-Schritt aus dem HC (nicht blind).** Die sechs HC-Buchstaben wirken auf jeder der sieben Richtungsebenen gleich:
R8 als z ↦ iz, L8 als z ↦ −iz, C16 als z ↦ z̄, X als z ↦ i z̄, J_B als z ↦ −i z̄, J_L als z ↦ −z. Die erzeugte Gruppe hat auf
ganz 𝕊 die Ordnung 16, auf der Richtungsebene 8, auf Geraden 4. Ihre Elemente haben die Ordnungen 1 (einmal), 2 (elfmal) und
4 (viermal); ein Element der Ordnung 3 gibt es nicht. 8 der 16 Elemente bilden die Kopienmenge auf sich ab (4 lassen jede
Kopie fest, 4 tauschen 60° und 120°), die anderen 8 bilden jede Kopie auf eine Gegen-Kopie ab (30°, 90°, 150°; dort ist
s³ = −1). Kein Element vertauscht die drei Kopien zyklisch. b2 ist nicht erfüllt. Zum Vergleich: Die Uhr G dreht die Richtungen
bei t = 2π/3 um −60° und vertauscht die Kopien zyklisch; sie ist kein HC-Buchstabe. Der nichtselektive HC-Schritt setzt Re s
auf null und lässt Im s stehen; Im s ist die Differenz der Anteile auf den HC-Achsen 45° und 135° (Abweichung 3·10⁻¹⁶).

**b3, Klassen allein (nicht blind).** Das Klassenpaar (sgn Re s, sgn Im s) bleibt unter s ↦ s̄² gleich auf
{0°} ∪ (45°; 67,5°) ∪ (112,5°; 135°). Das ist ein Viertel des Kreises (Wolfram exakt ¼, Raster 0,249944) und nicht die Menge
der drei Kopien-Geraden. Für sgn Re s allein und für sgn Im s allein ist es je die Hälfte. b3 ist nicht erfüllt.

**Produkt-Regel (S5).** Das Produkt eines Elements der Kopie j mit einem der Kopie k (senkrechte Oktonionen-Anteile) liegt in
der Kopie −(j + k) mod 3: 9 von 9 Paaren, je 21 Paare (p, q), Rest unter 10⁻¹⁵.

**c1, Formel der Richtungsalgebra.** e_{8j+1} · e_{8k+2} = (−1)^(Zahl der Bits in j ODER k) · e_{8(j XOR k)+3} gilt exakt für
n = 4 bis 8 (4, 16, 64, 256 und 1024 Paare, keine Abweichung; Wolfram mit eigenem Produkt für n = 4 bis 7, keine Abweichung).
Die Komponentenregel α_σ(M(v, w)) = conj(α_σ(v) α_σ(w)) hält für n = 4 bis 8 auf 1,4·10⁻¹⁵.

**c2, die vorhergesagten Kopien.** R ist die Zahl der Komponenten, r die Zahl der belegten Komponenten, λ der Faktor in
M(v, v) = λv bei |v| = 1.

| Stufe | R | Kopien | davon oktonionisch (r = R) | Aufteilung nach r (Zahl, λ) |
|---|---|---|---|---|
| HS(4) = 𝕊 | 1 | 3 | 3 | r = 1: 3 (λ = 1) |
| HS(5) | 2 | 15 | 9 | r = 1: 6 (√2); r = 2: 9 (1) |
| HS(6) | 4 | 255 | 81 | r = 1: 12 (2); r = 2: 54 (√2); r = 3: 108 (2/√3); r = 4: 81 (1) |
| HS(7) | 8 | 65 535 | 6561 | r = 1 bis 8: 24, 252, 1512, 5670, 13 608, 20 412, 17 496, 6561; λ² = 8/r |

Für n ≤ 6 sind M(u, u) = u und |u|² = r/R exakt in ℚ(√3) nachgerechnet (Python und Wolfram, kein Rest). Der volle
Abschlussdefekt wie in k321 liegt für alle 3, 15 und 255 Geraden unter 10⁻¹⁴, für n = 7 an 500 zufälligen Geraden ebenso;
M(v, v) = λv hält für alle 65 535 Geraden auf 2,6·10⁻¹⁵. Oktonionisch (Alternator und Normdefekt unter 10⁻⁹) sind genau die
Geraden mit r = R: kein Widerspruch an 3, 15, 255 und (für n = 7) 1424 geprüften Geraden; bei r < R ist der Alternator
deutlich von null verschieden (kleinster Wert 1,4). Alle Geraden sind paarweise verschieden. c2 ist erfüllt.

**c3, die alten Funde (blind).** Alle 3, 15 und 207 Richtungen aus `k321_out.txt` und `k321_out_n6.txt` liegen in der
vorhergesagten Menge (größter Abstand 7,4·10⁻⁷ bei sechsstelliger Ausgabe, Schwelle 10⁻⁵). Auf HS(6) verteilen sich die 207
auf r = 1 bis 4 als 8, 34, 86, 79; es fehlten damals 4, 20, 22 und 2. Die 79 damals als oktonionisch geführten haben alle
r = 4. Die 27 Produkte a ⊗ b ⊗ c gehören zu den 81; aus „mindestens 52 weitere“ in H138 werden genau 54. c3 ist erfüllt.

**c4, neue Suche (blind).** 3000 Zufallsstarts mit dem Verfahren von k321, alle konvergiert: 253 verschiedene Geraden, keine
außerhalb der 255 (größter Abstand zur nächsten vorhergesagten 1,9·10⁻¹⁵). Gefunden je r: 11 von 12, 53 von 54, 108 von 108,
81 von 81. c4 ist erfüllt. Beide Suchen zusammen haben 254 der 255 Geraden gefunden; die eine nie gefundene (Komponenten
0, ω, 0, 0) ist direkt und exakt als abgeschlossen nachgerechnet.

**d, Bestand.** Keine Bestandsstelle bindet die Kopie oder die Generation an die HC-Klasse. d ist nicht erfüllt.

**e, Zusätze (kein Kriterium).**
- Klassen-Muster je Komponente: Die Vorzeichen von Im s allein geben 3, 9 und 81 verschiedene Muster (bei 3, 15 und 255
  Kopien), die von Re s allein 2, 8 und 80, beide zusammen 3, 15 und 255. Mit beiden Vorzeichen ist das Muster auf jeder Stufe
  ein eindeutiges Etikett der Kopie; Im s allein unterscheidet genau die oktonionischen Kopien.
- ℍ → 𝕆 mit derselben Rechnung: abgeschlossen genau bei 0°, 60°, 120° (H477).
- Der Kern span{e_{8j}} ist auf HS(5) assoziativ, auf HS(6) alternativ und normmultiplikativ, aber nicht assoziativ (eine
  weitere achtdimensionale Oktonionen-Algebra, hier nach der Vorab-Notiz nicht gezählt), auf HS(7) nicht alternativ.
- HS(6): Die größte Menge paarweise senkrechter Kopien hat 5 Mitglieder (648 solche Mengen, keine mit einer oktonionischen
  Kopie); zwei oktonionische Kopien sind nie senkrecht. Zwischen den Kopien treten genau die 18 Winkel aus H138 auf.

## Was das heißt

**Was an der Idee stimmt.** Der HC und die Kopien hängen über dieselbe Größe s zusammen. Das Produkt zweier Elemente einer
Richtung verdoppelt deren Winkel und spiegelt ihn (θ ↦ −2θ, in s: s ↦ s̄²). Eine Kopie ist eine Richtung, die dabei bei sich
bleibt. Liest man s an der HC-Achse ab, dann hat die Kopie im Block (0°) die ausgeglichene Bilanz 50 : 50, und die zwei
schrägen Kopien (60° und 120°) sind zu 93 % auf je eine der zwei HC-Achsen gelegt. Das sind die drei Klassen 0, + und −, jede
genau einmal.

**Warum daraus die Drei nicht folgt.**
- Drei Vorzeichen (−, 0, +) hat jede Größe, für jede Richtung. Ausgewählt werden die drei Richtungen durch die Gleichung
  s̄² = s, also 3θ ≡ 0 als Gerade. Die Drei ist „einmal verdoppeln, einmal spiegeln“, die Kubik aus H138 und H339.
- Die Zuordnung hängt an der Bezugsachse. In der Lesart des Bestands (Sektorregel T3, Vorzeichen von Re s) tragen die Kopien
  +, −, −. Je einmal kommen die Klassen nur an sechs Achsen vor, zu denen die HC-Achse gehört.
- Der HC kann nicht von einer Kopie zur nächsten weiterdrehen. Seine Buchstaben erzeugen eine Gruppe der Ordnung 16 ohne
  Dreier-Element: Sie spiegeln (60° ↔ 120°, 0° bleibt) oder führen aus den Kopien heraus. Den Dreier-Schritt macht die Uhr G.
- Die zwei Dreien sind verschieden gebaut. Vorzeichen kennen nur den Tausch von + und −. Die Kopien bilden einen Dreier-Ring:
  Kopie j mal Kopie k liegt in Kopie −(j + k) mod 3 (H241). Zum Beispiel gibt + mal + wieder +, und + mal − gibt 0.
- Die Vorzeichen allein wählen nichts aus: Ein Viertel aller Richtungen behält sein Klassenpaar unter dem eigenen Produkt.
- Im HC des Bestands ist die Null kein dritter Ausgang (H345, H359: zwei Ausgänge). Hier ist die Klasse 0 die ausgeglichene
  Bilanz der zwei Ausgänge.

**Gegenprobe im Turm.** Auf HS(5) gibt es 15 Kopien, auf HS(6) 255. Eine einzelne Klasse legt die Kopienzahl dort nicht fest.
Die Drei der Sedenionen bleibt aber der einzige Baustein: Jede der R Komponenten ist leer oder trägt eine der drei
Sedenionen-Kopien (1, ω, ω̄), nicht alle sind leer. Das gibt 4^R − 1 Kopien, und 3^R davon haben keine leere Komponente; genau
diese sind oktonionisch. In der Sprache der Algebra: Die Richtungen bilden die multikomplexen Zahlen mit dem Produkt
M(𝒵, 𝒲) = (𝒵𝒲)*, und eine Kopie ist genau ein Idempotent u ≠ 0 dieses Produkts (M(u, u) = u, u = v/λ).

**Für H138.** Die offene Zählung „HS(6) ≥ 207, nicht gesättigt“ ist geschlossen: genau 255, davon 81 oktonionisch und 174
nicht alternativ. HS(7) hätte 65 535 Kopien, davon 6561 oktonionisch. Die Folge 3, 15, 255, 65 535 quadriert N + 1 bei jeder
Verdopplung.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, unter der Setzung „Kopie“ aus H138):** Abschluss ⇔ s̄² = s; die Richtungsalgebra des Turms als
  multikomplexe Zahlen mit Gesamtkonjugation; N_n = 4^R − 1 und 3^R oktonionische Kopien; λ² = R/r; die Aufteilung
  255 = 12 + 54 + 108 + 81; keine Dreier-Elemente in der HC-Gruppe; die Produkt-Regel.
- **Gesetzt:** „Kopie“ als O_v mit gemeinsamer Eins und G₂-Stabilität (H138), ohne Unteralgebren des Kerns; das Wörterbuch
  „untere Hälfte ≙ E, obere Hälfte ≙ B“ für die Richtungen; die zwei Bezugsachsen; die Klasse 0 als ausgeglichene Bilanz; die
  Übertragung der HC-Größe auf höhere Stufen (ein s je Komponente, im Bestand nicht vorhanden); „Kopie = Generation“ (P3).
- **Nur umbenannt:** die Zuordnung Klasse ↔ Kopie (a-Im) ist eine Beschriftung; b1 ist die Bedingung Im z³ = 0 aus H138 in der
  Größe s; die Produkt-Regel ist H241.
- **Nachträglich (kein Befund):** Beide Suchen zusammen finden 254 von 255. J_L und C16·J_L erhalten die Kopien trivial. Mit dem
  Kern von HS(6) gäbe es nach dem Wortlaut „unital, G₂-stabil, achtdimensional“ 256 = 4⁴ Unteralgebren. Die Anteile 93,3 % und
  6,7 % sind cos² 15° und sin² 15°.
- **Nachträglich, von Hand, nicht geprüft:** Die Brannen-Form liest dieselbe Größe ab, √m_k ∝ 1 + √2 Re(e^{iδ} s_k) mit
  s_k = ω^k. Beim Baumwert π/6 des Re-Sektors (S3) ist cos(δ + 2πk/3) für eine Kopie null; die drei Kopien tragen dort die
  Klassen +, −, 0. Der Baumwert π/12 des Im-Sektors ist keine solche Achse (dort verschwindet eine Masse, keine Klasse). Das
  Verhältnis zu H247 (δ = θ/2) und H413 ist nicht geprüft; es berührt S3 und den ruhenden Strang φ.

## Mängel der Vorab-Notiz

1. S4 nennt für die HC-Buchstaben „eine Gruppe der Ordnung 8 (D₄)“. Das gilt auf der Richtungsebene; auf ganz 𝕊 hat die Gruppe
   die Ordnung 16. Für b2 ändert das nichts.
2. S4 sagt „nur C16 bildet die Kopienmenge auf sich ab“. Auch J_L tut das (es wirkt auf den Richtungen als −1, also als Gerade
   gar nicht). Richtig ist: Von den sechs Buchstaben erhalten C16 und J_L die Kopienmenge, keiner vertauscht sie zyklisch.
3. Kriterium a ließ zwei Lesarten zu und ist nur mit der zweiten erfüllt. Die Lesart, die dem Wortlaut des Autors und der
   Sektorregel des Bestands am nächsten liegt (Re s), ist nicht erfüllt. Die Regel war in Kenntnis der Handrechnung
   geschrieben. Deshalb steht das Urteil „nach Wortlaut“.
4. c4 kann Vollständigkeit nicht zeigen: Die Suche ist auch mit 3000 Starts nicht gesättigt (253 von 255). Dass es keine
   weiteren Kopien gibt, ruht auf der Herleitung (S6) und der exakten Nachrechnung, nicht auf der Suche.
5. Für n = 7 sind Alternator und Normdefekt nur an Stichproben geprüft (1424 von 65 535 Geraden), der volle Abschlussdefekt an
   500; so stand es in der Vorab-Notiz.

## Prüfungen und Grenzen

- **Werkzeuge.** Python (ganzzahlige Strukturkonstanten, sympy exakt in ℚ(√3), numpy und scipy für die Suche), Gesamtlauf
  135 s. Wolfram Language als Gegenprobe mit eigener Umsetzung des Produkts, exakt: Formel für n = 4 bis 7, die Äquivalenzen
  für n = 4, feste Punkte, Bezugsachsen, das Maß ¼ aus b3, die 3, 15 und 255 Geraden mit Zahlen je r und λ, Alternator je r auf
  HS(6), HC-Matrizen und Gruppe. Wertevergleich: 52 Paare, keine Abweichung. Qiskit nicht eingesetzt (kein Schaltkreis).
- **Nicht in Wolfram nachgerechnet:** die Geraden von HS(7), die Komponentenregel, der Normdefekt, der HC-Schritt, die
  Vorzeichen einzeln in b3, die Produkt-Regel, der Abgleich mit den alten Funden, die neue Suche und die Zusätze.
- **Fehlgeschlagener Aufruf.** Ein Wolfram-Aufruf (Solve über den reellen Zahlen mit einer komplexen Gleichung) gab
  `Solve::nddc` und unbrauchbare Zeilen; sie stehen wörtlich in `k912b_out.txt`. Der Ersatzaufruf mit Real- und Imaginärteil
  gibt die vier festen Punkte. Die Warnungen `Symbol::undefined2` des Werkzeugs betreffen Namen, die im Aufruf selbst definiert
  werden, und stehen ebenfalls in der Ausgabe.
- **Saat der Suche.** `SeedSequence(637).spawn(30)`, 30 Blöcke zu je 100 Starts auf vier Prozessen; die Vorab-Notiz nennt nur
  „Saat 637“.
- **Produkt in Python.** Tafel, Alternator und Normdefekt laufen über die Basis-Vorzeichen derselben Rekursion. Gegen das
  Vektorprodukt aus k321 ist das für n ≤ 6 geprüft (Abweichung 0), für n = 7 und 8 nicht; die Formel für n = 7 deckt Wolfram
  unabhängig ab, n = 8 steht nur in Python.
- **Grenzen.** „Kopie“ wie in H138; farbstabile Unteralgebren und Unteralgebren des Kerns sind nicht gezählt. Die Klasse einer
  Kopie hängt an der Bezugsachse. Der Test sagt nichts über Massen und nichts über die Zuordnung Generation → Kopie (B4).
  Jenseits von HS(7) ist nur die Formel für n = 8 geprüft, nichts aufgezählt. Ob die Zählung 4^R − 1 in der Literatur steht,
  ist nicht geprüft; im Bestand steht sie nicht.
- **Frame.** Reine Algebra im festen Blockrahmen, keine Frame-Abbildung, keine Messwerte.

## Seed-Liste

Zahl der Einträge gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. Die ungezählte Prämisse P3 (Kopie = Generation)
und das Bit B4 sind unberührt. Die Zahl drei ist kein Eintrag der Liste; sie folgt weiter aus der Setzung „Kopie“ (H138).

## Mögliche Folgetests

- **Die 30° des Re-Sektors als Klassen-Achse.** Beim Baumwert π/6 trägt genau eine Kopie die Klasse 0 (oben, nachträglich und
  ungeprüft). Zu testen wäre, ob eine Bestandsregel diese Achse verlangt und was dann für π/12 gilt. Das könnte an S3 rühren;
  das Risiko einer bloßen Umbenennung ist hoch (H413 kennt den gemeinsamen Faktor cos(δ + π/3)).
- **Satz zum Turm festmachen.** Die Zählung 4^R − 1 als Satz mit Beweis in Lean (wie H591 für die Sedenion-Befunde), dazu
  die Literatur prüfen.
- **Farbe statt G₂.** Dieselbe Zählung für Unteralgebren, die nur unter der Farb-Untergruppe stabil sind (Grenze aus H138).
