# Vorab H483 · Kann eine für M und T gleiche Zählung nur am Lichtpunkt P definiert werden?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k714 (Python, sympy/numpy), Gegenprobe k714b (Wolfram, exakt). Ordner
`fixpunkt_p_h483/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: mögliche nächste Frage aus `multiplett_enden_h482/Ergebnis_H482.md`; der Autor hat sie am 05.12.2026 (23:20 MEZ) auf der Karte des
Koordinators gewählt („Zählung nur bei P testen“).

**Blindheit: teilweise nicht blind.** Dass t ↦ 1/t auf der Höhenlinie nur ±1 fest lässt, ist elementar und steht sinngemäß in H319 (reiner
Schub ist J-gerade, fest sind ±1). K1 und K3(a), (c) sind vor der Rechnung auf Papier klar. Blind sind K2 (ob J_B und der Seitentausch κ im
Turm auf der Leiter S_k wirklich als t ↦ 1/t und t ↦ −t wirken), K3(b), K4 und die Zahlen in K5.

## Vorwissen geprüft
- **H285** (`rand_der_stabilitaet_h285/`): Höhenlinie t = tan(θ/2), R 0, M β_sym, P 1, T 1/β_sym, Gegenpol ∞; Erzeuger V_i = ½(1 + t²)∂
  (Drehung), V_k = ½(1 − t²)∂ (Schub), V_j = t∂ (Dehnung) tragen die Wand-Algebra; Einbahnen V_i ± V_k = ∂ bzw. t²∂.
- **H296, H297** (`frames_e_b_h296/`, `achse_konvention_h297/`): t = |B|/|E|; J_B (E ↔ B) tauscht M und T, lässt P fest, führt R in den Gegenpol.
- **H319, H320** (`beta_grenzfaelle_h319/`, `j_ungerader_fluss_h320/`): Unter dem Frame-Tausch J ist der Schub gerade, Drehung und Dehnung
  ungerade; reiner Schub hat die festen Punkte ±1; jeder J-ungerade Fluss hat ein Paar (t*, 1/t*). Der Tiefen-Erzeuger der Feldgleichung ist
  nicht J-ungerade (H320, widerlegt).
- **H474, H472**: J_B ist linear, J_B w₀^k = i^k conj(w₀)^k, vertauscht m = ±j. **H389**: Klein-Gruppe {1, J_B, X, J_L}.
- **H479–H482**: Seiten e± bei ±45° ruhen an der Einbahn-Wand; Seitentausch κ = Konjugation; H481: „κ-Bild = J_B-Partner“ lässt alle
  2j + 1 richtungsneutralen Moden zu; H482: u² = 0 ⇒ je Einbahn ruht genau ℓ^k, die Leiter S_k ist Sym^k der Kern-Ebene, jede reelle Richtung
  der Kern-Ebene ist Ruherichtung einer Scherung (nachträglich).
- **Seed-Liste S1**: „Frame-Gleichberechtigung (Tausch J)“, Postulat; kein Wortlaut dazu, ob jeder Frame dieselben Zustände zählt oder nur
  gleich viele.
- Nicht gefunden: eine Prüfung, welche Zustände des Multipletts unter dem Frame-Tausch selbst fest sind, und die Gleichsetzung der Höhenlinie
  mit der projektiven Geraden der Kern-Ebene.

## Hypothese
Die Höhenlinie ist die projektive Gerade der Kern-Ebene: t = x_e/x₀, ein Frame ist ein Strahl ℓ_t = x₀·cos φ + x_e·sin φ mit tan φ = t
(R 0°, M 28,79°, P 45°, T 61,21°, Gegenpol 90°). Der Zustand vom Grad k, der zu einem Frame gehört, ist ℓ_t^k (nach H482 der eine Zustand,
der an der Einbahn-Wand mit festem Punkt t ruht). Der Frame-Tausch J_B wirkt als t ↦ 1/t. Behauptung: (1) Ein Frame-Zustand ist genau dann
für M und T derselbe (fest unter J_B), wenn er bei t = ±1 sitzt, also bei P; das sind genau zwei je Spin. (2) Damit folgte „Gewicht 2 an der
lichtartigen Wand“ aus S1. Zu prüfen ist auch, ob diese zwei Zustände die Kern-Moden von C1 sind und ob S1 „fest“ statt „als Paar getauscht“
verlangt.

## Aufbau und Kriterien
Kern-Ebene und Darstellung wie in k713 (i ↦ [[0, −1], [1, 0]], j ↦ diag(1, −1), k ↦ [[0, 1], [1, 0]]; Sym^k, k = 1 … 8).
- **K1 (Wörterbuch, nicht blind):** Die Wirkung auf t = x_e/x₀ ergibt bis auf einen gemeinsamen Faktor die Felder V_i, V_j, V_k aus H285 mit
  deren Kommutatoren; die Einbahnen mit festem Punkt t haben den Kern ℓ_t^k. **Erfüllt**, wenn die symbolischen Reste 0 sind.
- **K2 (J_B und κ im Turm, blind):** n = 4 (k ≤ 5) und n = 8 (k ≤ 3), Bijektion S_k ↔ Sym^k aus k713. **Erfüllt**, wenn J_B auf Sym^k bis auf
  eine Phase je Grad als Tausch x₀ ↔ x_e wirkt (t ↦ 1/t) und κ als x_e ↦ −x_e (t ↦ −t), Reste < 10⁻⁹.
- **K3 (Fixpunkte):** (a) J_B ℓ_t^k ∝ ℓ_t^k genau für t = ±1, für jedes k = 1 … 8 (symbolisch, auch komplexes t). (b) Dimension der
  Eigenräume von J_B auf ganz Sym^k (blind; erwartet etwa die Hälfte, also keine Auswahl ohne die Forderung „Frame-Zustand“). (c) Feste
  Frame-Zustände der drei Involutionen κ, J_B, κ·J_B: erwartet {0, ∞}, {±1}, {±i}. (d) Welche davon sind Eigenzustände der Drehung (Uhr G)
  und welche harmonisch. **Erfüllt**, wenn (a) gilt und die Zahl der festen Frame-Zustände für jedes k genau 2 ist.
- **K4 (sind die P-Zustände die Kern-Moden von C1? blind):** Zerlegung von (x₀ ± x_e)^k nach den Stufen w₀^a·conj(w₀)^b der Drehung.
  **Erfüllt**, wenn (x₀ ± x_e)^k für jedes k auf genau einer Stufe liegt (feste Frequenz, S6 anwendbar) oder der Bestand die Zählung in der
  Spiegel-Lesart ohne die Drehung als Uhr führt (dann mit Fundstelle).
- **K5 (fest oder als Paar getauscht):** (a) S1-symmetrische Auswahlen von Frame-Zuständen: das feste Paar {±1} und die Bahn-Paare {t, 1/t}
  (darunter {M, T} und {+i, −i}); Zahl der Zustände je Spin und β der Zählsumme für jede (erwartet: alle 2, alle 0,5494056, die Zählsumme
  trennt nicht). (b) Die Bahn {R, Gegenpol} als Wand gelesen (Kern des reinen Schubs und der reinen Drehung): Zahl je Spin und β.
  **Erfüllt**, wenn der Bestand eine Aussage enthält, die „derselbe Zustand für M und T“ statt „als Paar getauscht“ verlangt (Fundstelle),
  oder wenn die Bahn-Paare an einer Rechnung scheitern.
- **K6 (Kontrolle):** N = 2: β = 0,5494056; N = 2j + 1: 0,6044682 (|Δ| < 10⁻⁶).

## Urteil, vorab festgelegt
- **trägt:** K1 bis K5 erfüllt. Dann folgt C1 mit Gewicht 2 aus S1 und der Fassung „gezählt wird der Frame-Zustand“.
- **trägt teilweise:** K1 bis K3 erfüllt, K4 oder K5 nicht. Dann gilt exakt „ein Frame-Zustand ist nur bei P für M und T derselbe, und das
  sind zwei je Spin“, aber die zwei sind nicht die Kern-Moden von C1 oder S1 verlangt die feste Fassung nicht.
- **widerlegt:** K2 oder K3 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test den Teil C1 von S2 (Gewicht 2, nur Kern) nur bei „trägt“; bei „trägt teilweise“
bleibt die Zahl gleich.

## Grenzen, vorab
„Frame-Zustand ℓ_t^k“ ist eine Fassung aus H482, keine Regel des Bestands. Die Gleichsetzung der Höhenlinie mit der projektiven Geraden der
Kern-Ebene ist eine Lesart, die K1 und K2 prüfen. Flacher Raum, Muster mit allen Wänden −1, n = 4 und 8.
