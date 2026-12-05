# Ergebnis H482 · An einer lichtartigen Wand ruhen genau die zwei Enden des Multipletts; für M bleibt „lichtartig“ gesetzt

Datum 05.12.2026. Vorab `Vorab_H482.md` (Commit eaec8d5, vor der Rechnung, unverändert). Rechnung `k713_multiplett_enden_h482.py` → `k713_out.txt`
(Python, sympy exakt und numpy/mpmath, 64 s), Gegenprobe `k713b_gegenprobe.wl` → `k713b_out.txt` (Wolfram: K1 bis k = 6, K2(a) bis k = 4, K2(c),
Fixpunkte aus K5(b), K6; alle gemeinsamen Zahlen gleich; K2(b), K3, K4 nur in Python). Hypothese, Kriterium, Vorwissen und Urteil: Fable.
Rechnung und Gegenprobe: Sonnet-Subagent.

## Urteil: trägt teilweise
K2 und K3 sind erfüllt, K5 nicht. Es gilt exakt: Ist die Wand lichtartig (u² = 0), ruht je Einbahn genau ein Zustand, und zwar ein Ende der
Leiter; für mehr ist kein Platz. Der Bestand gibt M aber keine lichtartige Wand, und S6 mit J_B wählt die Enden nicht.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | Jeder nilpotente Erzeuger hat in Sym^k (k = 1 … 8) einen eindimensionalen Kern, die k-te Potenz einer Linearform: J ± I → (x₀ ∓ x_e)^k, K ± I → x₀^k bzw. x_e^k, die Leiteroperatoren der Drehung N± → (x₀ ∓ i·x_e)^k = conj(w₀)^k bzw. w₀^k. Für J, K, I (u² ≠ 0) ist der Kern leer bei ungeradem k und sonst der Zustand in der Mitte (Gewicht 0). | erfüllt (nicht blind) |
| K2 | Eigenwerte von ρ_k(u): (k − 2m)·√(u²), m = 0 … k (symbolisch k ≤ 6). u² = 0 ⇒ Kern genau eine Gerade ℓ^k. u² ≠ 0 ⇒ Kern 0 (k ungerade) oder 1 (k gerade), nie eine Potenz einer Linearform. 1600 Zufallsproben, 0 Ausnahmen. Harmonisch sind unter den ruhenden Zuständen nur w₀^k und conj(w₀)^k; (x₀ ∓ x_e)^k erfüllt stattdessen die Wellengleichung der Kern-Ebene. | erfüllt (blind) |
| K3 | Der Anteil ohne Richtungen ist eine Bijektion der Leiter S_k aus H481 auf Sym^k der Kern-Ebene (n = 4: k ≤ 5; n = 8: k ≤ 3), vertauscht mit der Kern-Drehung; w₀^a·conj(w₀)^b liegt auf der Stufe q_K = 3(b − a)/2 (Reste < 10⁻¹³). | erfüllt (blind) |
| K4 | S6 mit J_B zählt je Grad k + 1 Moden (mit der Stufe 0) oder k + 1 bzw. k (ohne): β = 0,6044682 bzw. 0,5879171, beide außerhalb. Genau 2 nur bei k = 1. | nicht erfüllt (erwartet) |
| K5a | Nach H296 haben R und M u² > 0, P u² = 0, T u² < 0. Ein Ende ruht also nur am Lichtpunkt P. In R, M, T ruht bei halbzahligem Spin nichts, bei ganzzahligem nur die Mitte. | nicht erfüllt |
| K5b | Abkopplung der Zwischenstufen mit (1 − β²)^(p(j − \|m\|)): F_p fällt monoton von 0,6044682 (β = 0) auf 0,5494056 (β = 1). Fixpunkte β* = 0,5882164 (p = 1) und 0,5770986 (p = 2), außerhalb des Fensters; F_p(0,5494056) = 0,5904 bzw. 0,5795. | nicht erfüllt (blind) |
| K6 | N = 2: 0,5494056; N = 2j + 1: 0,6044682. | Kontrolle bestanden |

## Antwort auf die Frage des Autors
1. **An einer lichtartigen Wand ist kein Platz für mehr als zwei.** Die 2j + 1 Zustände sind die Darstellung Sym^k der Kern-Ebene. Ein
   lichtartiger Wand-Erzeuger ist dort ein Leiteroperator; er schiebt jeden Zustand eine Stufe weiter und lässt nur das letzte Ende stehen.
   Die zweite Orientierung der Einbahn (der Seitentausch aus H480) lässt das andere Ende stehen. Zusammen genau zwei, für jeden Spin. Das ist
   die Aussage „masselos, zwei Helizitäten“ aus H355, jetzt als Rechnung in der Wand-Algebra.
2. **Die Enden sind die k-ten Potenzen der Nullrichtungen.** Mit der Drehung als Uhr (G) sind das w₀^k und conj(w₀)^k, also genau die
   Kern-Moden von C1, und nur sie sind harmonisch. In der Spiegel-Lesart sind es (x₀ ∓ x_e)^k, die Potenzen der Lichtkegel-Koordinaten bei
   ±45° (die Koide-Strahlen aus H479). In beiden Lesarten sind es zwei, weil eine Ebene zwei Nullrichtungen hat.
3. **In den Frames selbst wäre Platz.** Nach H296 ist nur das Feld des Lichtpunkts P ein Nullfeld. R und M haben u² > 0, T hat u² < 0;
   dort ruht kein Ende. Zählt M in seinem eigenen Frame, stehen alle 2j + 1 Zustände zur Wahl (β = 0,6045, außerhalb). Auch eine Abkopplung
   der Zwischenstufen mit der Geschwindigkeit von M schließt nicht im Fenster (0,588 bzw. 0,577). Gewicht 2 passt nur, wenn die Zählung an
   der lichtartigen Wand stattfindet, also bei P, das auf der Höhenlinie zwischen M und T liegt.
4. **S6 mit J_B ist nicht dasselbe.** Positive Frequenz nimmt alle Stufen eines Vorzeichens, J_B gibt jeder den Partner. Das zählt das ganze
   Multiplett, nicht die Enden.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): u² = 0 ⇒ je Einbahn ruht genau ℓ^k; u² ≠ 0 ⇒ kein Ende ruht; Leiter aus H481 = Sym^k der Kern-Ebene; unter den
  ruhenden Zuständen sind nur die Kern-Moden harmonisch.
- Gesetzt: Die Zählung von M findet an der lichtartigen Wand statt (u² = 0; dieselbe Setzung wie in H276, H479). Das Abkopplungs-Modell in
  K5(b) ist Lehrbuch-Vorwissen und keine Regel des Bestands.
- Nur umbenannt: C1 („größte Ladung je Grad“, H475) als „ruht an der lichtartigen Wand“. Höchstgewicht und „vom Leiteroperator annulliert“
  sind in jeder Darstellung dasselbe; neu ist nur, dass der Leiteroperator der Wand-Erzeuger mit u² = 0 ist.
- Nachträglich: Jede reelle Richtung der Kern-Ebene ist Ruherichtung irgendeiner Scherung (K ± I geben x₀^k und x_e^k). Die ±45°-Richtungen
  sind dadurch ausgezeichnet, dass ihre Potenzen die Wellengleichung der Spiegel-Lesart lösen. Das war im Vorab nicht als Kriterium gefasst.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Vermerk bei S2: C1 samt Gewicht 2 folgt exakt aus „M zählt die Zustände, die an
einer lichtartigen Wand ruhen“ (beide Orientierungen). Damit ist C1 (Gruppe 2 der Karte aus H478) dieselbe Aussage wie u² = 0 (Gruppe 3), und
über H479 hängt unter der Spiegel-Lesart auch Z2 (Gruppe 1) an ihr. Drei Gruppen der Karte hängen also an einer Setzung, mit dem Vorbehalt, dass
C1 die Drehung als Uhr braucht und Z2 die Spiegel-Lesart (D1 gegen DW, H479). Ob die Liste deshalb umgeschrieben wird (W′ als ein Eintrag statt
C1 und Z2), entscheidet der Autor; gestrichen ist nichts.

## Grenzen
Wand-Algebra in der definierenden Darstellung auf der Kern-Ebene (Strömungsbild H286). K3 nur n = 4 (k ≤ 5) und n = 8 (k ≤ 3). Die Zuordnung
u² je Frame ist aus H296 übernommen, nicht neu gerechnet. Wolfram summiert in K5/K6 bis k = 120 (Zeitlimit des Werkzeugs), Python bis 400; die
Zahlen stimmen auf alle ausgewiesenen Stellen. Wolfram-Warnungen bei FindRoot (Probeschritte in Maschinengenauigkeit) ohne Folgen für die
Werte. Frühere Wolfram-Läufe mit Zeitüberschreitung bzw. Syntaxfehler sind nicht in der Ausgabe.

## Mögliche nächste Frage (nicht gerechnet)
Warum zählt M an der lichtartigen Wand und nicht in seinem eigenen Frame? Im Bestand liegt P auf der Höhenlinie zwischen M und T, und J_B
tauscht M und T über P hinweg. Zu prüfen wäre, ob eine Zählung, die für M und T dieselbe ist (S1), nur an ihrem gemeinsamen Fixpunkt P
definiert werden kann.
