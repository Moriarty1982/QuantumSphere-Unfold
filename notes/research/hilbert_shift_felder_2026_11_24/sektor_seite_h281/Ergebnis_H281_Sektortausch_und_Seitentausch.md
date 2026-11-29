# Ergebnis H281 (k498): Der Sektortausch ist eine Operation der Wand, aber je nach Lesart eine andere; die Zahl trägt nicht

Stand 29.11.2026. Vorab-Notiz: `Vorab_H281_Sektortausch_und_Seitentausch.md` (Commit b816735, vor der Rechnung). Überwiegend **nicht blind**:
Die Algebra der beiden Haupt-Einbettungen und die Größenordnung der Zahlen standen vor der Rechnung auf Papier. Blind waren die Klassifikation
aller 16 Einbettungen, die Zahlen auf sechs Stellen, die Trefferdichte und Teil D.

## Urteil
**Trägt teilweise** (K1 für beide Haupt-Einbettungen erfüllt; K2 für keine; K3 für E1 erfüllt, für E2 nicht).

Legt man die Sektoren auf die Wand, so wird der Sektortausch in jeder der 16 Einbettungen eine einfache Operation der Wandalgebra. Welche, hängt
an der Lesart. Sind die Sektoren die beiden **Seiten**, so ist er genau ein Seitentausch; dann liegt der Datenpunkt aber weit von der Wand ohne
Rückweg. Ist der Im-Sektor die **Verdrehung** und der Re-Sektor der **Spiegel**, so ist der Sektortausch die Spiegelung selbst, und die bekannte
Struktur der Sektoren ist dieselbe Aussage wie „Spiegel und Verdrehung gleich stark“. Dann misst φ den Rückweg. Ob der gemessene Wert in das
Fenster der W-Masse passt, hängt an einer Normierung, die im Bestand nicht festliegt. Nach dem vorab festen Kriterium zählt das nicht.

## Befund
**1. Sektoren als Seiten (E1, ψ = c_Im e₊ + c_Re e₋).**
- S = Ad(k) exakt. Das ist einer der beiden Seitentausche aus H277. Der andere, Ad(i), vertauscht die Sektoren ohne zu konjugieren und führt aus
  der Familie c_Im = i c_Re heraus. In dieser Lesart sind Sektortausch und Seitentausch **dieselbe Symmetrie**.
- Familie: ψ_φ = −e^{−2iφ}(e₋ + n₊), normiert q² = (1 + sin 4φ)/2. Der Fixpunkt des Tauschs, φ = π/8, ist der reine Spiegel (K = 0, Lesart ½).
  Die Wand ohne Rückweg läge bei φ = 3π/8.
- Datenpunkt φ = x: q² = 0,579 (N1) und 0,213 (N2), Lesart der Tiefe ½ ln 3 gleich 0,5194 und 0,5378. Das sind −166σ und −64σ in der W-Masse.
- Bindung: Die Operation, die die Sektoren gegeneinander verdreht (L_i R_j), kommt in Feldregel, G_i und G_j nicht vor. G ändert hier nur das
  Verhältnis der Stärken |c_Im| : |c_Re|. Das ist der Term T3 aus H226, der φ in führender Ordnung nicht bewegt.

**2. Im-Sektor als Verdrehung, Re-Sektor als Spiegel (E2, ψ = c_Im + c_Re j).**
- S = L_j exakt: Der Sektortausch ist die Linksmultiplikation mit der Spiegeleinheit. Kein Seitentausch gibt hier S. In dieser Lesart sind die
  beiden Tausche **nicht** dieselbe Symmetrie; der Sektortausch vertauscht Spiegel und Verdrehung.
- Familie: ψ_φ = −e^{−2iφ}(i + j), und (i + j)² = 0. Die Norm von ψ_φ ist für jedes φ null, auch bei getrennten Winkeln. Die Sektorstruktur
  des Bestands (c_Im = i c_Re bei gleicher Stärke, H170) ist also dieselbe Aussage wie die Setzung „Spiegel und Verdrehung gleich stark“ aus H276.
- φ ist der Rest: skalarer Anteil −sin 2φ, Verdrehung cos 2φ bei Spiegelstärke 1. In der Sprache von H280 ist K = 2 cos 2φ, bei φ = x also
  K = 1,99374 (Fenster [1,99579; 2,00862]). Bei φ = 0 ist u² = 0 exakt.
- Die Lesart hängt nur am Winkel des Im-Sektors (geladene Leptonen), nicht an dem des Re-Sektors.

| Lesart in E2 bei φ = x | q² | β | m_W (GeV) | z | im Korridor |
|---|---|---|---|---|---|
| N1 (Spiegelstärke 1, H276/H280): q² = sin² 2φ | 0,0062524 | 0,548961 | 80,3422 | −2,57 | nein |
| N2 (Hinweg-Rate 1, H277): q² = tan² φ | 0,0015680 | 0,549220 | 80,3534 | −1,15 | ja |
| Vergleich ½ ln 3 (φ = 0) | 0 | 0,549306 | 80,3572 | −0,68 | ja |
| Vergleich Zählpostulat | −0,0018 | 0,5494056 | 80,3615 | −0,13 | ja |

- **K2 nicht erfüllt:** Die beiden Normierungen fallen auf verschiedene Seiten der Korridorgrenze. N1 erlaubt |φ| ≤ 0,03244 (x liegt 22 %
  darüber), N2 erlaubt |φ| ≤ 0,06475. Vorab festgelegt: Das zählt nicht.
- Unabhängig von der Normierung gilt: Der Rest hat das Vorzeichen des Spiegels (q² > 0). Er senkt β unter ½ ln 3 und führt vom Zählpostulat weg
  (das q² = −0,0018 bräuchte). Abstand zum Zählpostulat 4,4·10⁻⁴ bzw. 1,9·10⁻⁴; ein Treffer hätte 10⁻⁶ verlangt.
- **K3 nicht erfüllt:** Der gemeinsame Winkel ist die Linksmultiplikation mit der Verdrehung, der Winkelabstand die Rechtsmultiplikation.
  G_i = −½ L_i − R_i enthält beide: Es dreht φ_Im mit +¾ und φ_Re mit −¼, Verhältnis −3 : 1. Die Daten haben x : x_ν ≈ 1 : 1,1. Aus G wäre
  x_ν = −0,0132 (−26,6σ, Start bei 0) oder 0,510 (+219σ, Start bei π/8). G mit dem Rechtsgewicht treibt die Sektoren auseinander; es bindet sie nicht.
- G_j = −½ S − (Tausch ohne Konjugation): An einer Spiegelwand ist der Sektortausch ein Teil von G selbst.

**3. Klassifikation (Teil A, blind).** In allen 16 Einbettungen ist S eine Operation der Liste: Ad(k) oder Ad(j) für die Projektor-Paare,
L_j, R_j, L_k, R_k für die Paare aus 1 und einer Spiegeleinheit. Es gibt bei φ = x nur sechs verschiedene Lesarten; eine davon (die N2-Lesart der
E2-Klasse) liegt im Korridor.

## Antworten auf die Fragen des Koordinators
- **Dieselbe Symmetrie?** Nur in der Lesart „Sektoren = Seiten“. Dort passt die Zahl nicht, und der Fixpunkt ist der Spiegel, nicht die Wand ohne
  Rückweg. In der Lesart „Im = Verdrehung, Re = Spiegel“ sind es zwei verschiedene Operationen.
- **Was wird aus φ?** In E2 der Rest, um den Spiegel und Verdrehung nicht ganz gleich stark sind: K = 2 cos 2φ, u² = sin² 2φ (N1). In E1 hat φ
  keine einfache Rolle.
- **Folgt die Bindung aus derselben Kopplung?** Nein. In E2 bindet die Linksmultiplikation, und das Rechtsgewicht von G löst die Bindung im
  Verhältnis −3 : 1, gegen die Daten. In E1 kommt der Winkelabstand im Bestand nicht vor; ein Grund für den gemeinsamen Wert folgt daraus nicht.
- **φ und β_sym, Skala?** Kein Zusammenhang erster Ordnung. In zweiter Ordnung verschiebt φ die Lesart ½ ln 3 um −3,5·10⁻⁴ (N1) oder
  −0,9·10⁻⁴ (N2). Eine Skala entsteht nicht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram in verschiedenen Darstellungen):** S als Operation in allen 16 Einbettungen; die Familien und ihre
  Norm 0; q² in beiden Normierungen; Erzeuger des gemeinsamen Winkels und des Winkelabstands; Wirkung von G_i und G_j; die Fenster für φ.
- **Gesetzt:** komplexe Einheit der Sektorkopplung = Verdrehung i der Wand; ψ (das Paar der Kopplungen) als Erzeuger an der Wand zu M gelesen;
  die Wahl der Einbettung; die Normierung (N1 oder N2); Tiefe ½ ln 3; G an einer Wand mit den Gewichten aus H267/H278.
- **Nachträglich (nicht Teil des Urteils, `k498c`):** In E1 treibt G_j beide Sektorwinkel nach demselben Gesetz tan 2φ(t) = e^{−t} tan 2φ(0),
  für t > 0 nach 0, für t < 0 nach π/4. Vom Fixpunkt π/8 aus wäre x bei t = 2,534 erreicht; dabei wüchse |c_Re| : |c_Im| auf 159. Das Verhältnis
  der beiden Tangenten bleibt erhalten, x gegen x_ν erklärt es also nicht. Für t = 2,534 gibt es im Bestand keinen Wert, und die Flussrichtung
  steht nicht fest (wie in H278). Kein Treffer, nur notiert.
- **Berichtigungen:** Der erste Python-Lauf wertete K3 mit einer verkürzten Abfrage aus; ersetzt durch die Projektion auf den Erzeuger des
  Winkelabstands, wie in der Vorab-Notiz formuliert. Das Gesamturteil änderte sich nicht. Im Wolfram-Lauf wurde eine Zeile im Vorzeichen
  berichtigt und nachgerechnet (siehe `k498b_out.txt`).

## Look-elsewhere
Zwei Haupt-Einbettungen mal zwei Normierungen, dazu 14 Kontroll-Einbettungen: 32 Lesarten, sechs verschiedene Werte, einer im Korridor. Jede
Abbildung zweiter Ordnung in φ mit Vorfaktor zwischen −5,5 und +2,7 läge im Korridor (N2 hat den Vorfaktor 1, N1 den Vorfaktor 4). Ein solcher
Treffer wäre billig und von φ = 0 nicht zu unterscheiden. Trennen können das erst eine W-Masse mit etwa halber heutiger Unsicherheit oder ein
Grund für die Normierung.

## Weggabel für den Autor
Die Lesart E2 macht aus zwei Setzungen eine: „Im = i · Re bei gleicher Stärke“ (H170) und „Spiegel und Verdrehung gleich stark“ (H276). Ob man sie
annimmt, ist eine Entscheidung. Sie hat einen Preis: Mit dem gemessenen φ wäre die Wand nicht mehr ganz ohne Rückweg, die Lesart ½ ln 3 bekäme
eine Korrektur nach unten, und es müsste vorab begründet werden, welche Normierung gilt. Das Register ist davon nicht berührt.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. φ bleibt Messzahl. OP1, OP3 und OP4 bleiben offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H281“).
- Offene Fragen: (a) Welche Normierung der Lesart gilt für einen Erzeuger mit u² ≠ 0 (H276 und H277 stimmen nur bei u² = 0 überein)?
  (b) Was unterdrückt in E2 das Rechtsgewicht von G für die Sektoren?

## Werkzeuge und Grenzen
Python (numpy, mpmath, sympy; `k498_test_h281.py`, Nachtrag `k498c_nachtrag.py` mit scipy) für Klassifikation und Zahlen. Wolfram Language exakt
in eigener Darstellung (j = σ_x statt σ_z; `k498b_gegenprobe.wl`). Alle gemeinsamen Zahlen stimmen auf die gezeigten Stellen überein. Qiskit und
HDL-Vergleich nicht einschlägig. Grenzen: Zwei-Wand-Algebra; nur die Kopplung des Terms cos 2δ ist eingebettet, der kubische Term (Periode π/3)
nicht; 16 Einbettungen einer festen Bauart.

Vergeben: H281, k498. Nächste frei: H282, k499 (vor Vergabe gegen `main` und offene Zweige prüfen).
