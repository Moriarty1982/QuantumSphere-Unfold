# Ergebnis H336 (k563): Das Produkt zweier Quarkfelder ist eine kopienfeste Größe mit der Form von K; der Tausch legt ihre Form fest (reeller Kern, ein freier Winkel), nicht ihren Wert

**Datum:** 2026-12-01. **Vorab:** `Vorab_H336_Kopienfeste_Groesse_Quarks.md` (Commit be3c22f, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 und K4 nicht). **Teilweise nicht blind:** Dass die Tausche auf ψ-festen Formen gleich
wirken, dass a·b im Leptonblock liegt und dass K_q den Drehsinn der Ladung nicht sieht, war auf Papier erwartet. **Blind** waren die Zählung
der Formen, die Lage des Produkts als Rechnung, die geschlossene Form auf tauschfesten Feldern und die Rolle der Ladungsphase. OP3 und OP4
bleiben offen. Register und Festschreibung H333 unverändert; es entsteht keine Vorhersage für Quarks.

## Werkzeuge und Prüfungen
- `k563_test_h336.py` → `k563_out.txt` (Python: numpy, scipy; Definitionen wie k562; Q_* aus dem OP3-Modul). Keine Warnungen.
- **Erster Lauf fehlerhaft, aufbewahrt:** `k563_out_lauf1_fehlerhaft.txt`. Teil C zählte verschiedene Werte auf einem Gitter in
  7,5°-Schritten; weil K_q nur an der Winkeldifferenz hängt, sah das wie eine endliche Wertemenge aus, und K3 wurde fälschlich „erfüllt“
  gemeldet. Berichtigt mit Zufallswinkeln und der geschlossenen Form. Teil A und B waren nicht betroffen. Die Kriterien sind unverändert.
- `k563b_gegenprobe.wl` → `k563b_out.txt` (Wolfram Language, exakt; Teil B und C symbolisch in den Feldkomponenten bzw. in zwei Winkeln). Ein
  Lauf, keine Meldungen. Alle gemeinsamen Aussagen stimmen; Vorzeichen, die an der Basiswahl hängen, sind in der Ausgabedatei vermerkt.
- Wahl der Werkzeuge: Wolfram für die symbolischen Identitäten, Python für Zählung und Stichproben. Qiskit und HDL-Vergleich nicht einschlägig.
- **Grenzen:** nur das Sedenionen-Produkt als quadratische Bildung; nur reelle Felder aus einem oder zwei Bildräumen; die Ablesung K_q ist eine
  Setzung der Vorab-Notiz. D_θ ohne Massenterm und ohne Kopplung.

## Antwort auf die Frage
**Ja, es gibt eine kopienfeste Größe mit der Form von K, und der Tausch sagt etwas über sie, aber keine Zahl.** Das Produkt zweier Felder
desselben Quark-Bilds liegt ganz im Leptonblock und hat einen Kern. Der Kopienwechsel lässt diesen Kern fest. Für zwei tauschfeste Felder
ist das Produkt exakt

> **a·b = −cos χ + sin χ·d**, mit d einer festen Richtung in der Ebene (e₇, e₁₅) und **ohne e₈-Anteil**,

also ein Feld von genau der Bauart der Leptonen mit **reellem Kern**. Daraus folgt **K_q = ⅓ + tan²χ / 6**. Der Winkel χ ist der Winkel
zwischen a und b; er ist zugleich ihre **relative Ladungsphase** (b = exp(χ·J_c)·a, J_c die komplexe Struktur der Ladung). Der Tausch lässt
χ frei.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Farbiger Block: kein ψ-fester Vektor (Leptonblock: 2, der Kern). ψ-feste quadratische Formen: 36 im ganzen Block, 4 je Bildraum. Alle fünf Tausche und J3 wirken auf ihnen gleich, nämlich wie C allein; Zerlegung gerade/ungerade 21/15 bzw. 3/1. | K1 | **erfüllt** (Gleichheit erwartet, Zählung blind) |
| B | a·b für a, b aus demselben V_c: farbiger Anteil exakt null, Re(a·b) = −⟨a, b⟩, \|a·b\| = \|a\|·\|b\|. Kern (1, e₈) des Produkts ist ψ-fest, K_q(ψa, ψb) = K_q(a, b). Für a ∈ V_c, b ∈ V_c′ liegt a·b ganz im dritten Bildraum. | K2 | **erfüllt** (Lage erwartet, Rechnung blind) |
| C | Tauschfeste a, b (für jeden der fünf Tausche, jeden Bildraum): a·b = −cos χ + sin χ·d, e₈-Anteil exakt null. Die Richtung d hängt am Tausch (Achsen 90°, 150°, 30°; je 45° neben der festen Lepton-Richtung desselben Tauschs). **K_q = ⅓ + tan²χ/6, χ frei:** Wertemenge [⅓, ∞) für alle Tausche gleich. | K3 | **nicht erfüllt** (blind) |
| C | Ohne Tausch hat a·b zwei freie Größen (Winkel und Aufteilung des Imaginärteils auf e₈ und Richtung; e₈-Anteil bis 0,99). Der Tausch nimmt genau eine weg. | Bericht | blind |
| D | Kontinuum: K_d, K_u liegen darin, ein Treffer wäre keine Aussage; Kontrolle entfällt. K_q ist gerade in χ und symmetrisch in a, b: Der Drehsinn (Up gegen Down) geht nicht ein. | K4 | **nicht erfüllt** |

## Urteil nach den festen Kriterien
- **K1, K2 erfüllt:** Die Produkt-Lesart gibt eine kopienfeste Größe mit der Form von K.
- **K3 nicht erfüllt:** Der Tausch legt keinen Wert fest; es bleibt ein freier Winkel.
- **K4 nicht erfüllt:** keine Zahl, keine Trennung von Up und Down.
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Quark mal Quark ist leptonartig.** Die drei Bildräume und der Leptonblock multiplizieren sich wie die Einheiten der Quaternionen:
   V_c·V_c ⊂ Leptonblock, V_c·V_c′ ⊂ V_c″. Der fehlende Kern der Quarks (H328) entsteht im Produkt zweier Quarkfelder derselben „Farbe“.
   Das ist die kopienfeste Größe, nach der H335 fragte: Sie ist zweiten Grades, wie dort vorhergesagt.
2. **Auf Größen zweiten Grades ist der Tausch eindeutig.** Die Abhängigkeit von der Kopie aus H335 (Achsen 45°, 105°, 165°) betrifft nur die
   Felder selbst. Auf allen 36 ψ-festen Formen wirken sämtliche Tausche gleich. Die Mehrdeutigkeit aus H335 ist damit kein Hindernis mehr.
3. **Der Tausch macht den Kern reell.** Bei den Leptonen hält der Tausch den Kern bei 45° fest (gleich viel 1 und e₈), und K = ⅔ folgt mit
   der Normierung \|z\| = \|p\|. Beim Produkt zweier tauschfester Quarkfelder ist der e₈-Anteil exakt null: Der Kern liegt bei 0°, und
   \|z\|² + \|p\|² = 1 statt \|z\| = \|p\|. An die Stelle des festen Winkels 45° tritt der freie Winkel χ.
4. **χ ist eine Ladungsphase.** Der feste Raum jedes Tauschs ist eine komplexe Gerade der Ladungsstruktur J_c (H335); zwei tauschfeste
   Felder unterscheiden sich nur um eine Ladungsdrehung um χ. **K_q der Quarks ist in dieser Lesart eine Funktion der relativen
   Ladungsphase zweier Felder.** Das ist die erste Stelle im Bestand, an der die Ladung in eine K-artige Größe eingeht, und passt zu H334
   („Up und Down trennt nur die Ladung“). Aber K_q ist gerade in χ, und χ selbst ist frei: Es folgt weder ein Wert noch ein Unterschied
   zwischen Up und Down.
5. **Bericht, kein Befund:** K = ⅔ entspräche tan²χ = 2 (cos²χ = ⅓); die Daten K_d, K_u entsprechen χ = 57,62° und 61,26°; die Brüche
   aus H333 entsprechen tan²χ = 5/2 und 10/3 (cos²χ = 2/7, 3/13). Das ist die Reihe aus H334 in einer weiteren Schreibweise, keine neue
   Auskunft.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Kein ψ-fester Vektor im farbigen Block; 36 (4 je Bild) ψ-feste quadratische Formen; alle Tausche wirken darauf wie C | **hergeleitet** (exakt) |
| V_c·V_c ⊂ Leptonblock, V_c·V_c′ ⊂ V_c″; Re(a·b) = −⟨a, b⟩; Kern des Produkts ψ-fest | **hergeleitet** (exakt, symbolisch) |
| Tauschfeste a, b: a·b = −cos χ + sin χ·d, e₈-Anteil null | **hergeleitet** (exakt, symbolisch, blind) |
| χ = relative Ladungsphase (fester Raum = komplexe Gerade von J_c) | **hergeleitet** (blind) |
| Ablesung K_q = ⅓ + \|Richtung\|²/(6·Re²) am Produkt; „Quarkmassen werden am Produkt zweier Felder abgelesen“ | **gesetzt** (Vorab-Notiz; kein Bestand) |
| „Quarks = Bilder des Leptonblocks als Zustände“; „Quarkfelder sind tauschfest“ | **gesetzt** (Arbeitsannahmen aus H335) |
| χ | **frei**; nicht angepasst, kein Wert gesucht |
| K_d, K_u | **gemessene Eingabe** |

## Bilanz der Setzungen H335 und H336 (zwei Tests in Folge „trägt teilweise“)

| Schritt | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H335 | Bilder als Zustände; übertragene Ablesung (verworfen) | Tausch exakt, aber ohne kopienfesten Anteil; sieht die Ladung nicht | Welche kopienfeste Größe ersetzt K? |
| H336 | Ablesung am Produkt zweier Felder; Felder tauschfest | Produkt ist leptonartig, Kern reell, K_q = ⅓ + tan²χ/6 | **Ein freier Winkel χ je Sektor (relative Ladungsphase)** |

- **Zählung:** Vorher zwei gemessene Zahlen (K_d, K_u), jetzt zwei freie Winkel (χ_d, χ_u). Die Zahl der offenen Größen ist gleich
  geblieben; gewonnen ist ihre Deutung (Ladungsphase) und die Struktur darum.
- **Ist das Ziel selbst gesetzt?** K_d, K_u sind gemessen. Gesetzt ist aber, dass sie an einem Produkt **zweier** Felder abzulesen sind.
  Der Bestand kennt je Sektor ein Feld. Woher das zweite Feld kommt, ist offen (dasselbe Feld an einem anderen Ort oder zu anderer Zeit,
  das konjugierte Feld, ein Feld des anderen Ladungszustands).
- **Entsteht die Frage nur in der gewählten Zerlegung?** Teilweise. Die Frage nach χ entsteht erst durch die Produkt-Lesart. Unabhängig
  davon bleibt: Der Tausch allein legt für Quarks keine Zahl fest (H335 und H336 aus zwei Richtungen).
- **Stillschweigende Weggabel, hier offen vorgelegt:** Ich habe das Sedenionen-Produkt als quadratische Bildung gewählt. Unter den 36
  ψ-festen Formen gäbe es andere (zum Beispiel Formen zwischen verschiedenen Bildräumen); geprüft ist nur diese eine.

## Weggabel für den Autor
1. **Das zweite Feld festlegen (Empfehlung, falls weiter).** Prüfen, ob die Feldgleichung D_θ zwischen zwei Lösungen im selben Bildraum
   eine feste relative Ladungsphase erzwingt, etwa zwischen einer Lösung und ihrem Bild unter dem Fluss von G (H327: Raten ½ im farbigen
   Block). Das wäre die erste Stelle, an der χ aus der Gleichung käme. Klar umrissen: χ als Funktion von θ bzw. der Tiefe, Kriterium vorab.
2. **Ladungsungeraden Term suchen:** Welche Größe ist ungerade in χ und könnte Up von Down trennen? (Von den 36 Formen sind 15 unter dem
   Tausch ungerade; ob eine davon die Ladung trägt, ist nicht geprüft.)
3. **Hier anhalten.** Struktur gewonnen, keine Zahl; H333 entscheidet sich an m_u/m_d.

## Festschreibung (unverändert)
Register v5.8.0 und die Vermutung aus H333 bleiben, wie sie sind. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Nummern
H336, k563, k563b. Nächste freie Nummern: H337, k564 (vor Vergabe gegen `main` und offene Zweige prüfen).
