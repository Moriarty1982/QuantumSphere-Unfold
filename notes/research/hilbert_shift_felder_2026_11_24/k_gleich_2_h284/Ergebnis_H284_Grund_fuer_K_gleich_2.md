# Ergebnis H284 (k501): Kein Grund im Bestand für K = 2; der Rand der Stabilität gäbe ihn mit einem neuen Prinzip

Stand 29.11.2026. Vorab-Notiz: `Vorab_H284_Grund_fuer_K_gleich_2.md` (Commit f4ab274, vor der Rechnung). Überwiegend **nicht blind**: Die
Algebra von A1, B, C1, D1, D2, E1 und die Vertauschbarkeit in E2 standen vor der Rechnung auf Papier. Blind waren die Zahlen in A, die
Robustheit C2, die endliche Tiefe C3, drei Wände in B und D3 und die Zahl in E2.

## Urteil
**Trägt teilweise** (K2 erfüllt, nur durch Kandidat C1; K1 und K3 nicht erfüllt). Wie erwartet.

Im Bestand bindet nichts die Drehrate K an die Spiegelstärke m. Zwei Kandidaten scheitern (Windungszahl, zwei Routen aus r70), zwei sind
Umformulierungen von u² = 0 (Stationarität, Selbstkonsistenz mit G). Ein Kandidat gibt K = 2m exakt und ohne Feinabstimmung: K = 2m ist der
Rand zwischen exponentiellem und beschränktem Fluss, und die kleinste Verdrehung, die das Wachstum abstellt, liegt genau dort. Das braucht aber
ein neues Prinzip („kleinste Verdrehung“), gilt nur für die unendlich lange Kreis-Wendel und nicht bei der Wandtiefe ½ ln 3.

## Befund

| Kandidat | Ergebnis | Zählt als |
|---|---|---|
| A Windung | Drehwinkel π/2, π, 2π über die Tiefe geben K = 2,860; 5,719; 11,438. Keiner im Fenster. | scheitert |
| B Stationarität | Ein im mitgedrehten Rahmen ruhender Zustand existiert genau bei K = 2m. | Umformulierung |
| C Rand der Stabilität | Minimum der Kosten exakt bei K = 2m, mit Knick, für jedes b/a > 4. Nur für unendliche Tiefe und Kreis-Wendel. | Mechanismus mit neuem Prinzip |
| D Selbstkonsistenz mit G | Fluss linear genau bei gleichem Gewicht beider Wandeinheiten; G legt das Gewicht nicht fest. | Umformulierung |
| E Zwei Routen (r70.2(d)) | In der Darstellung von r70 vertauschen die Routen; kein Null-Element. | scheitert |

**A Windung.**
- K = 2 dreht die Spiegelrichtung über die Tiefe ½ ln 3 um ln 3 rad = 62,95°. ln 3/π = 0,3497 ist kein einfacher Bruch (Kettenbruch
  [0; 2, 1, 6, 8, 6, 3, 1]).
- Floquet-Klasse über eine Ganghöhe: Multiplikatoren −e^{±qT} mit q² = 1 − K²/4 (Laborsystem, Rest 6·10⁻¹⁰). Eine periodische Lösung gibt es
  für kein K mit m > 0. Der Multiplikator −1 tritt genau bei K = 2 auf, als Jordan-Block (Wolfram: Monodromie {{−1 − π, −π}, {π, −1 + π}}).
  Das kennzeichnet K = 2, quantisiert es aber nicht: Es ist wieder der Rand zwischen den beiden Klassen.

**B Stationarität.**
- L(u)² = u², in zwei und in drei Wänden (alle vier Muster mit äußerem Spiegel, Rest ≤ 4·10⁻¹⁵). Ein Kern von L(u) existiert genau bei u² = 0.
- Bei K = 2m ist der Kern das Rechtsideal von f₋ = ½(1 − k), Dimension 2 (drei Wände: Dimension 4 für alle 12 Null-Paare je Muster). Der
  ruhende Zustand ist eine Seite der dritten Einheit k, weder die Spiegelrichtung j noch die Drehachse i.
- „Die Wand trägt einen Zustand mit ihrer eigenen Schraubensymmetrie“ ist also dieselbe Aussage wie „kein Rückweg“ (H277), von der anderen
  Seite gelesen. Ein Grund ist das nicht.

**C Rand der Stabilität.**
- C1 (unendliche Kreis-Wendel). Der Ljapunow-Exponent des Flusses ist λ(K) = Re √(m² − K²/4), aus der Monodromie im Laborsystem bestätigt
  (Rest 8·10⁻¹²). Für K < 2m fällt λ mit unendlicher Steigung auf null, für K ≥ 2m ist λ = 0. Mit Kosten E = a K² + b λ liegt das Minimum
  - für b/a < 4m bei K = 0 (keine Verdrehung),
  - für b/a > 4m exakt bei K = 2m (b/a = 4,1; 5; 10; 100: jeweils 2,000000).
  Der innere stationäre Punkt ist ein Maximum (Wolfram: E dort − E(2m) = b²/(16a) > 0). Andere wachsende Kostenformen (K, K⁴, cosh K − 1)
  geben dasselbe Minimum. Ein Knick-Minimum bleibt unter kleinen Änderungen der Kosten an derselben Stelle. Das ist der Unterschied zu einer
  Feinabstimmung: H276 verlangte Gleichheit auf besser als ein Prozent, hier ist sie für ein offenes Gebiet der Parameter exakt.
- C2 (blind, andere Wendeln). Das Minimum liegt wieder genau am Rand der Stabilität, und die Monodromie ist dort ein Jordan-Block. Der Rand
  selbst hängt aber an der Form:

  | Wendel | Rand K* (Python / Wolfram) | Lesart j/1 bei Tiefe ½ ln 3 |
  |---|---|---|
  | Kreis | 2,000000 / 2,00000 | 0,549306 |
  | elliptisch 1 : 1,1 | 2,098511 / 2,09851 | 0,567445 |
  | elliptisch 1 : 1,5 | 2,468398 / 2,4684 | 0,659972 |
  | Zusatzwelle 0,3 sin Ks | 1,955695 / 1,95569 | 0,577258 |

  „Verhältnis gleich Tiefe“ gilt also nur für die gleichmäßig gedrehte, kreisförmige Wendel. Das Prinzip legt den Rand fest, nicht die Form.
- C3 (blind, endliche Tiefe). Über eine endliche Tiefe p ist ln ‖ψ(p)‖ glatt in K, es gibt keinen Knick. Das Minimum von a K² p + b ln ‖ψ(p)‖
  wandert mit b/a. Für großes b/a landet es bei der ersten Rückkehr K = 2√(1 + (π/p)²):
  - p = ½ ln 3: K = 0 bis b/a = 100, dann 9,96; 11,37; 11,61. Für kein b/a im Fenster.
  - p = 10π: 2,00997 (knapp außerhalb des Fensters [1,99579; 2,00862]).
  - p = 100π: 2,0001 bis 2,0025 (im Fenster, springt zwischen Rückkehr-Stellen).
  Der Mechanismus braucht also viele Ganghöhen. Die Wandtiefe ½ ln 3 ist 0,17 Ganghöhen. K müsste eine Eigenschaft eines langen Stapels sein,
  an dem die Wand zu M nur ein kurzes Stück abliest. Im Bestand steht dazu nichts.

**D Selbstkonsistenz mit G.**
- D1: Für X = a i + b j ist exp(t G_X)·1 = exp(−(3/2) t X), also linear genau bei X² = b² − a² = 0. Bei a = b: 1 − (3/2) t X, Steigung 3/2,
  G_X nilpotent vom Grad 3.
- D2: G_X X = −(3/2) X². Die Wandeinheit ruht unter ihrem eigenen Kopienwechsel genau bei X² = 0. G ist linear in X und legt |a| : |b| nicht fest.
- D3 (blind): In allen vier Drei-Wand-Mustern mit äußerem Spiegel gilt dasselbe für 72 Null-Elemente je Muster (Reste ≤ 6·10⁻¹⁵, Grad 3).
- D4: Feldregel und G zusammen geben u² = m² − g²/4. Mit den Raten des Bestands (m = 1, g = 1) ist u² = ¾ und die Lesart 0,511306. Das ist
  K = 1 aus H280. Null wird es nur bei g = 2m, oder wenn man auch den Spiegel aus G nimmt (Linksgewicht ½ für j wie für i). Letzteres ist
  „beide Wandeinheiten gleich gewichtet“, also die Setzung aus H276 in der Sprache von G.

**E Zwei Routen.**
- E1: In der Wandalgebra antikommutieren i und k, (a i + b k)² = b² − a². Gleich gewichtet wäre das ein Null-Element (H277, nachträglich).
- E2: In der Darstellung von r70 selbst (Felddublett, Dualitätsdrehung und Schub quer zum Feld) **vertauschen** die beiden Routen exakt
  (Wolfram symbolisch für jede Schubrichtung). Ihre Summe hat die Eigenwerte ±i und ±1 ± i, ist also eine Schraube und nicht nilpotent.
  Die Bahn von R ist b_C(s) = cos 2s / cosh 2s. Die Höhe von M wird bei s* = 0,391310 erreicht (blind), weit außerhalb des Fensters für
  β_sym. Die Routen addieren sich in der Höhe (1 − b_C ≈ 4s²), sie heben sich nicht auf.
- Folge: Der Schub aus r70.2(d) ist nicht die Einheit k der Wand. „Der Kompensator unterscheidet die Routen nicht“ liefert kein Null-Element.
  Die offene Spur aus H277 ist damit geschlossen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram in verschiedenen Darstellungen):** Floquet-Multiplikatoren und Jordan-Block bei K = 2m; Kern von
  L(u) genau bei u² = 0; Knick-Minimum am Rand für b > 4am; innerer Punkt als Maximum; G_X·1 und G_X X; u² = m² − g²/4; Vertauschbarkeit der
  Routen in r70 und b_C(s). Numerisch in beiden Werkzeugen: die Ränder in C2, die erste Rückkehr in C3, s*.
- **Gesetzt:** Modell aus H280 (Zwei-Wand-Algebra, gleichmäßig gedrehter Spiegel, Lesart im mitgeführten Rahmen); Tiefe ½ ln 3; die
  Kostenform in C (eine mit K wachsende Kosten der Verdrehung und der Ljapunow-Exponent als Strafe); die Lesart j/1 im mitgedrehten Rahmen für
  die anderen Wendeln in C2.
- **Neues Prinzip, falls man C annimmt:** „Die Wand dreht sich so wenig wie möglich, aber genug, dass der Fluss nicht exponentiell wächst.“
  Die Hälfte davon steht im Bestand (Stabilität, H277 G1: AB ≥ 0). Die andere Hälfte (Kosten der Verdrehung) nicht.
- **Nachträglich (nicht Teil des Urteils):** Stabilität allein verlangt K ≥ 2m. Mit der Tiefe ½ ln 3 heißt das Lesart ≥ 0,549306, also
  m_W ≥ 80,3572 GeV. Das Fenster für K schrumpft von [1,99579; 2,00862] auf [2; 2,00862]. Das Zählpostulat (K = 2,0018) und der Messwert
  liegen auf der erlaubten Seite. Das ist eine einseitige Schranke unter den Setzungen dieses Strangs, kein Test (nicht blind, zwei Seiten).

## Bilanz der Setzungen (Regel aus AGENTS.md, nach mehreren Runden „trägt teilweise“)

| Runde | Urteil | gesetzt | hergeleitet | wohin die offene Wahl wanderte |
|---|---|---|---|---|
| H271 | trägt teilweise | Rapidität von ½ wird als Geschwindigkeit gelesen | ½ ln 3 im 1σ-Fenster (nachträglich) | warum Rapidität = Geschwindigkeit |
| H275 | trägt teilweise | φ⁴-Wand; innerer Feldwert = Lage in der Wand | Wandgleichung = Schubgleichung | warum die Lage linear abgelesen wird |
| H276 | trägt teilweise | Spiegel und Verdrehung gleich stark; Eingabe ½ | u² = 0 ⇒ Verhältnis = Tiefe | warum u² = 0 |
| H277 | widerlegt | – | u² = 0 ⇔ kein Rückweg | was die Seiten unterscheidet |
| H278 | trägt teilweise | G an einer Spiegelwand | Einbahn-Richtungen = Eigenrichtungen von G | Auswahlregel oder Flusstiefe |
| H280 | trägt teilweise | Drehrate K = 2 | gedrehter Spiegel = Verdrehung K/2 | was K an m bindet |
| H281, H282 | teilweise, widerlegt | Einbettung der Sektoren | K = 2 cos 2φ; mit festem Ablesen außerhalb | – |
| H283 | widerlegt | – | Ganghöhe ist keine eigene Länge | – |
| H284 | trägt teilweise | Kosten der Verdrehung; lange Kreis-Wendel | Rand der Stabilität als Knick-Minimum | warum kleinste Verdrehung, warum langer Stapel |

- **Ist das Ziel selbst eine gesetzte Eingabe?** Ja. ½ ln 3 ist nachträglich gefunden (H271, p = 3,5 bis 23 %) und steht neben dem Zählpostulat,
  nicht an seiner Stelle; beide zugleich sind überbestimmt. Die Eingabe ½ der Spiegel-Lesart ist ebenfalls gesetzt und in diesem Strang nie
  begründet worden.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil. „Spiegel gegen Verdrehung“ gibt es nur in der Zwei-Wand-Algebra mit einer
  Spiegelwand. In 𝕊 selbst hat die Wand zu M keine Spiegeleinheit (H278).
- **Wanderung:** Seit H276 ist die offene Wahl dieselbe geblieben und hat nur die Gestalt gewechselt: u² = 0, kein Rückweg, K = 2,
  ruhender Zustand, gleiche Gewichte in G, Rand der Stabilität. Neu in H284 ist nur, dass der Rand der Stabilität die Wahl von einer
  Gleichheit zweier Stärken auf ein Minimalprinzip verlagert, das keine Feinabstimmung braucht.

## Weggabel für den Autor
Der Strang hat drei mögliche Fortsetzungen. Keine ändert das Register.
1. **Hier anhalten** (Empfehlung). Die Lesart ½ ln 3 bleibt benannte Alternative mit zwei Setzungen (u² = 0, Eingabe ½). Zwischen ihr und dem
   Zählpostulat entscheidet eine W-Masse mit 1 bis 2 MeV Unsicherheit (Abstand 4,3 MeV).
2. **Das Minimalprinzip annehmen** („kleinste Verdrehung ohne exponentielles Wachstum“). Dann wäre zu zeigen, dass die Wand zu M Teil eines
   langen, gleichmäßig gedrehten Stapels ist, und woher die Kosten der Verdrehung kommen. Beides steht nicht im Bestand.
3. **Die zweite Setzung angehen** (Eingabe ½ der Spiegel-Lesart). Sie ist älter als K = 2 und ebenso unbegründet.

## Look-elsewhere
Fünf Kandidaten, Liste vorab fest. Kein Parameter wurde auf das Fenster eingestellt. Die Treffer im Fenster bei p = 100π (C3) hängen an b/a und
an der Tiefe; sie sind einstellbar und zählen nicht. C1 gibt K = 2m unabhängig von der Messung; ob das der Wert der Natur ist, sagt es nicht.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H284“).

## Werkzeuge und Grenzen
Python (numpy, scipy, mpmath; `k501_test_h284.py`, `k501_out.txt`): Monodromien im Laborsystem mit DOP853, Minimierung, Drei-Wand-Algebren,
Felddublett aus r70. Wolfram Language exakt in eigener 2×2-Darstellung (`k501b_gegenprobe.wl`, `k501b_out.txt`): Lösung im Laborsystem mit
Nullrest, Jordan-Form, Knick und Maximum symbolisch, G, Vertauschbarkeit und b_C(s) symbolisch, Ränder mit NDSolve. Alle gemeinsamen Zahlen
stimmen auf die gezeigten Stellen überein. Im Wolfram-Lauf wurden drei Zeilen ersetzt und nachgerechnet (Zeitgrenze, ein Abbruch des
Evaluators, ein Indeterminate nach spätem Einsetzen); Einzelheiten und Warnungen in `k501b_out.txt`. Qiskit und HDL-Vergleich nicht
einschlägig. Grenzen: Zwei-Wand-Algebra (drei Wände nur in B und D3); Kostenform in C frei gewählt; vier Wendelformen; C3 mit euklidischer
Norm und Start bei P.

Vergeben: H284, k501. Nächste frei: H285, k502 (vor Vergabe gegen `main` und offene Zweige prüfen).
