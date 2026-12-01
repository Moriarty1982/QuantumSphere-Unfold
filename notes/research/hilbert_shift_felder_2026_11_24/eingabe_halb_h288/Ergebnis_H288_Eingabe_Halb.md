# Ergebnis H288 (k505): Die Eingabe ½ ist die Spinor-Hälfte des Kopienwechsels; dass sie die Wand zu M festlegt, bleibt gesetzt

**Datum:** 2026-11-29. **Vorab:** `Vorab_H288_Eingabe_Halb.md` (Commit 6d49b0d, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht). Teil A ist **nicht blind** (vor der Rechnung auf Papier gesehen); blind waren
Teil B (Spin-Lift im Turm), Teil C (Zählregeln) und die Auszählung in Teil D. Das Ziel ½ ln 3 ist seit H271 nachträglich. OP1 bleibt offen,
das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k505_test_h288.py` → `k505_out.txt` (Python: numpy, scipy, mpmath 30 Stellen; eigenes Wandprodukt wie k452/k504).
- `k505b_gegenprobe.wl` → `k505b_out.txt` (Wolfram Language, exakt mit rationalen Matrizen und symbolischem ArcTanh[1/2]). Alle gemeinsamen
  Aussagen und Zahlen stimmen. Warnungen (Solve::svars, Infinity::indet, NSum::nsnum) stehen in der Ausgabedatei; sie ändern keinen Wert.
  Die zweidimensionale Textausgabe des Dienstes ist dort einzeilig umgeschrieben.
- `k505c_nachtrag.py` → `k505c_out.txt` (**nachträglich**, nach dem ersten Lauf formuliert): −G² = 2C + ¼ in 24 Mustern; in Wolfram mitgeprüft.
- Wahl der Werkzeuge: Wolfram für die exakten Operator-Identitäten und die Gewichte als rationale Zahlen, Python für die volle Aufzählung
  bis Dimension 32. Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Wandprodukt aus k452 mit Vorzeichen ±1 je Wand; Dimension 32 nur mit vier Mustern; Wolfram in Dimension 16 mit fünf Mustern.
  Die Zählregeln in Teil C sind eine vorab feste Liste, keine Klassifikation.

## Frage
Die Lesart β = ½ ln 3 braucht neben u² = 0 die Eingabe ½ („dieselbe Tiefe hat in der Spiegel-Lesart das Verhältnis ½“). Gibt es im Bestand
eine hergeleitete Größe, die diese ½ ist, und legt der Bestand fest, dass sie zur Wand zu M gehört?

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A Identität | Mit J = L(e₈)⁻¹R(e₈) ist G = −L(e₈)·g, g = ½ + J, und in der Ebene (1, J) gilt **g = (√3/2)·J·exp(p₀J) mit p₀ = artanh ½ = ½ ln 3** (Rest 0, Wolfram symbolisch). Das Verhältnis 1-Anteil : J-Anteil ist ½, die Portgewichte auf C = ½(1 + J) und 1 − C sind 3/2 und −½. | K1 | erfüllt (nicht blind) |
| A Bestand | Dieselbe Zahl in vier Formen: Gewicht ½ von L gegen R im Spin-Lift (H247), Ladungen 3/2 : ½ (H247), Spektralversatz ½ (H270), J = −G² − 5/4 (H274). Der Fixpunkt b = ½ der Schleife L3 (k395) und die glatte Zählregel (γ = 2, k396) geben dieselbe ½ auf einem anderen Weg. | – | zusammengeführt |
| B Turm | Die Verflechtung [G, L(eᵢ)] = L(eᵢ′), [G, L(e)] = 0 erzwingt in **allen 28 nicht assoziativen Mustern** (Dimension 8: 8, Dimension 16: 16, Dimension 32: 4) im Raum span{L(e), R(e)} eindeutig **a = −½, b = −1**. Spektrum: ±3/2 einfach, ±½ (n/2 − 1)-fach; imaginär bei e² = −1, reell bei e² = +1. In Dimension 4 (assoziativ) ist nur a = −½ festgelegt, b ist frei. | K2 | erfüllt; blind |
| B Spiegelwand | Mit äußerem Spiegel (e² = +1) ist die Familie ein Schub (cosh, sinh), G hat die reellen Eigenwerte ∓3/2 und ∓½. Die Übertragung der Gewichte auf die Spiegelwand, die H278 **gesetzt** hatte, ist ab drei Wänden **hergeleitet**. | K2 | erfüllt; blind |
| C Zählregeln | Von 20 Fällen (10 Flächenlisten, Gewicht 1 oder 2) gibt nur die glatte Fläche (k + 1)/2 mit Gewicht 2 genau b = 1/γ = ½. Casimir gibt 0,536279. Der Dirac-Kreis (2n + 1) und die G-Ladungen als Flächen geben nichts in der Nähe. | K3 | nur die glatte Fläche |
| D Trefferdichte | Von 12 Verhältnissen des Bestands liefern 5 unter sechs einfachen Abbildungen eine der Zahlen ½, ⅓, 3 (12 von 72 Paaren). Eine „Quelle für ½“ ist also billig; es zählt nur der Typ. | – | Kontrolle |
| E Anbindung | Die Lage von M auf dem Spiegelfluss kommt im Bestand aus dem Zählpostulat mit Casimir-Fläche: 1/γ_L = 0,536279, Abstand zu ½ 0,0363. Keine Aussage des Bestands sagt, dass die Wand zu M die Rapidität von G trägt. | K3 | nicht erfüllt |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Die ½ ist eine hergeleitete Größe vom verlangten Typ: das Verhältnis der beiden Anteile von g in der Ebene (1, J), wobei J
  die Einheit ist, deren Projektor der Kompensator ist (H270), also nach der Lesart aus H276 die Spiegeleinheit der Wand.
- **K2 erfüllt.** Das Gewicht ½ : 1 ist keine Besonderheit der Sedenionen. Es folgt in jeder nicht assoziativen Stufe und für jedes
  Vorzeichenmuster eindeutig aus der Verflechtung, auch an einer Spiegelwand.
- **K3 nicht erfüllt.** Dass die Wand zu M diese Rapidität trägt, steht nicht im Bestand. Dort liegt M bei 1/γ_L = 0,5363 (Casimir-Fläche).
  Genau ½ gibt nur die glatte Fläche j + ½; sie statt der Casimir-Fläche zu nehmen wäre ein anderes Postulat.
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Die Eingabe ½ hat eine Herkunft in der Feldgleichung.** Sie ist das Gewicht, mit dem der Kopienwechsel von links wirkt, gemessen am
   Gewicht von rechts: G = −½L(e₈) − R(e₈). Das ist die Spinor-Hälfte (S(2π) = −1). Die Tiefe ½ ln 3 ist die Rapidität von G in der Ebene
   (1, J), und 3 : 1 ist das Verhältnis der Ladungen von Kern und Richtungen: e^(2p₀) = (1 + ½)/(1 − ½).
2. **Drei bisher getrennte ½ sind eine.** H275 hatte den Spektralversatz ½ als additiv eingestuft (typgerecht tanh ½, weit außerhalb) und die
   Ladungen 3/2 : ½ als nachträgliche Stufe 3 : 1 notiert. In der Ebene (1, J) ist es dieselbe Zahl, und sie hat dort den Typ eines
   Verhältnisses. H275 wird damit ergänzt, nicht berichtigt.
3. **Das Wörterbuch aus k395 passt genau.** x = (1 − b)/(1 + b) mit b = ½ gibt x = ⅓: Das ist das Verhältnis der Ladungen von G. Mit
   der getauschten Hand gilt −(L(e₈) + ½R(e₈)) = −L(e₈)·J·g, und J·g = 1 + ½J hat die Form des HC-Zustands 1 + b·σ_x aus r70 mit b = ½.
4. **Nachträglich: G ist eine Dirac-Wurzel.** −G² = 2C + ¼ (exakt, 24 Muster und Wolfram). Mit j(j + 1) = 2C ist |G| = j + ½: j = 1 auf dem
   Kern, j = 0 auf den Richtungen. Die glatte Fläche j + ½ und die Casimir-Fläche √(j(j + 1)) unterscheiden sich um dasselbe ¼ = (½)² unter
   der Wurzel. Die Weggabel „glatt oder Casimir“ aus k396 ist also die Weggabel „Dirac-artig (mit Spinor-Hälfte) oder Laplace-artig“.
   Das ist eine Lesart; eine Herleitung, dass die Zählregel die Dirac-artige Fläche nehmen muss, gibt es nicht.
5. **Die zwei Lesarten sind paarweise gebunden.** Glatte Fläche mit der Regel des Bestands gibt β = 1/√3 (+152σ), Casimir-Fläche mit dem
   Null-Fluss gäbe artanh(1/γ_L) = 0,5989 (außerhalb). Im Fenster liegen nur „Casimir + Regel des Bestands“ (0,549406) und „glatt +
   Null-Fluss“ (0,549306). Die Eingabe ½ ist also ohne u² = 0 nicht brauchbar und umgekehrt.
6. **Dimension 4 legt das zweite Gewicht nicht fest.** In der Zwei-Wand-Algebra, in der H276 bis H286 gerechnet haben, vertauscht R mit allen
   L; dort ist nur das Gewicht ½ von L bestimmt. Die 3 : 1 entsteht erst ab drei Wänden. Die Zwei-Wand-Aussage aus H278 (Seiten ∓3/2,
   Einbahn-Richtungen ∓½) bleibt dort eine Wahl, ab drei Wänden ist sie Folge.
7. **Trefferdichte.** Die Zahlen ½, ⅓ und 3 sind im Bestand häufig. Äquidistante Flächen mit Abstand ¼ und Gewicht 1 geben β = 0,54832,
   0,2 % neben β_sym (außerhalb des Fensters) ohne jede Begründung. Als Beleg zählt deshalb nur, dass die Quelle den verlangten Typ hat und
   blind über den Turm trägt, nicht die Zahl selbst.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| g = ½ + J = (√3/2)·J·exp(p₀J), p₀ = ½ ln 3; Portgewichte 3/2 und −½ | **hergeleitet** (Identität, exakt; nicht blind) |
| Gewichte a = −½, b = −1 eindeutig in allen nicht assoziativen Mustern, auch an Spiegelwänden | **hergeleitet** (blind) |
| In Dimension 4 ist b frei | **hergeleitet** (blind) |
| −G² = 2C + ¼, |G| = j + ½ | **nachträglich** gefunden, exakt |
| Kompensator-Einheit = Spiegeleinheit der Wand (J als Spiegeleinheit) | **gesetzt** (Lesart aus H276, unverändert) |
| Die Wand zu M trägt die Rapidität von G (gleichwertig: Zählregel mit Fläche j + ½) | **gesetzt** (neu benannt; ersetzt „Eingabe ½“) |
| u² = 0 an der Wand zu M | **gesetzt** (unverändert, H276 bis H287) |
| ½ ln 3 im Fenster von m_W | **nachträglich** (H271) |

## Bilanz der Setzung (nach der Regel in AGENTS.md)
- **Gesetzt war** (H271 bis H287): „Spiegel-Lesart der Tiefe = ½“, ohne Herkunft.
- **Hergeleitet ist jetzt:** woher die ½ kommt (Spin-Lift) und dass sie über den Turm fest ist.
- **Die offene Wahl ist gewandert** von „warum ½“ zu „warum trägt die Wand zu M den Kopienwechsel“, gleichwertig „warum die Dirac-artige
  Fläche j + ½ statt der Casimir-Fläche“. Das ist die alte offene Frage von OP1 (Grund für die Fläche im Zählpostulat) in neuer Form.
- **Ist das Ziel selbst gesetzt?** Ja, unverändert: ½ ln 3 ist nachträglich und braucht weiter u² = 0.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil: Die Ebene (1, J) ist durch G selbst gegeben (J = −G² − 5/4), nicht
  gewählt. Gewählt bleibt, J als Spiegeleinheit der Wand zu M zu lesen.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register v5.7.0). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart). In der
Sprache dieses Tests: Casimir-Fläche mit der Regel des Bestands gegen Dirac-artige Fläche mit Null-Fluss. Eine m_W-Messung mit 1 bis 2 MeV
Gesamtunsicherheit trennt die beiden.

## Weggabel für den Autor
1. **Hier anhalten** (Empfehlung für diesen Strang). Die Lorentz-Lesart ist jetzt sauber benannt: zwei Setzungen (u² = 0; die Wand zu M trägt
   den Kopienwechsel), die nur gemeinsam ins Fenster führen. Die Entscheidung liegt bei der Messung.
2. **Die Kopplung der beiden Setzungen prüfen.** Punkt 5 zeigt, dass sie paarweise auftreten. Ein Test könnte fragen, ob eine Zählung mit
   der Dirac-artigen Fläche den Null-Fluss erzwingt (oder umgekehrt). Dafür gibt es noch keinen Ansatz im Bestand.
3. **OP1 direkt:** Grund für die Fläche im Zählpostulat (Casimir gegen j + ½) mit dem neuen Befund −G² = 2C + ¼ als Ausgangspunkt.

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Der Kurztext für die Artikel bekommt einen Satz
(`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H288“).

## Vergeben
H288, k505, k505b, k505c. H289 mit k506/k507 gehört dem Parallel-Thread (Leck-Scherung). Nächste freie Nummern: H290, k508 (vor Vergabe gegen
`origin/main` und offene Zweige prüfen).
