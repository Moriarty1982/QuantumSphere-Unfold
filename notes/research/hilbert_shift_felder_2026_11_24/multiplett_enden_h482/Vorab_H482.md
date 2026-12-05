# Vorab H482 · Ist im Multiplett Platz für mehr als die zwei Enden?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k713 (Python, sympy/numpy/mpmath), Gegenprobe k713b (Wolfram, exakt). Ordner
`multiplett_enden_h482/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass, Autor 05.12.2026, 22:22 MEZ: „ist da überhaupt genug raum zwischen den bei multiplett zuständen damit darauf mehr als zwei ausgewählt
werden können in den jeweiligen frames?“ Dazu der Hinweis des Koordinators auf die Lesart „masselos, zwei Helizitäten“ aus H355.

**Blindheit: überwiegend nicht blind.** K1 ist Standard-Darstellungstheorie (der Kern eines nilpotenten Erzeugers in einer irreduziblen
Darstellung ist die Höchstgewichtsgerade; ℓ^k ist genau dann harmonisch, wenn ℓ eine Nullform ist) und vor der Rechnung auf Papier klar. Dass
S6 mit J_B alle Stufen ±m paart, folgt aus H474. Dass der Bestand M ein Feld mit u² > 0 zuordnet, steht in H296. Blind sind: die vollständige
Klassifikation in K2 über alle Erzeuger, die Fixpunkte in K4 und die Prüfung der Leiter aus H481 in K3.

## Vorwissen geprüft
- **H355** (`gewicht_zwei_h355/`): Nur „genau zwei Zustände je Spin“ passt; Lesart „zwei Helizitäten eines masselosen Zustands“, nicht hergeleitet.
- **H481** (`seitentausch_frametausch_h481/`): je Spin 2j + 1 richtungsneutrale Moden mit Kern-Ladungen −3j … +3j; die Kern-Moden sind die Enden.
- **H474–H476**: J_B paart jede Ladungsstufe; C1 = „größte Ladung je Grad“ = Seite (1 + J)/2 des lichtartigen Randes, gesetzt.
- **H276–H278, H286, H296** (`null_fluss_h276/`, `stroemungslehre_h286/`, `frames_e_b_h296/`): Wand-Algebra = sl(2,ℝ) der ebenen volumentreuen
  Strömung ψ′ = uψ; i Drehung, j, k Schub/Spiegel, u² = ¼(E² − B²). R und M tragen denselben Zustand mit u² > 0 (zwei Beobachter), P das Nullfeld
  (u² = 0), T das magnetische Gegenstück (u² < 0). „u² = 0 an der Wand zu M“ ist gesetzt (fünfmal umbenannt, H287/H296).
- **H479, H480**: An der Einbahn-Wand ruhen genau die zwei Seiten; der Seitentausch (Konjugation) tauscht sie und links gegen rechts.
- **H364**: Kern-Moden w₀^k tragen Spin k/2 unter su(2) durch L(e). **H98**: Gewicht 2j + 1 verfehlt die Fenster.
- Aus Vorwissen (Lehrbuch, nicht im Repo geprüft): kleine Gruppe SO(3) für zeitartigen, ISO(2) für lichtartigen, SO(2,1) für raumartigen Impuls;
  bei erhaltenem Strom koppeln die Zwischen-Helizitäten eines schnellen massiven Teilchens mit Amplitude ∝ 1/γ je Helizitätsschritt ab.
- Nicht gefunden: eine Prüfung, welche Zustände des Multipletts unter dem Wand-Erzeuger eines Frames ruhen.

## Hypothese
Die k + 1 = 2j + 1 richtungsneutralen Moden vom Grad k bilden die Darstellung Sym^k der Kern-Ebene unter der Wand-Algebra. Ein Zustand „zählt“
für einen Frame, wenn er unter dem Wand-Erzeuger u dieses Frames ruht (ρ_k(u)ψ = 0; die Fassung W′ aus H479 für jeden Spin). Behauptung:
(1) Ist die Wand lichtartig (u² = 0), ruht je Einbahn genau ein Zustand, ein Ende der Leiter; mit beiden Orientierungen (Seitentausch) sind es
genau zwei, für jeden Spin. Für mehr ist kein Platz. (2) Ist u² ≠ 0, ruht kein Ende. (3) Damit wäre C1 samt Gewicht 2 eine Folge von u² = 0.

## Aufbau
Kern-Ebene ℝ² mit Koordinaten (x₀, x_e), w₀ = x₀ + i·x_e. sl(2,ℝ) in der definierenden Darstellung: i ↦ [[0, −1], [1, 0]] (Drehung, erzeugt
die Kern-Ladung), j ↦ diag(1, −1), k ↦ [[0, 1], [1, 0]]; u = a·i + b·j + c·k, u² = (−a² + b² + c²)·1. ρ_k = Wirkung auf den homogenen
Polynomen vom Grad k in (x₀, x_e) (Dimension k + 1), k = 1 … 8.
- **K1 (ruhende Zustände, nicht blind):** dim ker ρ_k(u) und Basis für u = j + i und u = j − i (zwei reelle Einbahnen), u = j, u = k (Spiegel),
  u = i (Drehung), u = k ± i·j·… genauer die komplexen Nilpotenten N± = k ± √(−1)·j (Leiteroperatoren zur Drehung). Erwartet: nilpotent → 1
  (die k-te Potenz der Nullform, reell (x₀ ∓ x_e)^k bzw. komplex w₀^k, conj(w₀)^k); u² ≠ 0 → 1 bei geradem k (Gewicht 0), sonst 0.
- **K2 (Klassifikation, blind):** Für allgemeines komplexes u = a·i + b·j + c·k: dim ker ρ_k(u) als Funktion von u² und k (symbolisch k ≤ 6,
  dazu 200 Zufallsproben je k ≤ 8). **Erfüllt**, wenn für jedes k ≥ 1 gilt: u² = 0 ⇒ ker ist genau eine Gerade, aufgespannt von einer k-ten
  Potenz einer Linearform; u² ≠ 0 ⇒ ker enthält keine k-te Potenz einer Linearform und hat Dimension 0 (k ungerade) oder 1 (k gerade).
  Zusatz: Welche ruhenden Zustände sind harmonisch (Δ in der Kern-Ebene)? Erwartet nur w₀^k und conj(w₀)^k.
- **K3 (Anschluss an H481, blind):** n = 4 (k ≤ 5) und n = 8 (k ≤ 3): Die harmonische Fortsetzung P_h (Polynom in x₀, x_e ↦ einzige Mode in
  S_k mit demselben Anteil ohne Richtungen) ist eine Bijektion von Sym^k der Kern-Ebene auf S_k, vertauscht mit der Kern-Drehung, und bildet
  w₀^a·conj(w₀)^b auf die Stufe q_K = 3(b − a)/2 ab. **Erfüllt**, wenn Bijektion und Ladungen stimmen (Reste < 10⁻⁹).
- **K4 (S6 mit J_B, nicht blind):** Positive Frequenz wählt die Stufen eines Vorzeichens, J_B gibt die Partner. Zahl der so gezählten Moden je
  k (erwartet 2j + 1 oder 2j, nicht 2) und β dieser Zählungen. **Erfüllt**, wenn die Zahl für alle k gleich 2 ist.
- **K5 (Frames):** (a) Vorzeichen von u² je Frame nach H296 (R, M: > 0; P: 0; T: < 0) und daraus die ruhenden Zustände je Frame nach K2.
  (b) Modell „Abkopplung“ (Vorwissen, gesetzt): Zustand m im Frame mit Geschwindigkeit β zählt mit Gewicht (1 − β²)^(p·(j − |m|)), p = 1
  und p = 2; N_β(j) = Σ_m Gewicht; Zählung Σ_j N_β(j)·x^(Casimir) = 1 mit T wie im Register gibt β_out = F_p(β). Fixpunkte β = F_p(β) und Wert
  F_p(0,5494056). **Erfüllt**, wenn ein Fixpunkt im Fenster [0,549074; 0,549784] liegt oder der Bestand M einen nilpotenten Erzeuger zuordnet.
- **K6 (Kontrolle):** N = 2: β = 0,5494056; N = 2j + 1: β = 0,6044682 (|Δ| < 10⁻⁶).

## Urteil, vorab festgelegt
- **trägt:** K2 und K3 erfüllt, und K5 erfüllt (der Bestand gibt M eine lichtartige Wand, oder die Abkopplung schließt im Fenster). Dann folgt
  Gewicht 2 mit C1 ohne neue Setzung.
- **trägt teilweise:** K2 und K3 erfüllt, K5 nicht. Dann gilt exakt „lichtartige Wand ⇒ genau die zwei Enden, kein Platz für mehr“, und C1 ist
  mit der Setzung u² = 0 dieselbe Aussage; u² = 0 für M bleibt gesetzt.
- **widerlegt:** K2 oder K3 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test den Teil C1 von S2 nur bei „trägt“. Bei „trägt teilweise“ bleibt die Zahl gleich;
C1 (Gruppe 2 der Karte aus H478) und u² = 0 (Gruppe 3) wären dann eine Aussage, und mit H479 hinge auch Z2 (Gruppe 1, unter der Spiegel-Lesart)
daran. Ob die Liste deshalb umgeschrieben wird, entscheidet der Autor.

## Grenzen, vorab
Die Wand-Algebra wirkt in der definierenden Darstellung auf der Kern-Ebene (Strömungsbild H286), nicht durch Linksmultiplikation in der
Wand-Algebra wie in H479; dort trägt die Ebene (1, j) zwei Kopien dieser Darstellung. Die Abkopplung in K5(b) ist ein Lehrbuch-Modell und keine
Regel des Bestands. Flacher Raum, Muster mit allen Wänden −1.
