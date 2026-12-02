# H366 · Welche Kopplung liefert der HC?

**02.12.2026 · Vorab f994055a · k594/k594b · nicht blind.** Für die in H365 gezählten Kugelmoden ist die geprüfte Herleitung widerlegt. Im Kopienfeld gibt es sowohl einen exakten Portabstand eins als auch einen Operator, der die Sektoren austauscht. Ihre Träger und Normierungen bestimmen bisher keinen Laplace- bzw. Dirac-Ausgang auf der Kugel.

## 1. Wo die Eins herkommt

Im Standardfeld von H288 ist G antisymmetrisch. Mit dem Feldkernprojektor C aus H270 gilt −G²=¼I+2C. Wegen C²=C ist (½I+C)²=¼I+2C. Der positive Zweig ist eindeutig. Also ist **|G|=½I+C**. Auf dem zweidimensionalen Kern ergibt sich 3/2, auf seinen 14 komplementären Richtungen 1/2. Der Abstand eins und seine Lage am Kern sind im Feld in der Normierung des Kopienwechsel-Erzeugers festgelegt. Die Feldgleichung liefert zugleich andere spektrale Größen: −G² hat Abstand zwei, der signierte Tiefenerzeuger L₈G hat die Werte 3/2 und −1/2. Die Wahl der Messgröße spielt eine Rolle. [H288](../eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md)

## 2. Was auf der Kugel zusätzlich gebraucht wird

Der skalare Laplace-Eigenwert ist λₖ=k(k+2). Das kubische Dirac-Quadrat im linksinvarianten Spinrahmen ist auf **beiden** Spinpolarisationen (λₖ+1)I. Es enthält keine Portaufspaltung. Als Vergleich kann man die Kugelmoden mit einer Feldfaser ausstatten und den Operator

**λₖ I + b (|G|−½I) = λₖ I + b C**

ansetzen. Er gibt bei b=1 die gewünschte Aufspaltung. Bei b=2 liefert er auf Grad eins 3 und 5, bei b=1 dagegen 3 und 4. Beide Ansätze haben dieselben Projektoren, dieselbe ideale HC-Messung, denselben Feldgenerator und dieselbe Kugelgeometrie. Auch der Gegenport I−C hat als binäre Ablesung dieselbe Liste zweier Zahlen, bei den Feldrängen 2 und 14 aber vertauschte Vielfachheiten. Die Gleichheit der charakteristischen Polynome beim Porttausch gilt für das **symmetrisch dimensionierte Dublett**.

Die Feldidentität legt weder die Addition zum Kugel-Laplace-Operator noch den relativen Faktor b fest. Um die beiden H365-Ablesungen zu erhalten, müsste außerdem der ausgewählte Feldsektor auf die gezählten Moden abgebildet werden. Beide H363-Kernmoden liegen räumlich in derselben Kernebene. Eine Kern/Richtungs-Spaltung ist daher keine Trennung dieser beiden Moden. Auch der geometrische Spinlift aus H365 zeichnet auf beiden denselben Ladungsbetrag aus. H297/r83 unterscheidet den HC-Port auf der x-Achse des Dubletts vom Frame-Port auf der z-Achse. Eine Identifikation der Ports mit Materie- und Dual-Frame wäre eine weitere Annahme. [H365](../dirac_laplace_frames_h365/Ergebnis_H365.md) · [H297](../achse_konvention_h297/Ergebnis_H297_Achse_Konvention.md)

## 3. Wann die Ports einander speisen

| Operation und Träger | Ergebnis |
|---|---|
| Ideale HC-Messung auf dem Dublett, beide Ausgänge summiert | Die Messung löscht die Kohärenz zwischen den Ports. Ein Zustand im Gegenport wechselt mit Wahrscheinlichkeit null. Eine beliebige relative Phase unmittelbar vor dieser Ablesung ändert die Portpopulationen nicht. |
| Dualitätsrotation vor der Messung (v4.9.0-r27.1) | Ein reiner Gegenportzustand wechselt mit Wahrscheinlichkeit sin²α. Bei α=π/6 sind das 25 %. Der Austausch kommt aus dem Rotator. Der Winkel bleibt Eingabe dieses Modells. |
| Signierte Tiefenschritte von H345/H359 im Feld | Bei fester Kern/Richtungs- und Drehsinn-Zerlegung sind die Krausoperatoren diagonal. Die Ausgänge können unterschiedliche Gewichte haben. Summiert bleibt jede Portpopulation erhalten; im reduzierten Drehsinndublett wird die Kohärenz mit sech(2κ) multipliziert. Ein Ausgang des Instruments ist eine Schrittrichtung und kein scharfer Projektor auf den Feldkern. [H359](../hc_gewichte_h359/Ergebnis_H359_HC_Gewichte.md) |

**Nachträglicher Gegencheck am vollen Feldsymbol H270.** Der reine Tiefenschritt lässt einen wichtigen Term weg. Setze A=I−C und B=C Hθ(p) A für das in H270 definierte Dirac-Symbol der Kopienfeldgleichung. Die Clifford-Identität Hθ²=|p|²I und die Kernkompression C Hθ C=p₈ C iL₈ C liefern

**BB† = C Hθ² C − (C Hθ C)² = |p⊥|² C.**

Ein Querimpuls vermittelt damit **einen tatsächlichen Austausch** zwischen dem Kern und einem zweidimensionalen Teil der 14 Richtungen. Bei reinem Tiefenimpuls verschwindet er. Auf dem Gegenraum ist B†B bei p⊥≠0 ein Rang-2-Projektor mal |p⊥|². Der vollständige hermitesche Austauschterm V=B+B† hat V²=BB†+B†B und damit Rang vier. Wer nur den Hin- und Rückweg **am Kern** betrachtet, erhält bei |p⊥|=1 exakt C. Die Wahl des Einheitsimpulses oder die Division durch |p⊥|² normalisiert die Kopplung. Beides stellt keine Beziehung zur Stufe k der Kugel her. Dies ist eine Konsequenz der Modellannahmen von H270 (Feldinvolution, Kopien-Dirac-Symbol), kein neuer OP2-Abschluss. [H270](../op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md)

## Urteil und Prüfungen

Die Teilfrage nach einer gerichteten Portdifferenz im Feld ist positiv beantwortet. Die Teilfrage nach Austausch hängt von der Operation ab. Für das vorab festgelegte Ziel auf der ganzen Kugelleiter fehlt sowohl die gemeinsame Abbildung als auch eine Festlegung von b. Die Alternativen b=1 und b=2 sind Gegenmodelle zur Eindeutigkeit innerhalb des geprüften Ansatzes. Als engste offene Frage bleibt, ob die Feldgleichung selbst den Querimpuls und seine Einheit an einen Grad der Kugel bindet. H356 liefert Wahrscheinlichkeiten für eine faire Kette; diese legen den Faktor b einer additiven Observablen nicht fest. [H356](../zaehlregel_hc_shift_h356/Ergebnis_H356_Zaehlregel_HC_Shift.md)

**Python** prüft die exakten Feldmatrizen in Dimension 16, die sieben diagonalen und 21 gemischten Koeffizienten von BB† sowie die Dublett-Formeln. **Qiskit** simuliert das Messinstrument nach drei Drehwinkeln und drei relativen Phasen. **Wolfram Language** kontrolliert unabhängig Projektoralgebra, Feldquadrat auf repräsentativen Zellen, r27 und die normierten H359-Ausgänge symbolisch. Die Ausgaben stehen bei den Skripten: [Feld](k594_feld_out.txt), [Dublett und Qiskit](k594_ports_out.txt), [Wolfram](k594b_out.txt). Die allgemeine Kontrollformel für BB† folgt oben algebraisch. Ein HDL-Guard ist nicht beteiligt.

**Seed-Bilanz:** 7 Zahlen, 2 Bits, 11 strukturelle Setzungen. S2 und Z1 bleiben gesetzt, OP1 offen. Es wurde kein Parameter an β angepasst.
