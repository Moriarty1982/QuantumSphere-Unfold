# Vorab-Notiz H647: Hält die Expansion unter der Rückwirkung an?

**24.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Hält die Expansion unter Rückwirkung?“ (24.12.2026) nach H646.
Hypothese, Kriterien, Vorwissen und Urteil: Claude Fable 5.2. Rechnung, Gegenprobe, Notizen: kleineres Modell (Subagenten), Python und Wolfram.
Skript `k922_expansion_rueckwirkung.py` → `k922_out.txt`, Gegenprobe `k922b_gegenprobe.wl` → `k922b_out.txt`. Nummern gegen `origin/main` geprüft: H647, k922 frei; kein offener PR.

## Anlass
H646 (k921, v5-r163), Nachtrag Z1 eines Gegenlesers: unter der Rückwirkung läuft J gegen J_∞ > 0, also fällt a in der Ablesung a³ = λJ/t schließlich wie t^(−1/3). „Gegen den Bestand nicht geprüft.“ Frage: Hält die Expansion unter der Rückwirkung an, und wenn nicht, welche Ablesung würde das ändern?

## Vorwissen geprüft
- H516 (`erkundung_flache_frames_sonden_2026_12_06/i3_staub_spannung_h516/`): im Lauf ohne Rückwirkung endet die erste Expansion im Median bei t ≈ 0,8 bis 0,97; „weil J durch die Norm beschränkt ist, gibt es keine späte Spannungs-Phase“. Der exakte de-Sitter-Augenblick des Originals liegt bei t = ½ (H = 2/3).
- Punkt 84 (`rueckwirkung_a3/`): „J bleibt beschränkt (Norm), Expansion bis t → ∞ nicht gezeigt“. Punkt 93 (`lambda_aus_lauf/`): H = (J′/J − 1/t)/3 hängt nicht von λ ab; das Original ist a = t.
- H645, H646: Sperre und Energie-Identität; H646 Z1 wie oben. Keine Stelle misst das Ende der Expansion unter der Rückwirkung oder führt eine andere Ablesung als a³ = λJ/t.
- **Schon aus dem Bestand folgt (nicht neu):** J ≤ ‖C‖N² = ½, also a³ ≤ λ/(2t) → 0, mit und ohne Rückwirkung. Dass a schließlich fällt, ist damit bekannt. Neu wären: die genaue Rate, eine Schranke für die gesamte Expansion, die Einteilung nach der Ablesung und die Zahlen.
- Zurückgestellte Ideen: I3 berührt (jede OP5-Rechnung), hier nicht geprüft.

## Rahmen
Lauf wie H645/H646: i u′ = [M₀ + C·g] u, J = Tr u†Cu, t₀ = ½, ‖M₀‖ = 1, N² = 2, ‖C‖ = ¼. Ablesung verallgemeinert: a³ = λJ/f(t), Kopplung g = 1/a³ = f/(λJ), λ = t₀⁴/J₀ (dann a(t₀) = t₀ für f(t₀) = t₀). Familie f_q(t) = t₀^(1+q)·t^(−q):
- q = −1: f = t, die Ablesung des Bestands a³ = λJ/t.
- q = 0: f fest, a³ ∝ J.
- q = 3: a³ = (J/J₀)·t³. Für eingefrorenes J ≡ J₀ ist das genau das Original (a = t, Kopplung C/t³).
- q = 1 als Zwischenwert.
Ablesung H = ȧ/a = (J′/J + q/t)/3. Die Fälle q ≥ 0 sind neue Setzungen, nicht Bestand.

## Aussage a (von Hand, vor dieser Notiz; nicht blind)
1. **Bestand (f = t):** für alle t ≥ t₀ gilt e^(−8λ)·t₀/t ≤ a³(t)/a³(t₀) ≤ e^(8λ)·t₀/t. Folgen: a(t) < a(t₀) für alle t > t₀·e^(8λ); die gesamte Expansion ist höchstens 8λ/3 e-Falten (sup ln(a/a₀)); auf keinem Abschnitt [t₁, t₂] mit ln(t₂/t₁) > 16λ ist H durchgehend ≥ 0; a³·t → λJ_∞ > 0, also a ∼ t^(−1/3) genau (nicht schneller, nicht langsamer).
2. **Wachsendes f allgemein (f′ ≥ 0):** J bleibt im Band J₀·e^(±8λt₀/f(t₀)) (H646 Punkt 4), also a³·f im festen Band. f → ∞: a → 0. f beschränkt (z. B. fest, q = 0): a bleibt zwischen zwei positiven Konstanten, weder Kollaps noch unbeschränkte Expansion.
3. **Folge:** unbeschränkte Expansion verlangt eine Ablesung mit nicht wachsendem f (in der Familie q > 0). Dafür gilt nur: J > 0 für alle Zeiten (H645), a³ ≤ λ/(2f), und |ln J − ln J₀| ≤ 4λ(2/f(t) − 1/f(t₀)) (aus H646 Punkt 3). Das erzwingt keine Expansion; ob sie eintritt, entscheidet die Rechnung (c).

## Erwartung zu fallendem f (Abschätzung, kein Beweis)
Mit g → 0 nähert sich der Lauf dem freien Lauf unter M₀, dessen J durch null gehen will. Die Sperre greift, wenn die Phasendrehung g ≈ 1 wird, also bei J ≈ f/λ, das heißt a³ ≈ 1. Erwartet: a wächst im Mittel, aber nicht monoton; die Täler von a³ bleiben von der Ordnung 1, die Gipfel wachsen wie t^q.

## Kriterien
Frische Saat 647, Startauswahl wie bisher (Klasse B, e₈, `crit` mit q = −1: H > 0 und ä > 0 bei t₀), alle ausgewählten Starts (Gruppe S), dieselben Starts für alle q, bis t = 64, rtol 10⁻⁹. t_E = erste Nullstelle von H nach t₀.
- **a (Beweis, nicht blind):** Punkte 1 bis 3 ausgeschrieben; zwei unabhängige Gegenleser (Modell-Instanzen) ohne Fehler; Lücken werden geschlossen und genannt.
- **b1 (blind, f = t):** in jedem Lauf endet die erste Expansion vor t = 64 (t_E < 64).
- **b2 (blind, f = t):** a(64) < a(t₀) in mindestens 80 % der Läufe.
- **b3 (blind, f = t):** größte Expansion max ln(a/a₀) im Median unter 1 e-Falte.
- **b4 (Messung ohne Kriterium):** Median von t_E mit Rückwirkung gegen den Lauf ohne Rückwirkung (Kopplung C/t³) auf denselben Starts. „Verlängert“ heißt Verhältnis der Mediane ≥ 1,5. Erwartung: zwischen 1 und 1,5.
- **c1 (blind, q = 1 und q = 3):** a(64) > a(t₀) in mindestens 90 % der Läufe, für beide q.
- **c2 (blind, q = 3):** H wechselt in mindestens 90 % der Läufe mindestens dreimal das Vorzeichen auf (t₀, 64].
- **c3 (blind, q = 3, prüft die Abschätzung):** Median über die Läufe von min a³/a₀³ auf [32, 64] unter 10³, Median von max a³/a₀³ auf [32, 64] über 10⁴.
- q = 0 wird berichtet (Band von a(t)/a₀), ohne Kriterium.

## Urteil (Regel)
- **trägt:** a, b1, b2, b3, c1 und c2 erfüllt. Aussage dann: unter der Ablesung des Bestands hält die Expansion nicht an (bewiesen), sie endet früh (Zahlen); anhaltende Expansion im Mittel gibt es nur mit einer anderen, neu gesetzten Ablesung. c3 wird getrennt berichtet (Abschätzung bestätigt oder nicht).
- **trägt teilweise:** a erfüllt, aber eines von b1, b2, b3, c1, c2 nicht.
- **widerlegt:** a nicht erfüllt.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird nach dem Sinn der Frage entschieden und das offen gesagt.

## Blindheit
Nicht blind: Aussage a ganz; dass a schließlich fällt, folgt schon aus der Norm (Bestand). Blind: alle Zahlen in b und c. Die Schwellen sind von Hand geschätzt, nicht gerechnet.

## Frame und Versatz
- Werkzeug: gewöhnliche Differentialgleichung, Schranken aus H645/H646; die Ablesung H = ȧ/a behandelt a(t) wie einen Friedmann-Hintergrund (Lesart, wie H516). Zeile `kern_pfad_e8` der Frame-Werkzeug-Matrix.
- Rechen-Frame M (Sonden-Lauf), kein Transport, kein Datenvergleich. Invariant: N², Spektren von C und M₀. Übersetzt: nichts.

## Kontrollen
Normerhaltung; rtol 10⁻⁹ gegen 10⁻¹¹ an 10 Läufen je q (gleiche Entscheidungen); Identität H646 Punkt 3 für q = 1 und 3 an t = 1, 4, 16, 64; Saat 646 mit f = t reproduziert „0 Unterschreitungen“.

## Was auch bei „trägt“ nicht folgt
Die Rückwirkung, λ und jede Ablesung bleiben gesetzt. Kein Wert für Λ. Die Fälle q ≥ 0 sind neue Setzungen ohne Grund im Bestand. OP5 bleibt offen.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag kann fallen. Erwartet: Zahl gleich.
