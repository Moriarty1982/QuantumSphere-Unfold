# Ergebnis H489 · Die Frequenz-Moden der Uhr G sind Einbahn-Erzeuger; ruhend ist dabei der Kern-Zustand der anderen Frequenz, und der 45°-Strahl folgt nicht

Datum 06.12.2026. Vorab `Vorab_H489.md` (Commit 233aa7b, vor der Rechnung, unverändert). Rechnung `k720_einbahn_s6_h489.py` → `k720_out.txt`
(Python, sympy exakt und numpy, 3 s), Gegenprobe `k720b_gegenprobe.wl` → `k720b_out.txt` (Wolfram, exakt, über den Wolfram-Evaluator: K1,
K2, K3, K5, K6 für n = 8 und n = 16; alle gemeinsamen Aussagen gleich). Fundstellen zu K7 in `k720_k7_fundstellen.md`. Hypothese, Kriterium,
Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1, K2 und K3 sind erfüllt. K5 und K7 fallen so aus, dass nach der Vorab-Regel „trägt teilweise“ gilt: Die Einbahn folgt nur in der
Uhr-Lesart, und S6 ist im Bestand nicht für den Erzeuger einer Wand formuliert. Exakt gilt in 𝕆 ⊗ ℂ und 𝕊 ⊗ ℂ: Eine Richtungs-Mode ist
genau dann eine Einbahn (x² = 0, L_x² = 0, ein ruhender Kern-Zustand), wenn sie eine scharfe Frequenz bezüglich G hat. Mischt sie beide
Frequenzvorzeichen, ruht nichts.

## Befunde (n = 8 | n = 16)
| Teil | Befund | Status |
|---|---|---|
| K1 | Auf den Richtungen ist G = −½R(e), auf dem Kern −(3/2)R(e). N₊ = {x : x(1 + i e) = 0} ist genau der Eigenraum G = −i/2, N₋ der Eigenraum G = +i/2, je Dimension 3 bzw. 7. Für das allgemeine Element gilt x·x = 0 exakt. | erfüllt (teilweise nicht blind) |
| K2 | x = A·a + B·b mit a in N₊, b in N₋: Alle 2×2-Minoren von L_x auf der Kern-Ebene sind Vielfache von AB (ggT 2AB). Rang 1 genau bei A = 0 oder B = 0; 200 Zufallsproben ohne Ausnahme (kleinster Singulärwert ≥ 0,35 bei Norm 1). | erfüllt (blind) |
| K3 | Alle Moden aus N₊ lassen denselben Kern-Zustand 1 + i e ruhen, alle aus N₋ den Zustand 1 − i e; beide sind Eigenvektoren von G (±3i/2). Mode und ruhender Zustand haben entgegengesetztes Frequenzvorzeichen (½ gegen −3/2), mit dem äußeren i und mit I = R(e). Auf der reellen Algebra ist G = −ωI mit ω = ½ (Richtungen) und 3/2 (Kern), nur positive ω. | erfüllt (blind); Vorzeichen entgegengesetzt |
| K4 | L_x² = 0 und R_x² = 0 auf der ganzen Algebra, Rang n/2. N₊·N₊ liegt in N₋ (x·x = 0), N₋·N₋ in N₊, N₊·N₋ im Kern. Gemischte x: voller Rang, L_x² ≠ 0. | Einbahn wie in der Wand-Algebra |
| K5 | V_C(N±) ist reell, und V_C(1 ∓ i e) = 1 ± e (45°-Strahlen). Im gewöhnlichen Produkt gilt (V_C x)(1 ± e) = 0 aber für kein x: alle Singulärwerte √2. | 45°-Strahl folgt nicht |
| K6 | ½ + J_R: 3/2 auf dem ruhenden Kern-Zustand, −½ auf dem getragenen Anteil, Verhältnis −1/3; Σ_{k≥1} 2·3^{−k} = 1. | Kontrolle bestanden |
| K7 | S6 verlangt positive Frequenz bezüglich I = sign(c)·R(e₈) für den Ein-Teilchen-Raum (H343, H404) und wird für die Kern-Moden benutzt (H474). Für Richtungs-Moden als Erzeuger oder für eine Wand steht es nirgends. | nicht erfüllt |
| Wand-Algebra | Einbahn-Erzeuger = Eigenräume ∓½ von G_X, L_v² = 0, in allen vier Mustern. | Kontrolle bestanden |

## Was das heißt
1. **Einbahn = scharfe Frequenz.** In der Algebra des Bestands, komplex gelesen, ist „Einbahn“ keine Zusatzeigenschaft: Jede Richtungs-Mode
   mit einem festen Vorzeichen der Frequenz ist eine, und nur solche. Das gilt in den Oktonionen und in den Sedenionen, und ebenso in der
   Wand-Algebra (dort mit reellen Eigenwerten). Der Fall AB ≠ 0 aus H479 ist die Mischung beider Vorzeichen.
2. **S6 gibt das Vorzeichen, wenn man es auf die Richtungen anwendet.** Lässt man nach S6 nur ein Frequenzvorzeichen zu, sind alle
   zugelassenen Richtungs-Moden Einbahnen mit derselben ruhenden Seite. Die Einbahn wäre dann keine eigene Setzung, sondern S6 für die
   Richtungen. Der Bestand sagt S6 aber nur für Zustände, nicht für Erzeuger einer Wand.
3. **Es ruht der andere Kern-Zustand.** Die Moden mit der zugelassenen Frequenz lassen den Kern-Zustand der entgegengesetzten Frequenz
   ruhen. Der nach S6 zugelassene Kern-Zustand wird in eine Richtung getragen. Die Zählung aus H488 (ruhend 3/2, getragen −½, Faktor 1/3)
   gilt unverändert, nur liest sie den zugelassenen Zustand als den getragenen.
4. **Die Spiegel-Lesart bleibt gesetzt.** Die Viertelphase bildet die Frequenz-Moden auf reelle Richtungen und die ruhenden Zustände auf
   die 45°-Strahlen ab, erhält aber das Produkt nicht. Reell gibt es in 𝕆 und 𝕊 keine Einbahn zum 45°-Strahl (H488). W′ in der Lesart D1
   folgt also nicht; es folgt das Gegenstück in der Uhr-Lesart: w₀ bzw. sein Konjugiertes ruht.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): N± = Eigenräume von G auf den Richtungen; x² = 0 und L_x² = 0 dort; ruhender Kern-Zustand genau bei scharfer
  Frequenz, immer derselbe je Vorzeichen, mit entgegengesetzter Frequenz; V_C(N±) reell und V_C(1 ∓ i e) = 1 ± e, ohne Erhaltung des
  Produkts.
- Gesetzt: S6 auf die Richtungs-Moden als Erzeuger der Wand anzuwenden; die Spiegel-Lesart D1 mit dem 45°-Strahl; das Lesen hinter der
  Wand (H488); die Normierung (H487); β = Tiefe (H276).
- Nur umbenannt: u² = 0 als „der Erzeuger der Wand hat scharfe Frequenz“ (in der Uhr-Lesart).
- Nachträglich: das entgegengesetzte Vorzeichen von Mode und ruhendem Zustand; N₊·N₊ in N₋; das Vorzeichen −1/3 in K6.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag folgt aus den übrigen. Vermerk bei S6 und S2: In der Uhr-Lesart
ist u² = 0 gleichwertig mit „der Erzeuger der Wand ist eine Mode scharfer Frequenz von G“; mit S6 für die Richtungen wäre das keine eigene
Setzung. Ob S6 so weit gefasst werden soll, wäre eine Entscheidung des Autors und ist hier nicht vorgeschlagen.

## Grenzen
Nur 𝕆 und 𝕊 mit e = e₄ bzw. e₈ und die Wand-Algebra. K4 und die Zufallsproben stehen nur in Python. Die Wolfram-Gegenprobe lief in zwei
Teilen: Ein Lauf der vollen Datei lieferte K1, K2 und K5; darin waren die Quotienten für K3 und K6 wegen einer fehlerhaften Hilfsfunktion
falsch und gelten nicht. Ein zweiter Lauf mit der berichtigten Funktion lieferte K3 und K6. Das steht im Kopf von `k720b_out.txt`; die
Ausgabe ist aus dem Rückgabetext des Evaluators übertragen (Brüche in Zeilenform, Werte unverändert). Im ersten Python-Lauf standen in den
exakten Teilen Fließkommazahlen; berichtigt und neu gerechnet. K7 ist eine Textprüfung mit 12 Fundstellen.

## Mögliche nächste Frage (nicht gerechnet)
Ist „es ruht der Kern-Zustand der anderen Frequenz“ ein Widerspruch zu S6 und C1 (dort zählt die Kern-Mode positiver Frequenz und ihr
J_B-Partner, H474), oder ist der ruhende Zustand gerade der J_B-Partner? Das wäre ein Test, ob das Paar „Gewicht 2“ aus H474 dasselbe ist
wie das Paar „ruhend und getragen“ aus H488.
