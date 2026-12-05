# Ergebnis H484 · Die Viertelphase führt das P-Paar exakt in das Kern-Paar über, ist aber keine Symmetrie des Bestands

Datum 05.12.2026. Vorab `Vorab_H484.md` (Commit ea75524, vor der Rechnung, unverändert). Rechnung `k715_viertelphase_paare_h484.py` →
`k715_out.txt` (Python, sympy exakt und numpy, 3 s), Gegenprobe `k715b_gegenprobe.wl` → `k715b_out.txt` (Wolfram, exakt: K1, K3 bis k = 6, K5;
alle gemeinsamen Zahlen gleich; K2 nur in Python). Fundstellen zu K4 in `k715_k4_fundstellen.md`. Hypothese, Kriterium, Vorwissen und Urteil:
Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1 und K3 sind erfüllt, K2 nicht, K4 nur für die Zahlen des Registers. C1 und Z2 sind dieselbe Bedingung („lichtartig für die Form der
Kern-Ebene“ oder gleichwertig „fester Frame-Zustand des Frame-Tauschs“), gelesen mit zwei Einheiten, und die Viertelphase führt die eine
Lesart exakt in die andere über. Sie ist aber keine Symmetrie: Sie erhält weder die Leiter noch G noch das Produkt. Eine Herleitung des einen
Eintrags aus dem anderen ist das nicht.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | V = diag(1, i): V·J_B·V⁻¹ = −i·(κ·J_B), auf der Höhenlinie t ↦ −1/t; V·κ·V⁻¹ = κ; V² = κ. V und J_B erzeugen auf der Höhenlinie die Diedergruppe der Ordnung 8 (t, −t, ±it, ±1/t, ±i/t). (x₀ ± x_e)^k ↦ (x₀ ± i·x_e)^k für k = 1 … 8. V tauscht Wellen- und Laplace-Gleichung, Q_M und Q_E. In der Wand-Algebra: Drehung ↦ i·Schub, Schub ↦ i·Drehung, Dehnung fest; u² bleibt. | erfüllt (nicht blind) |
| K2a | Im Turm (V_C = ½(1 + C) + i·½(1 − C)) bleibt die Leiter S_k nur für k = 1 erhalten. Ab k = 2 liegt das Bild in den Lösungen der Wellengleichung (erste Hälfte minus zweite Hälfte, Rest ≤ 2·10⁻¹⁵), nicht in S_k (Reste 0,16 bis 0,36). | nicht erfüllt (blind) |
| K2b | V·G·V⁻¹ ist auf dem Kern −1,5i·[[0, 1], [1, 0]], also weder +G noch −G (Abstand je 2,12): Aus der Drehung des Kerns wird i mal ein Schub. Die Eigenwerte als Menge bleiben (±1,5i, ±0,5i). Mit der Fortsetzung über κ bleibt G auf den Richtungen exakt, auf dem Kern nicht. | nicht erfüllt (blind) |
| K2c, d | Weder Automorphismus noch Antiautomorphismus des Produkts (Rest 2,0; n = 4: 4 bzw. 6 von 16 Paaren verletzt). V vertauscht mit C und κ, nicht mit J_B, L(e), R(e), G. Im Turm ist V_C·J_B·V_C⁻¹ = −i·C·J_B; die Gleichung mit der vollen Konjugation κ gilt nur auf dem Kern. | nicht erfüllt (blind) |
| K3a | K(t) = (1 + t²)/3 (H471, H379). K = ⅔ genau bei t = ±1 (Q_M = 0). An den Bildern t = ±i ist K = 0 (Q_E = 0). Es gilt K(t) + K(it) = ⅔. | erfüllt |
| K3b | (x₀ ± x_e)^k sind die Zustände größten Gewichts des Schubs (Eigenwert ∓k), (x₀ ± i·x_e)^k die der Drehung (∓ik). Casimir k(k + 2) für beide; Zählsumme β = 0,5494056 für beide Paare. Beide Paare zusammen: β = 0,5977, außerhalb. | erfüllt (blind) |
| K4 | Die zwei Zahlen des Registers folgen in der Spiegel-Lesart allein: β aus „zwei Zustände je Spin, Casimir-Fläche“ (welches Paar, geht nicht ein) und K = ⅔ aus dem 45°-Strahl. In der Lesart mit der Uhr allein nicht (K(±i) = 0). Die Begründungen von C1 im Bestand (größte G-Ladung H363, Spin k/2 unter L(e) H364, harmonische Moden mit S6 und J_B H474) brauchen aber die Uhr G. | nur für die Zahlen erfüllt |
| K5 | N = 2: 0,5494056; K(45°) = ⅔ exakt. | Kontrolle bestanden |

## Was das heißt
1. **Eine Bedingung, zwei Einheiten.** Die Kern-Ebene trägt zwei Formen. Mit der Einheit J_B (Quadrat +1) ist es Q_M = x₀² − x_e², mit der
   Einheit e der Uhr G (Quadrat −1) ist es Q_E = x₀² + x_e². Z2 sagt: Der Kern-Zustand ist lichtartig für Q_M. C1 sagt: Gezählt werden die
   Potenzen der Nullrichtungen von Q_E. Beide Paare sind die Zustände größten Gewichts ihres Erzeugers (Schub bzw. Drehung), und beide sind
   feste Frame-Zustände einer Spiegelung der Höhenlinie (J_B bzw. κ·J_B).
2. **Die Viertelphase ist die Brücke, kein Gesetz.** V ist die Wurzel des Seitentauschs κ und macht aus der Drehung einen Schub mit Faktor i.
   Das ist dieselbe Abbildung wie zwischen D1 und DW in H479 und wie t = it in H317. Der Bestand ist unter ihr nicht invariant: G wird
   verändert, die Leiter verlassen, das Produkt nicht erhalten. Man kann C1 also nicht durch V aus Z2 gewinnen oder umgekehrt.
3. **Die Zahlen merken den Unterschied nicht, die Begründungen schon.** Für β zählt nur „zwei je Spin“ und die Casimir-Fläche; beides gilt
   für das P-Paar genauso. In der Spiegel-Lesart folgten damit beide Zahlen aus einer Fassung: „realisiert sind die Frame-Zustände, die unter
   dem Frame-Tausch fest sind“ (für Grad 1 der Koide-Strahl, für alle Grade das gezählte Paar). Diese Fassung ist gesetzt (strenge Lesart
   von S1 aus H483 und die Spiegel-Lesart D1), und sie lässt S6 und die Ladung von G außen vor, die der Bestand an anderer Stelle braucht.
4. **Beide Paare zugleich gehen nicht.** Vier Zustände je Spin (ab k = 3) geben β = 0,5977. Die Zählung verlangt eine Lesart, nicht beide.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): V führt J_B in κ·J_B, das P-Paar in das Kern-Paar und Q_M in Q_E über; Diedergruppe der Ordnung 8; beide Paare sind
  Zustände größten Gewichts mit derselben Casimir-Fläche und derselben Zählsumme; V ist keine Symmetrie von Leiter, G und Produkt.
- Gesetzt: die Lesart je Größe (Spiegel für Z2, Uhr für C1), C1 und Z2 selbst.
- Nur umbenannt: C1 und Z2 als „lichtartig für die Form der Lesart“.
- Nachträglich: K(t) + K(it) = ⅔; die Zahl für beide Paare zusammen (0,5977); Punkt 3 als mögliche gemeinsame Fassung.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Weder Z2 noch C1 folgt aus dem anderen. Vermerk bei Z2 und S2: gleiche Bedingung
in zwei Lesarten, verbunden durch die Viertelphase, die keine Symmetrie ist. Eine gemeinsame Fassung in der Spiegel-Lesart (Punkt 3) ersetzte
Z2 und C1 durch eine neue Setzung und die Wahl der Lesart; das wäre ein Umbau und keine Herleitung, und er ist Sache des Autors.

## Grenzen
K2 nur numerisch in Python (n = 4, k ≤ 5; n = 8, k ≤ 3), zwei Fortsetzungen von V (über C und über κ). K3 in Wolfram bis k = 6. K4 ist eine
Textprüfung an den genannten Notizen und der Seed-Liste; das Register selbst wurde dafür nicht neu gelesen. Zwei frühe Python-Läufe mit
Programmfehlern und ein Sortierfehler beim Eigenwertvergleich sind behoben; die Ausgabe stammt vom letzten Lauf. Wolfram-Hinweise
`Symbol::undefined2` ohne Folgen. Die Wolfram-Ausgabe ist aus der Werkzeugausgabe in Zeilen übertragen.

## Mögliche nächste Frage (nicht gerechnet)
Lässt sich S6 in der Spiegel-Lesart fassen? Dort hat das P-Paar die Schub-Eigenwerte ∓k (wachsend und abklingend statt positive und negative
Frequenz). Zu prüfen wäre, ob „abklingend zur Wand“ dieselbe Auswahl trifft wie S6 und ob damit die Fassung aus Punkt 3 ohne die Uhr auskommt.
