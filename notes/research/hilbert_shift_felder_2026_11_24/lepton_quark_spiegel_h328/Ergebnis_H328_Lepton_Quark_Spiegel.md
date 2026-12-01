# Ergebnis H328 (k555): In der Familienstruktur ist der farbige Block dreimal das Spiegelbild des Leptonblocks; Massen, Winkel und S1 folgen daraus nicht

**Datum:** 2026-12-01. **Vorab:** `Vorab_H328_Lepton_Quark_Spiegel.md` (Commit 73931f31, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 und K4 nicht). **Teilweise nicht blind:** K1 und das Scheitern von K4 waren auf Papier mit
der Oktonion-Regel skizziert; K3 war als erfüllt erwartet und ist es **nicht**. **Blind** waren die Rechnung in den Sedenionen, die
Linksmultiplikationen, Zahl und Lage der Bildräume, alle Zusammensetzungen mit C, K₀ und J3 und der Drehsinn je Bildraum. OP3 und OP4
bleiben offen, das Register bleibt, wie es veröffentlicht ist. Aus diesem Test entsteht keine Vorhersage für Quarks.

## Werkzeuge und Prüfungen
- `k555_test_h328.py` → `k555_out.txt` (Python: numpy, scipy `expm`; Sedenionen wie k552/k553, J3 wie k544). 96 Kandidaten. Keine Warnungen.
- `k555b_gegenprobe.wl` → `k555b_out.txt` (Wolfram Language, exakt, eigenes Produkt; alle Vergleiche als exakte Matrixgleichungen, Teil D
  symbolisch in t). Ein Lauf. Alle gemeinsamen Aussagen und Anzahlen stimmen.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein Such- oder Guard-Ablauf der Maschine). Die Aufzählung der 96 Kandidaten
  ist in beiden Werkzeugen unabhängig durchlaufen.
- Grenzen: Kandidaten nur Links- und Rechtsmultiplikation mit einer farbigen Basiseinheit, allein oder mit C, K₀, J3; geprüft ist die
  Familienstruktur (R₇, R₈, R₁₅) und der Fluss von G, nicht Farbe und Ladung. Ob die drei Bildräume die drei Farben der su(3)_c aus OP3
  sind, ist **nicht** geprüft; „Farbe“ steht unten in Anführungszeichen.

## Antwort auf die Frage
**Ja für die Familienstruktur, nein für alles, was am Fluss hängt.** Die Rechtsmultiplikation mit einer farbigen Einheit bildet den
Leptonblock auf einen 4-dimensionalen Teil des farbigen Blocks ab und kehrt dabei alle drei Familien-Achsen um. Das ist eine Spiegelung
(Determinante −1), und es gibt genau drei solche Bilder; zusammen sind sie der ganze farbige Block. Der Spiegel vertauscht aber nicht mit
dem Fluss von G: Der Kern der Leptonen landet auf Richtungen, und die Quark-Seite hat keinen Kern. Deshalb folgen weder Massen noch Winkel.
Der Frame-Tausch J3 und der Zeitumkehr-Spiegel C vertauschen Leptonen und Quarks nicht; beide lassen die Blöcke fest.

## Was gerechnet ist
1. **Der Spiegel (Teil A, exakt).** Für jede der 12 farbigen Einheiten e_c gilt auf H_n: R(e_c)·R_a = −R_a·R(e_c) für a = 7, 8, 15. Das Bild
   liegt ganz im farbigen Block und hat Dimension 4. Die Linksmultiplikation L(e_c) tut dasselbe mit der Linkswirkung der Familie und macht
   aus Links Rechts mit Muster (+, +, +).
2. **Kein Kandidat ist eine Drehung.** Von 96 Kandidaten vertauschen 48 mit der Rechtswirkung der Familie bis auf Vorzeichen, und bei allen
   48 ist das Produkt der Vorzeichen −1. Einen Kandidaten mit Produkt +1 gibt es nicht. Das ist H125 Teil A3 (Determinante −1 gegen +1) als
   ausdrückliche Abbildung.
3. **Drei Bilder (Teil A).** Die Bildräume sind genau drei, paarweise senkrecht, und ihre Summe ist der farbige Block:
   span(e₁, e₆, e₉, e₁₄), span(e₂, e₅, e₁₀, e₁₃), span(e₃, e₄, e₁₁, e₁₂). Jeder ist unter R₇, R₈, R₁₅ fest, in jedem ist [R₇, R₈] = +2R₁₅,
   und in jedem dreht die Familie längs des Flusses mit +1 (Leptonblock: −2). Auf jeden Raum führen vier Rechtsmultiplikationen.
4. **Zwei Vorzeichenmuster (Teil A, blind).** Ohne Zusatz und mit der Konjugation K₀ ist das Muster (s₇, s₈, s₁₅) = (−, −, −), 24 Fälle.
   Zusammengesetzt mit dem Zeitumkehr-Spiegel C oder dem Frame-Tausch J3 ist es (−, +, +), 24 Fälle. Im ersten Fall kehrt der Spiegel die
   Zeit-Einheit I = R(e₈) um (er ist bezüglich I antilinear), im zweiten lässt er sie fest.
5. **Die Spiegel des Bestands allein (Teil B).** C, K₀ und J3 lassen beide Blöcke fest. C dreht die Familie (+, −, −) und kehrt G um. K₀
   macht aus der Rechtswirkung die Linkswirkung. J3 kehrt R₈ und G um und hat für R₇ und R₁₅ keine Vorzeichenregel. J3·ψ·J3⁻¹ ist kein
   Spiegel der Liste.
6. **Spiegel und Fluss (Teil C, exakt).** H = I·G ist auf H_n (3/2, ½, 3/2, ½), auf dem farbigen Block überall ½. Für ψ = R(e_c) gilt
   G·ψ = −⅓·ψ·G auf dem Kern und G·ψ = −ψ·G auf den Lepton-Richtungen (e₇, e₁₅). Es gibt kein gemeinsames λ. Der Kernanteil des Bildes ist
   null: Die Ablesung a_k = Re z + cos(δ + 2πk/3) aus H247 ist im Bild nicht definiert (Summe null).

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | R(e_c) spiegelt die Familie, Muster (−, −, −), für alle 12 farbigen c | K1 | **erfüllt** (nicht blind als Erwartung, Rechnung blind) |
| A | genau drei Bildräume, senkrecht, Summe = farbiger Block | K2 | **erfüllt** (blind) |
| A | zwei Muster, (−, −, −) und (−, +, +); s₈ hängt daran, ob C oder J3 dabei ist | K3 | **nicht erfüllt** (blind; erwartet war erfüllt) |
| C | G·ψ = −⅓·ψ·G (Kern), −ψ·G (Richtungen); kein gemeinsames λ | K4 | **nicht erfüllt** (so erwartet) |
| B | C, K₀, J3 lassen die Blöcke fest | Bericht | – |
| D | Drehsinn +1 in jedem der drei Bildräume, −2 im Leptonblock | Bericht | – |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Es gibt den Spiegel, und er kehrt alle drei Familien-Achsen um.
- **K2 erfüllt.** Der farbige Block ist dreimal das Spiegelbild des Leptonblocks.
- **K3 nicht erfüllt.** Ob der Spiegel die Zeit-Einheit umkehrt, ist nicht eindeutig; es hängt am Zeitumkehr-Spiegel.
- **K4 nicht erfüllt.** Der Spiegel vertauscht nicht mit dem Fluss.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nicht
- **Fortschritt (blind):** Die Aussage von H125 hat jetzt eine Abbildung. „Die Familie der Quarks ist relativ zu der der Leptonen
  konjugiert“ heißt: Rechtsmultiplikation mit einer farbigen Einheit, Spiegelung aller drei Achsen. Unter 96 Kandidaten gibt es keine
  Drehung, nur Spiegel.
- **Fortschritt (blind):** Die Zahl drei kommt ohne Zutun heraus. Der farbige Block zerfällt in genau drei Spiegelbilder des Leptonblocks.
  Das passt zum Bild „Leptonen als vierte Farbe“, ist hier aber nur für die Familienstruktur gezeigt, nicht für die su(3)_c.
- **Fortschritt:** Es ist jetzt klar, warum der Spiegel keine Massen überträgt. Der Leptonblock hat einen Kern (Frequenz 3/2) und zwei
  Richtungen (½); die Bilder haben nur Richtungen (½). Das Verhältnis −2 : +1 des Drehsinns aus H326 ist genau das: −(3/2 + ½) gegen
  +(½ + ½). In dieser Struktur sind Quarks „Leptonen ohne Kern“.
- **Kein Fortschritt:** S1 ist nicht ersetzt. Der Spiegel überträgt die Struktur, nicht die Phase, und ob er die Phase konjugiert, hängt
  daran, ob man den Zeitumkehr-Spiegel dazunimmt. „Quarks sind das Spiegelbild der Leptonen“ als Annahme wäre eine neue Setzung an der
  Stelle von S1, keine Herleitung.
- **Kein Fortschritt:** Quarkmassen und CKM-Winkel folgen nicht. Im Bestand gibt es dafür weiter kein Modell.
- **„Im jeweiligen Frame“:** Der Frame-Tausch J3 vertauscht Leptonen und Quarks nicht. Setzt man ihn mit dem Spiegel zusammen, bleibt die
  Zeit-Einheit fest und nur die Achse 7 wird umgekehrt. Eine Lesart „in M Leptonen, in T Quarks“ trägt die Rechnung nicht.
- **Nachträglich, zählt nicht:** Der Spiegel ohne Zusatz ist bezüglich der Zeit-Einheit antilinear. Das gäbe „Phase der Quarks = konjugierte
  Phase der Leptonen“ und damit das relative Vorzeichen aus H125. Das ist dieselbe Auskunft wie Σ, keine neue.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| R(e_c)·R_a = −R_a·R(e_c) auf H_n für alle farbigen c; Bild 4-dimensional im farbigen Block | **hergeleitet** (exakt) |
| Kein Kandidat mit Produkt +1 unter 96 | **hergeleitet** (im aufgezählten Bereich, blind) |
| Genau drei Bildräume, senkrecht, Summe = farbiger Block | **hergeleitet** (exakt, blind) |
| Muster (−, −, −) ohne Zusatz, (−, +, +) mit C oder J3 | **hergeleitet** (exakt, blind) |
| G·ψ = −⅓·ψ·G (Kern), −ψ·G (Richtungen); Bild ohne Kern | **hergeleitet** (exakt) |
| Die drei Bildräume sind die drei Farben der su(3)_c | **nicht geprüft** |
| „Quarks sind das Spiegelbild der Leptonen“ als Aussage über Zustände | **gesetzt**, falls man es annimmt (neu; nicht übernommen) |
| S1 | **gesetzt** (H125, unverändert) |
| Antilinearer Spiegel gibt das relative CP-Vorzeichen | **nachträglich**, dieselbe Auskunft wie H125 |

## Festschreibung (unverändert)
Register v5.8.0 und die Vorhersage von H125 (sin δ_PMNS < 0, Frist 31.12.2035) bleiben, wie sie sind. Keine Zahl für Quarkmassen oder
CKM-Winkel. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Einordnung in die Bilanz H324 bis H327
H328 fragt etwas anderes als die vier Tests davor (Abbildung zwischen den Blöcken statt Richtung der Zeit) und trägt ebenfalls teilweise.
Gesetzt wurde nichts Neues. Hergeleitet ist die Spiegel-Abbildung mit drei Bildern. Die offene Wahl bei S1 ist nicht gewandert; sie steht
weiter bei der fehlenden Verbindung zwischen der Familienstruktur und einer Mischungsmatrix für Quarks.

## Mögliche nächste Fragen (nicht gerechnet, je eigene Vorab-Notiz)
1. **Sind die drei Bildräume die drei Farben?** Prüfen, ob die su(3)_c aus OP3 (Stabilisator von e₇ in g₂) die drei Räume vertauscht oder
   mischt. Klein und klar umrissen; es entscheidet, ob „Leptonen als vierte Farbe“ im Bestand steht.
2. **Quarks als „Leptonen ohne Kern“:** Welche Ablesung für Massen hätte ein Feld ohne Kernanteil? Das wäre der erste Schritt zu einem
   Quark-Modell und bräuchte Zahlen und ein Kriterium vorab.
3. **Hier anhalten.**

## Nummern
H328, k555, k555b. Nächste freie Nummern: H329, k556 (vor Vergabe gegen `main` und offene Zweige prüfen).
