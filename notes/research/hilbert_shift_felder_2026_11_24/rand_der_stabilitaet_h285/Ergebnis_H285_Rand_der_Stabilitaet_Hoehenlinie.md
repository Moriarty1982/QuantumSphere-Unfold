# Ergebnis H285 (k502): Die zwei Routen aus r70 tragen die Wandalgebra auf der Höhenlinie; K = 2 heißt dort „gleich gewichtet“, das Gewicht bleibt gesetzt

Stand 29.11.2026. Vorab-Notiz: `Vorab_H285_Rand_der_Stabilitaet_Hoehenlinie.md` (Commit fc54a17). **Überwiegend nicht blind:** Die Möbius-Wirkung,
die Kommutatoren, das Einfrieren in B3, die Schnittmenge in C3 und das Vorzeichen in D1 standen vor der Rechnung auf Papier. Blind waren die
Fehlerordnung des Wechsels, die Zahlen der Schranken in C2 und die Lesarten der Gewichtsliste D4.

## Urteil
**Trägt teilweise** (wie vorab erwartet). K1 ist erfüllt, K2 und K3 nicht.
- Die beiden Routen aus r70.2(d), Schub quer zum Feld und Dualitätsdrehung, wirken auf der Höhe des Zustands als die zwei Möbius-Gruppen,
  die mit der Dehnung zusammen genau die Wandalgebra aus H276 bis H280 bilden. Der Null-Fluss (u² = 0, K = 2) ist dort der Fluss, in dem
  beide Routen gleich gewichtet sind.
- Die endliche Tiefe ½ ln 3 liefert keine scharfe Bedingung. Aus den vier Frames folgt nur B/A > −0,3018.
- „Kleinste Verdrehung“ und „gleiche Gewichte“ folgen weder aus dem Casimir-Vorzeichen noch aus G noch aus der Zählregel.
- Das Register bleibt beim Zählpostulat, OP1 bleibt offen.

## Bezeichnungen
Höhe h = b_C aus r70 (R bei 1, P bei 0, Gegenpol bei −1). Koordinate t = tan(θ/2) mit h = cos θ = (1 − t²)/(1 + t²). Lage der Frames:
R 0, M β_sym = 0,549406, P 1, T 1/β_sym = 1,820149, Gegenpol ∞. Fluss von R aus: t′ = A + B t² (H277), mit A = 1 nach dem Anschluss aus H275.
Wandtiefe p₀ = ½ ln 3 = 0,549306. Fenster der W-Masse: β in [0,549074; 0,549784], das entspricht B/A in [−0,0042; +0,0086].

## Befund

**A Algebra auf der Höhenlinie (K1, erfüllt).**
- A1: Zu jeder Höhe gibt es einen reinen Vertreter mit b_S = 0 (Meridian) und einen mit verschwindendem Energiefluss (Rand, E parallel B).
  Auf Meridian-Vertretern wirkt der Schub quer zum Feld als t ↦ (t + tanh η)/(1 + t tanh η). Auf Rand-Vertretern wirkt die Dualitätsdrehung
  als t ↦ (t + tan α)/(1 − t tan α). Wolfram: symbolischer Rest 0 für beide. Python an Feldvektoren: Reste 1,3·10⁻¹⁵ und 8,5·10⁻¹².
  Die Schubrichtung n ist so gewählt, dass der Energiefluss des Vertreters nach −n zeigt; die Gegenrichtung senkt t (Vorzeichen von η).
- A2: Die Erzeuger sind V_i = ½(1 + t²)∂ (Drehung) und V_k = ½(1 − t²)∂ (Schub). Mit der Dehnung V_j = t∂ (der Frame-Leiter aus H276) gilt
  [V_i, V_k] = −V_j, [V_j, V_i] = −V_k, [V_j, V_k] = −V_i (symbolisch exakt in beiden Werkzeugen). Die Wandalgebra hat in halben Einheiten
  dieselben Kommutatoren mit umgekehrtem Vorzeichen. X ↦ −V_X ist also ein Isomorphismus: eine Drehung (i) und zwei Spiegel (j, k).
- Die Einbahn-Richtungen aus H277 sind V_i + V_k = ∂ (verschiebt R, fest bleibt nur der Gegenpol) und V_i − V_k = t²∂ (fest bleibt nur R).
  Beide sind Eigenrichtungen der Dehnung, wie n₊ und n₋ unter j.
- A3: t′ = A + B t² hat von R aus die Lösung A tan(√(AB) s)/√(AB) (symbolischer Rest 0), mit A = a + b und B = a − b für die Gewichte a
  (Drehung) und b (Schub). u² = −AB = b² − a². Das ist (a i + b k)² aus H284 E1.

**B Drei Arten, „beide Routen zugleich“ zu nehmen.**
- B1 Feldraum (H284 E2, ein gemeinsamer Fluss): b_C = cos 2s / cosh 2s. Bei s = p₀ ist t = 0,755788. Bestätigt H284.
- B2 Höhenlinie mit Wechsel (N Doppelschritte: Drehung am Rand-Vertreter, Schub am Meridian-Vertreter): Bei gleichen Gewichten ist der
  Grenzwert t = s. Fehler bei s = p₀: −4,1·10⁻³; −4,1·10⁻⁴; −4,1·10⁻⁵; −4,1·10⁻⁶ für N = 10 bis 10⁴ (Ordnung 1/N, blind). M wird bei
  s = β_sym erreicht. Mit der Tiefe p₀ gibt das die Lesart 0,549306, also dieselbe Zahl wie H271 und H276.
  Andere Gewichte folgen der Riccati-Lösung (a = 0,3: 0,528208 gegen 0,528224; a = 0,7: 0,572508 gegen 0,572527 bei N = 2000).
- B3 Fortlaufende Projektion ohne neuen Vertreter: Die Drehung friert ein. Höhe nach Drehung um arctan β: 0,536 (N = 1), 0,951 (10),
  0,995 (100), 0,9995 (1000). Ohne neuen reinen Vertreter am Rand gibt es keine Drehroute auf der Höhe.
- Folge: B2 setzt voraus, dass ein Frame nur seine Höhe ist und nach jedem Schritt wieder ein reiner Zustand derselben Höhe genommen wird.
  Das ist die Lesart von r70 (Frame = Höhe), als Dynamik aber eine Setzung.

**Berichtigung zu H284 E2.** Dort steht: „Der Schub aus r70.2(d) ist nicht die Einheit k der Wand. […] Die offene Spur aus H277 ist damit
geschlossen.“ Das gilt für den Feldraum: Dort vertauschen die Routen, und ihre Summe ist eine Schraube. Auf der Höhenlinie gilt es nicht: Dort
sind Schub und Drehung genau die Einheiten k und i der Wand (A2). Richtig ist: Die Spur aus H277 führt auf die Frage nach dem Gewicht der
Routen; diese Frage ist offen. Die Notiz H284 wird nicht umgeschrieben; diese Berichtigung steht hier und im Wiki.

**C Endliche Tiefe (K2, nicht erfüllt).**
- C1: Für B < 0 hat der Fluss einen festen Punkt bei t* = 1/√(−B) vor dem Gegenpol. Für B = 0 ist nur der Gegenpol fest. Für B > 0 wird der
  Gegenpol in der Tiefe π/(2√B) erreicht und durchlaufen.
- C2: „T ist von R aus erreichbar“ verlangt t* > 1/β_sym, also B/A > −x = −0,301847. Nach oben geben die vier Frames keine Schranke, weil T
  bei endlichem t vor dem Gegenpol liegt. Das Intervall (−0,3018; ∞) enthält das Fenster vollständig: keine Einschränkung.
  Eine Leiter der Länge L, auf der der Gegenpol nicht erreicht wird, verlangt B < (π/2L)². Das schneidet das Fenster erst für L > 16,94
  (30,8 Wandtiefen). Der Fluss des Zählpostulats (B/A = +0,0018) erreicht den Gegenpol bei s = 37,02 (67,4 Wandtiefen).
- C3: Ohne Längenangabe gibt „jede Höhe unterhalb des Gegenpols wird erreicht“ B ≥ 0 und „der Gegenpol wird in keiner endlichen Tiefe
  erreicht“ B ≤ 0, zusammen B = 0. Keine der beiden Aussagen steht im Bestand: r70 nennt vier Frames bei endlichem t, und der Gegenpol ist
  dort der entfernte Teil (r70.2(b)), kein Frame und kein fester Punkt eines Flusses.
- Der Knick aus H284 C1 überträgt sich damit nicht auf die Tiefe ½ ln 3. Er überträgt sich auf die Höhenlinie als Aussage über unendliche
  Tiefe: B = 0 trennt „bleibt vor dem Gegenpol stehen“ von „läuft durch“. Das ist derselbe Rand wie in H284, mit derselben Voraussetzung.

**D „Kleinste Verdrehung“ oder „gleiche Gewichte“ aus Bekanntem (K3, nicht erfüllt).**
- D1 Casimir (k449): S(π + δ) − S(π) = π²δ²/24 − δ⁴/48, S″(π) = π²/12. Mit Fermionen-Vorzeichen ist der Spiegel ein Minimum (Verdrehung
  kostet), mit Bosonen-Vorzeichen ein Maximum (Verdrehung senkt die Energie). Die Statistik je Frame ist OP1 selbst (r24). Dazu wäre die
  Zuordnung α − π ↔ K gesetzt.
- D2 G: H278 gilt weiter (G erhält u², legt Richtung und Tiefe nicht fest). Keine neue Rechnung.
- D3 Zählregel: Die Zählsumme hängt nur an γ_L. Eine Größe für K oder für das Gewicht der Routen enthält sie nicht. Das Zählpostulat liegt bei
  B/A = +0,0018 (Drehung überwiegt leicht).
- D4 Gewichtsliste (vorab fest, Lesart t(p₀)): 1 : 1 gibt 0,549306 (im Fenster); 1 : x 0,580987; x : 1 0,521477; 3 : 1 0,578706;
  1 : 3 0,523253; 1 : 2 0,531602; 2 : 1 0,568495 (alle außerhalb). Nur die Gleichgewichtung liegt im Fenster. Sie ist die Setzung aus H276 in
  neuer Gestalt und zählt nach der Vorab-Notiz nicht als Treffer.
- „Der Kompensator unterscheidet die Routen nicht“ (r70.2(d)) ist eine Aussage über die Auslese. Daraus gleiche Gewichte zu machen ist ein
  Indifferenzprinzip und nach der Typfestlegung vorab gesetzt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram):** Möbius-Wirkung von Schub und Dualitätsdrehung auf der Höhe; Kommutatoren und Isomorphie zur
  Wandalgebra; Einbahn-Richtungen als ∂ und t²∂; Riccati-Lösung; Grenzwert t = s des Wechsels bei gleichen Gewichten; Einfrieren ohne neuen
  Vertreter; Schranke B/A > −x aus der Erreichbarkeit von T; Krümmung der Casimir-Summe am Spiegel.
- **Gesetzt:** „Ein Frame ist eine Höhe“ als Dynamik (neuer reiner Vertreter nach jedem Schritt); gleiche Gewichte der Routen; Anschluss A = 1;
  Tiefe ½ ln 3 (Eingabe ½, wie seit H271).
- **Nachträglich:** Dass die Gleichgewichtung die Lesart ½ ln 3 wiedergibt, ist die bekannte Nähe aus H271 und kein neuer Treffer.
  Die Gleichheit B/A = (1 − x)/(1 + x) = 1/γ_L für die Portgewichte 1 : x ist eine Identität aus x = β².

## Was sich gegenüber H284 ändert
- Die Setzung „K = 2m“ (zwei Stärken an einer Wand sind gleich) wird zu „die zwei Routen aus r70.2(d) zählen gleich“. Beide Routen stehen im
  Bestand; ihr Gewicht steht dort nicht. Die Setzung ist damit an eine vorhandene Aussage angeschlossen, aber nicht begründet.
- Die gekräuselte Wand aus H280 wird für diese Aussage nicht gebraucht. Die Wendel war eine Darstellung der Verdrehung; auf der Höhenlinie
  übernimmt die Dualitätsdrehung diese Rolle.
- Die einseitige Schranke aus H284 (K ≥ 2m) heißt hier B ≥ 0: Die Drehung wiegt mindestens so viel wie der Schub. Das Zählpostulat erfüllt sie.

## Weggabel für den Autor
Keine Fortsetzung ändert das Register.
1. **Hier anhalten** (Empfehlung). Die Lesart ½ ln 3 bleibt benannte Alternative mit zwei Setzungen: Die Routen zählen gleich, und die Eingabe
   ist ½. Zwischen ihr und dem Zählpostulat entscheidet eine W-Masse mit 1 bis 2 MeV Unsicherheit.
2. **Die Gleichgewichtung als Postulat aufnehmen** („der Kompensator unterscheidet die Routen nicht, also zählen sie gleich“), neben
   Frame-Gleichberechtigung und Zählregel. Dann stünden zwei Postulate für dieselbe Zahl nebeneinander, die sich um 0,0001 unterscheiden; das
   wäre eine Entscheidung über das Register.
3. **Die zweite Setzung angehen** (Eingabe ½ der Tiefe). Sie ist älter und ebenso unbegründet. Auf der Höhenlinie heißt sie: Warum liegt M in
   der Tiefe ½ ln 3?

## Look-elsewhere
D4 hat sieben feste Einträge, einer liegt im Fenster, und der zählt vorab nicht. Kein Parameter wurde auf das Fenster eingestellt.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H285“).

## Werkzeuge und Grenzen
Python (numpy, scipy, mpmath, sympy; `k502_test_h285.py`, `k502_out.txt`): Feldvektoren mit eigener Schub- und Drehmatrix, Wechsel-Grenzwert,
Schranken, Liste. Wolfram Language (`k502b_gegenprobe.wl`, `k502b_out.txt`): eigene Vertreter, Möbius-Wirkung, Kommutatoren und Riccati-Lösung
mit symbolischem Nullrest, Wechsel mit 30 Stellen, Casimir-Summe über PolyLog. Alle gemeinsamen Zahlen stimmen auf die gezeigten Stellen
überein. Eine Abweichung in der vierten Stelle: Tiefe des Gegenpols für das Zählpostulat 37,02 (Wolfram mit B/A = 0,0018005: 37,019; Python
mit dem gerundeten 0,0018: 37,024). Warnungen des Wolfram-Laufs stehen in `k502b_out.txt`; keine ändert einen Wert. Qiskit und HDL-Vergleich
nicht einschlägig. Grenzen: nur die Höhenlinie (eine Koordinate), nur reine Vertreter; die Wahl der Vertreter (Meridian für den Schub, Rand
für die Drehung) ist die einzige, bei der die jeweilige Abbildung die Vertreterklasse erhält; andere Vertreter sind nicht untersucht.

Vergeben: H285, k502. Nächste frei: H286, k503 (vor Vergabe gegen `main` und offene Zweige prüfen).
