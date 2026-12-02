# H365 · Welche Moden zählt der Dirac-Operator?

**02.12.2026. Urteil nach Vorab-Notiz 3828584f: Für die geprüfte Herleitung aus dem Bestand widerlegt.** Auf der runden Einheitssphäre S³ gibt der kubische Dirac-Operator die glatte Fläche exakt. Die Auswahl nach größter Ladung behält beide räumlichen Kernmoden aus H363 und bindet an jede eine eigene Spinpolarisation. Die Identifikation dieses geometrischen Operators mit einem Operator der Feldgleichung fehlt. Der geforderte Tausch der beiden Quadrate scheitert bereits an ihren Eigenwerten.

## A · Operatoren

Auf S³ = SU(2) trägt der skalare Grad k links und rechts Spin j = k/2. Im linksinvarianten Spinrahmen koppeln die Pauli-Matrizen σ des Faserspins an den rechten Drehimpuls. In Einheiten des Sphärenradius 1 und bei positivem Vorzeichen auf dem oberen Zweig sei A = 2σ·J_R und D_a = A + a. Addition der Drehimpulse j und ½ ergibt für A die Eigenwerte k und −k−2. Der linke Spin liefert die zusätzliche Vielfachheit k+1. Damit gilt für jeden Grad:

| Gesamtspin rechts | Eigenwert von D_a | Vielfachheit |
|---|---:|---:|
| j+½ | k+a | (k+1)(k+2) |
| j−½ (k≥1) | −k−2+a | k(k+1) |

Aus beiden Eigenwerten folgt A²+2A = k(k+2)I. Für den komponentenweisen skalaren Laplace-Operator in diesem Rahmen gilt daher D_a² = −Δ + a²I + 2(a−1)A. Die drei Verbindungen geben a=0 (flach), a=3/2 (Levi-Civita) und a=1 (kubisch). Nur a=1 liefert auf beiden Zweigen D_a² = −Δ+1. Damit ist der geometrische Betrag k+1, in Flächeneinheiten (k+1)/2. Die S³-Familie und ihre Konventionen sind auch unabhängig beschrieben. [Lai und Teh](https://arxiv.org/abs/1207.5038)

**Reichweite von H288.** Dort ist C in −G² = 2C+¼ ein Projektor. Der Vergleich j(j+1)=2C hat nur j=0 und j=1. Auf den skalaren Kernmoden der gesamten H363-Leiter hat der induzierte Betrag von G den Wert 3k/2, beim geometrischen Spinlift 3k/2+1. Keiner dieser Ausdrücke ist proportional zu k+1 für alle k≥1. H327 zeigt die Kovarianz der Feldoperatoren D_θ unter dem Fluss von G. Um daraus D₁ auf S³ zu gewinnen, fehlt eine Abbildung der Feldoperatoren auf das Spinorbündel samt Festlegung des Zusammenhangs. **K1 ist für die Kandidaten des Bestands nicht erfüllt.** Das Urteil gilt für diesen Test. Es schließt andere Konstruktionen aus einer künftigen Feldgleichung nicht aus.

**Vergleich auf S².** Für Monopolladung q (Chern-Zahl 2q) koppelt der Dirac-Operator die chiralen Gewichte q−½ und q+½. Die Leiterkoeffizienten geben D_q²=(j+½)²−q². Bei q=½ gibt es genau eine Nullmode mit j=0. Ab j=1 folgen ±√(j(j+1)) mit je 2j+1 Zuständen. Die neutrale Kontrolle q=0 gibt ±(j+½) ab j=½. Eine Normierung am kleinsten Betrag ist im Monopolfall undefiniert. [Spinorharmonische und Monopol-Nullmoden, Anhang A](https://arxiv.org/pdf/1905.02750)

## B · Auswahl auf Spinoren

Im linksinvarianten Rahmen rotiert der rechte Faktor auch den Faserspin s=±½. In der Orientierung der Kerngewichte ist die Ladung Q = m_L+2(m_R+s). Beide Orbitgewichte liegen zwischen −j und j. Der größte Betrag 3j+1 wird genau zweimal erreicht, wenn alle drei Gewichte dasselbe Vorzeichen und maximalen Betrag haben. Dies sind die beiden gestreckten Zustände im Zweig j+½:

- w₀ᵏ mit Spin ↑ und Ladung +(3j+1),
- seine komplex konjugierte räumliche Mode mit Spin ↓ und Ladung −(3j+1).

**K2 ist im geometrischen Spinlift entschieden.** Beide Orbitalmoden stimmen mit H363 überein. Im Spinorbündel entstehen zwei verschiedene Spinlinien. Ein gemeinsamer fester Spinor für beide würde das Extremum auf einer Seite verfehlen. Die Auswahl erfolgt durch G. Der kubische Dirac-Betrag allein ist auf dem gesamten Grad k konstant und wählt diese zwei Zustände nicht aus.

## C · Zählung

Die Summe verwendet die vorab festgelegte Basis 2 und β=√((γ−1)/(γ+1)). Für jede Auswahl ist c der Betrag dividiert durch ihren kleinsten Betrag. Auf der Punktierungsleiter k≥1 ergeben sich:

| Operator | Zwei Extremale je Grad | Gewicht 2 je verschiedenem Betrag | Volle Vielfachheit |
|---|---:|---:|---:|
| flach | 0,475704 | 0,475704 | 0,706251 |
| kubisch | 0,577350 | 0,577350 | 0,773603 |
| Levi-Civita | 0,604783 | 0,538338 | 0,702426 |

Keine dieser Zählungen trifft das vorab festgelegte Fenster [0,549074; 0,549784]. Beim kubischen Operator mit Gewicht 2 ist c=(k+1)/2. Die geometrische Reihe liefert γ=2 und β=1/√3. Die Kontrolle ohne G, der skalare Operator √(−Δ+1) mit denselben Gewichten, trifft diesen Wert ebenfalls. Auf der gesamten S³ ab k=0 ergibt die kubische Extremalauswahl β=0,475704. Der flache Operator hat dort zwei Nullmoden. Der Hopf-Wert verlangt also sowohl den gewählten Träger als auch das Gewicht. Alle Werte einschließlich der Zweigdiagnosen stehen in [der Python-Ausgabe](k593_zaehlung_out.txt).

## D · Frame-Tausch und Kontrolle an T

H297 und r83 geben J_B auf dem Frame-Dublett an. Eine Abbildung auf Spinor- und Skalarmoden ist dort nicht definiert. Für den kubischen Kandidaten lässt sich der verlangte Transport schon vorher ausschließen. Für k≥1 liegt k(k+2) strikt zwischen k² und (k+1)². Daher trifft kein skalarer Eigenwert auf der Punktierungsleiter irgendein kubisches Quadrat, selbst bei Umordnung der Grade. Nach getrennter Normierung an k=1 stimmen die Grundwerte überein, aber die zweiten Werte sind 8/3 und 9/4. Die Differenz auf gleichem Grad ist allgemein (k−1)(k+3)/12. Konjugation durch einen invertierbaren linearen oder antilinearen Tausch erhält reelle Eigenwerte. Ein bloßer Tausch der Frame-Bezeichnungen kann die beiden Spektren deshalb nicht ineinander überführen. Ob ein bestimmter Lift mit einem einzelnen Operator kommutiert, erfordert dessen Definition. **K3 ist nicht erfüllt.**

Auf k≥1 existiert ein niedrigster Extremalgrad mit zwei Zuständen, ebenso bei der skalaren Kontrolle. Jeder höhere Grad trägt wieder zwei. Der Dirac-Operator liefert keine Vorschrift, die im Dual-Frame ausschließlich den niedrigsten Grad zählt. Auf der ganzen S³ sitzt der kubische Grundbetrag bei k=0, auf der S² mit q=½ hat die einzelne Nullmode j=0. **Kontrolle (b) fällt.** Der Lichtpunkt trägt in r67 keine eigene Zählung.

## Bilanz

Teil A und die glatte Referenzzählung waren vorbekannt bzw. als nicht blind benannt. Neu ausgewertet wurden die Spinpolarisationen, die Kandidatenzählungen und die T-Kontrolle. Die nach der Rechnung formulierte explizite Spektralschranke in Teil D erklärt den Ausgang des vorab vorgesehenen Transporttests. Die Bedingung für „trägt teilweise“ verlangt einen Dirac-Operator des Bestands auf der gesamten gezählten Leiter. Der geometrische Vergleich allein erfüllt sie nicht.

**Seed-Liste:** 7 Zahlen, 2 Bits, 11 strukturelle Setzungen. C1 (nur die beiden Extremalen zählen), C2 (Casimir für M) und C3 (nur die tiefste Stufe für T) behalten ihren bisherigen Status. S2 und Z1 bleiben gesetzt, OP1 offen. Der Auslöser I1.3 verweist weiter auf die zurückgestellte String-LQG-Lesart. Der geprüfte Operatorvergleich liefert ihr keine neue Kopplungsregel.

Die drei Python-Skripte prüfen Spektren und Ladungen mit exakten Matrizen (S³ bis k=8), die Zählsummen numerisch und das Transporthindernis mit rationalen Zahlen. Die allgemeinen Aussagen folgen aus den oben angegebenen Gewichten und Eigenwerten. Es wurde keine Quantenschaltung und kein Maschinenablauf postuliert.

Die [Gegenprobe mit Wolfram Language 15.0.1](k593b_gegenprobe.wl) liefert Nullreste für das charakteristische Polynom und das kubische Quadrat, beide Spinpolarisationen auf den Graden 0 bis 5 sowie alle neun Tabellenwerte aus Teil C. Der Kontrollgenerator mit gleich gewichteter linker und rechter Wirkung wählt dieselben zwei Zustände. Die [Kernel-Ausgabe](k593b_out.txt) enthält die einzelnen Prüfungen.
