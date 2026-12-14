# Vorab-Notiz H593 (k866): Legt der Bestand die Richtung fest, die im Spiegel-Typ die Kräuselung erzeugt?

**14.12.2026, vor der Rechnung festgeschrieben.** Auftrag des Autors (Kartenwahl „B: Richtung der Kräuselung“, Folgetest (i) aus H581). Hypothese, Kriterien und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: kleines Modell (Subagent). Strang Z2 / Bit H540 (Restannahme der Wandkette, OP1).

## Frage
H581 (k854) fand: Im Spiegel-Typ des Wörterbuchs Kern + Richtungen → Wandalgebra hat die Kräuselung K_w = ad(i)/2 ein Urbild nur als Y = ±ad(e_a)/2 mit einer Richtungs-Einheit. Untere Hälfte (a = 1…7) genau in V_i (C ↦ Ad(i), der Drehsinn bleibt), obere Hälfte (a = 9…15) genau in V_k (C ↦ Ad(k), der Drehsinn kehrt um). Die Wahl der Hälfte ist die Wahl der Zeitumkehr der Wand (Art M gegen Art U, H580).

H593: **Der Bestand zeichnet die erzeugende Richtung n so aus, dass ihre Hälfte festliegt.** Ausgezeichnet heißt hier: fest unter einer Bestandsoperation oder gegeben als Bestandsrichtung (siehe Festlegungen F3). Läge die Hälfte fest, wäre die Wand-Wirkung von C im Spiegel-Typ bestimmt (Art M oder Art U), und in Art U wären H540 und das Vorzeichen in Z2 gekoppelt (H580).

## Vorwissen geprüft
- `notes/research/zeitumkehr_drehsinn_urbild_h581/Ergebnis_H581_Zeitumkehr_Drehsinn_Urbild.md` (k854): Y2-Urbilder ±ad(e_a)/2, je a eine Gerade von D in V_i bzw. V_k („kern 1“); Y3-Summen über Fano-Geraden mit Koeffizient ±1/(2√3) und über alle sieben a mit ±1/(2√7); Paritäts-Konsistenz G16 erzwungen; im Klein-Raum ohne C-Gleichung beide Hälften; Folgetest (i) dort genannt. Skript: ψ = −exp(120°·G) ist Automorphismus, fixiert e₀ und e₈, ψ³ = 1 (aus k840); F3 dort: D·ψ = P·D hat nie Rang 4.
- H580 (k853, v5-r89): Art M gegen Art U, keine Bestandsaussage wählt; H567c: Lage der Ruhestelle liegt nicht fest.
- H550 (k819): die Lesart „Urbild der Kräuselung“ ist gesetzt, kein Wörterbuch Ring-Geometrie ↔ Algebra.
- H577 (k850): Kern-Typen, Raster; H570 (k840): Klein-Gruppe, vier Charakter-Sektoren.
- H237/H290/H247: Sprache ℂ ⊕ ℂ⁷, G = −i/2 auf den Richtungen; die Kopien sind die reellen Formen bei kπ/3. H293/H295: Lage (N) der Generationen (drei Richtungen ohne gemeinsame Fano-Gerade), Ströme auf der Kern-Geraden.
- H576 (k849): keine äquivariante Bijektion Kopie ↔ Marke. H466: B4 ist ein relatives S₃-Element.
- Suche im Repo nach „ad(e₈)“, „Erzeuger der Kräuselung“, „Kräuselung wird erzeugt“ außerhalb von H581/v5-r90: keine Fundstelle. H280/H276 führen die Kräuselung als Ad_d(K·ℓ) der Wandalgebra, ohne Sedenion-Urbild.
- Nummern H593, k866, v5-r101 gegen main und den offenen PR 968 geprüft: frei.

## Nicht blind (offen gesagt)
- Aus den Y3-Befunden von H581 (Koeffizienten 1/(2√3), 1/(2√7)) erwarte ich vor der Rechnung: für **jede** Einheitsrichtung n der unteren Hälfte gibt es ein Urbild ad(n)/2 in V_i (eine Sphäre S⁶ von Wahlen). Teil a ist deshalb nicht blind.
- ψ = −exp(120°·G) dreht in den Ebenen (e_a, e_{a+8}); die untere Hälfte ist also nicht ψ-invariant. Das ist aus der Definition absehbar.
- Blind sind: die Abhängigkeit vom Mischwinkel δ in Teil b (Existenz und C-Wirkung), die Wirkung der Bestandsoperationen auf die Paare (n, D_n) in Teil c und das Verhalten der Bestandsrichtungen in Teil d.

## Festlegungen
- F1 Aufbau wie k854: Sedenionen (Cayley–Dickson), L8, R8, C = C16, J_B, X, J_L, G; Wandalgebra mit i, j, k; K_w = ad(i)/2; Räume V_i, V_k (Klein-äquivariant mit C-Gleichung, je Dimension 8) und Klein16 (ohne C-Gleichung, Dimension 16); ℂ-lineare D.
- F2 Urbild: Y = ad(n)/2 = (L(n) − R(n))/2 mit reeller Einheitsrichtung n ∈ span{e₁…e₇, e₉…e₁₅}; verlangt D·Y = c·K_w·D mit c ≠ 0, K_w·D ≠ 0, Rang 4, Kern-Rang 2 (wie G12 in k854). L(n), R(n) sind linear in n.
- F3 Bestandsoperationen und Bestandsrichtungen (Liste vorab, abschließend für diesen Test):
  - Operationen: ψ und ψ², exp(t·G) für alle t, J_B, X, J_L, C, L8·(·) als Abbildung der Richtungen (e_a ↦ ±e_{a+8}), die Kopien-Konjugationen C_m = ψ^m·C·ψ^{−m}.
  - Richtungen: (R1) die reellen Formen der Kopien, n_m(a) = ψ^m(e_a), m = 0, 1, 2; (R2) die Mischfamilie n(δ; a) = cos δ·e_a + sin δ·e_{a+8}; darin die Bestandswinkel δ ∈ {0, π/12, π/6, π/4, π/3, π/2, 2π/3} und der gemessene Brannen-Winkel; (R3) Generationsrichtungen der Lage (N): drei orthonormale Einheiten ohne gemeinsame Fano-Gerade, als Tripel aus der unteren Hälfte, und ihre ψ-Bilder; (R4) Summenrichtungen (Fano-Gerade, alle sieben) wie in k854.
- F4 „Hälfte“ einer Richtung n: Anteil p_unten = Σ_{a≤7} n_a². Rein unten p = 1, rein oben p = 0.
- F5 Kontrolle gegen Zufall für Teil d: dieselbe Rechnung mit 200 zufälligen Einheitsrichtungen (Saat 593) aus dem 14-dimensionalen Richtungsraum; Toleranz 0 (exakte bzw. numerische Nullstellen < 10⁻¹⁰), keine weichen Treffer.

## Kriterien
- **H593a (nicht blind, exakt):** Für jede Einheitsrichtung n der unteren Hälfte existiert D_n ∈ V_i mit D_n·ad(n)/2 = ±K_w·D_n (Rang 4, Kern-Rang 2); ebenso obere Hälfte in V_k. Die Abbildung n ↦ D_n (Gerade) wird angegeben; geprüft wird, ob sie linear ist und ob verschiedene n verschiedene D_n geben. Erfüllt, wenn das für symbolisches n gezeigt ist (sympy exakt, Gegenprobe Wolfram).
- **H593b (blind):** Für die Mischfamilie n(δ; a) in Klein16: Für welche δ gibt es ein Urbild, und welche C-Gleichung trägt das zugehörige D (Ad(i), Ad(j), Ad(k), keine)? Erfüllt (im Sinn von H593), wenn es ein Urbild nur an isolierten δ gibt und diese alle in derselben Hälfte liegen. Nicht erfüllt, wenn es für ein Kontinuum von δ ein Urbild gibt oder wenn δ = 0 und δ = π/2 gleichberechtigt die einzigen Lösungen sind.
- **H593c (blind):** Wirkung der Operationen aus F3 auf die Menge der Paare (n, D_n): Welche Operationen bilden V_i auf sich, welche V_i auf V_k ab, und wie bewegen sie n? Erfüllt, wenn die Operationen, die die Menge der Urbild-Paare erhalten, eine Hälfte nie verlassen **und** dort eine Richtung (bis auf Vorzeichen) oder eine endliche Menge fest lassen. Nicht erfüllt, wenn eine Bestandsoperation die Hälften tauscht oder mischt (dann ist „Hälfte“ keine Bestandsgröße) oder wenn innerhalb der Hälfte nichts ausgezeichnet ist.
- **H593d (blind):** Die Bestandsrichtungen R1 bis R4: Anteil p_unten, Existenz eines Urbilds, C-Wirkung des zugehörigen D. Erfüllt, wenn alle Bestandsrichtungen mit Urbild in derselben Hälfte liegen und der Anteil solcher Treffer unter den 200 Zufallsrichtungen kleiner als 5 % ist. Nicht erfüllt sonst.

## Urteil nach Regel
- **trägt:** a, b, c und d erfüllt (eine Hälfte liegt fest, ohne neue Setzung).
- **trägt teilweise:** a erfüllt und genau einer von c, d erfüllt, oder die Hälfte liegt nur relativ zu einer weiteren benannten Bestandswahl fest (die dann genannt wird).
- **nur umbenannt:** a erfüllt, und die Wahl der Hälfte erweist sich als gleichbedeutend mit einer schon geführten Wahl (Kopie m, B4, Art M/U, C gegen C·J_L), ohne dass der Bestand sie trifft.
- **widerlegt:** eine Bestandsoperation tauscht oder mischt die Hälften und keine Bestandsrichtung zeichnet eine aus (b, c, d nicht erfüllt), ohne dass eine Gleichsetzung mit einer geführten Wahl gezeigt ist.
- Meine Erwartung vor der Rechnung: nur umbenannt (Hälfte = Wahl der Kopie, deren reelle Form die Kräuselung erzeugt; ψ dreht die Hälften ineinander).

## Seed-Liste
Kein Eintrag der Seed-Liste kann durch diesen Test fallen: H540 ist eine Restannahme der Wandkette, kein Seed-Eintrag; Z2 fiele nur, wenn zusätzlich die Lage der Ruhestelle festläge (H567c), das prüft dieser Test nicht. Erwartete Bilanz: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frames und Werkzeuge (Frame-Werkzeug-Matrix)
Materie-Frame an der Wand zu M; Sedenionen ohne Frame-Abbildung; kein Messwert, kein Fenster (der gemessene Brannen-Winkel geht nur als einer der Prüfwinkel in R2 ein, nichts wird rückwärts bestimmt). C ist C16, nicht die Tachyon-Abbildung z ↦ iz und nicht κ. Werkzeuge: Python (numpy, sympy exakt) als Hauptrechnung `k866_test_h593.py`, Wolfram als unabhängige Gegenprobe `k866b_gegenprobe.wl` (Teil a symbolisch, Teil b für die Bestandswinkel). Qiskit passt nicht (keine Schaltung), HDL-Vergleich entfällt (`RUN_TAPE` unberührt). Fehlerhafte Läufe bleiben als `*_fehlerhaft.txt` liegen.
