# Vorab-Notiz H298 (k515): Gibt es einen Grund, warum die Generationen im Komplement der Strom-Geraden stehen?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H295, vom Autor gewählt („dann versuchen wir 2. zuerst“, 29.11.2026, 23:14 MEZ).
Bezug: OP4 (Setzung SÂ); H138, H139, H237, H238, H241, H242, H247, H264, H265, H269, H290, H291, H293, H295. Nummern H298 und k515 gegen
`main` und die offenen Zweige geprüft. **Teilweise nicht blind** (siehe „Schon auf Papier“).

## Frage
Nach H293/H295 ist SÂ gleichbedeutend mit der Lage (N): Die drei Generationsrichtungen n₀, n₁, n₂ bilden keine Gerade, ihre Ströme
Y_ab = ½[U_a, U_b] liegen auf einer Geraden, die Generationen in deren Komplement. Die Lage ist gesetzt. Gesucht ist eine Forderung, die
(N) erzwingt, möglichst eine, die im Bestand schon gestellt ist. Gegenstück ist die Lage (G) (Quaternion-Tripel, Ströme auf derselben
Geraden wie die Felder).

## Vorwissen geprüft
- **H293/H295:** Rest² = cos² 6δ für beide Lagen; σ = ℓ (+1 für (N), −1 für (G)); Zwischenlagen ohne Lösung (Rest |sin 2χ|); Kern-Definition
  K_aK_b = ℓ·exp(6δ·2G)K_c für die Ströme; (G) zeigt im Kern 3δ ab Grad 3, (N) erst 6δ ab Grad 6. **Gesetzt** war dort: orthonormale
  Richtungen und die Lage.
- **H291:** 24 diagonale Automorphismen ℤ₃ × (ℤ₂)³ (Vorzeichenwechsel auf den Komplementen der Geraden). Für ein Tripel, das keine Gerade
  ist, sind genau die Phasen modulo π und die Gesamtladung modulo 6 messbar; auf einer Geraden die Tripel-Summe.
- **H290:** Produktformel; G = −i/2 auf ℂ⁷, −3i/2 auf dem Kern; Nullteiler = Nullvektoren (q = 0) mit h = 0 und x × y = 0.
- **H242/H238:** Schlussrest eines Tripels auf einer Geraden |sin Σα|; Leck 42 sin² 3θ.
- **H269:** Felder auf einer Geraden stellen die Flavor-Algebra selbst dar, genau bei δ = π/6 + nπ/3.
- **H138/H139:** Drei Kopien, aber nur zwei unabhängige Träger; was keiner Kopie zugeordnet ist, ist ein Nullteiler.
- **H247:** Feld als Spinor, Brannen δ = θ/2.
- Suche nach „Basis-Tripel“, „Familien-Parität“, „Parität der Generation“ in `notes/`, `wiki/` und der Schichtdatei: kein Vorbefund außer
  den Abzählungen der Basis-Tripel in H293 und einem alten Skript `k22_oktonion_triplett.py` (anderer Gegenstand).
- Zurückgestellte Ideen I1 bis I6: kein Auslöser trifft zu.

## Schon auf Papier (nicht blind)
Schreibweise: φ₃(a, b, c) = ⟨a × b, c⟩ (die assoziative 3-Form von Im 𝕆).
1. **Paritäts-Satz (Vermutung mit Beweisskizze).** Es gibt genau dann einen Automorphismus P von 𝕆 (fortgesetzt auf 𝕊, der Kern bleibt
   fest) mit P n_k = −n_k für alle drei Generationen, wenn φ₃(n₀, n₁, n₂) = 0. Skizze: Aus P n_a = −n_a, P n_b = −n_b folgt
   P(n_a × n_b) = +n_a × n_b; gerade und ungerade Vektoren stehen senkrecht. Umgekehrt lässt sich bei φ₃ = 0 eine Quaternion-Algebra ℍ
   finden, auf der alle drei Richtungen senkrecht stehen; P = +1 auf ℍ, −1 auf ℍ⊥ ist ein Automorphismus. Für orthonormale Tripel ist
   φ₃ = cos χ, die Bedingung also genau (N).
2. **Einzel-Paritäten.** Verlangt man für jede Generation einzeln einen Automorphismus P_a mit P_a n_a = −n_a und P_a n_b = +n_b (b ≠ a),
   dann stehen die Richtungen paarweise senkrecht (verschiedene Eigenräume), und mit P₀P₁P₂ folgt φ₃ = 0. **Erwartung: Die drei
   Einzel-Paritäten gibt es genau für orthonormale Tripel in Lage (N).** Dann wäre auch die Orthogonalität Folge und keine Setzung mehr.
   In (N) sind die P_a acht der 24 Automorphismen aus H291. Die Ladungen sind die Punkte der Fano-Ebene als Vektoren von 𝔽₂³: Generation
   a ↔ Einheitsvektor, Strom Y_ab ↔ Summe zweier, vierte Richtung (n₀n₁)n₂ ↔ (1, 1, 1), Kern ↔ 0.
3. **Folge für den Kern.** Unter P wechselt ein Wort vom Grad d das Vorzeichen (−1)^d, der Kern bleibt fest. Bei φ₃ = 0 hat also kein Wort
   ungeraden Grades einen Kernanteil. In (G) gibt es den kubischen Kernanteil ∝ cos 3δ, sin 3δ (H242, H291).
4. **Gegenkandidaten, Erwartung:** (a) Die von den Feldern erzeugte Algebra ist in (G) achtdimensional (eine Oktonion-Algebra ℍ ⊕ ℍe₈,
   alternativ, ohne Nullteiler), in (N) und in jeder Zwischenlage ganz 𝕊. (b) Der reelle Spann von Kern, Feldern und Strömen ist in (G)
   für 3δ ≢ 0 abgeschlossen, in (N) nicht (U_c·Y_ab zeigt auf die vierte Richtung). (c) Das Kern-Gewicht 3/2 von G ist dreimal das Gewicht ½
   der Richtungen; in (G) ist das Tripel-Wort (U₀U₁)U₂ ein Kernelement mit Phase 3δ (am Baum 45°, die Kernlage aus H247), in (N) nicht.
   **Abschluss-artige Forderungen sprechen also voraussichtlich für (G), nicht für (N).**
5. **Summenfeld.** F_Σ = U₀ + U₁ + U₂ hat q = Σ e^{2iθ_k} = 0 (Phasen im Abstand 2π/3), ist also für jede Lage ein Nullteiler.
6. **Feld und Strom als Im- und Re-Baum.** Die Ströme tragen die Phase 2δ. Am Baum ist 2δ_Im = π/6 = δ_Re. Am Registerpunkt ist
   2δ_Im = π/6 − 2φ gegen δ_Re = π/6 − φ: Die Entsprechung ist nur am Baum exakt, der Unterschied ist φ. Sie unterscheidet die Lagen nicht.
7. L(Y_ab)U_a = ±U_b und L(Y_ab)U_b = ∓U_a gelten exakt für jedes δ und beide Lagen (Alternativität im Paar).

## Tests
- **T0 (Kontrolle):** H293 reproduzieren: σ(N) = +1, σ(G) = −1 bei δ = π/12.
- **T1 (nicht blind):** Paritäts-Satz. (a) (N): die acht Vorzeichen-Automorphismen ausdrücklich, Prüfung am Strukturtensor von 𝕊;
  Ladungstabelle. (b) (G) und Zwischenlagen χ = 15°, 45°, 75°: Hindernis φ₃ ≠ 0. (c) 200 zufällige **nicht orthonormale** Tripel mit
  φ₃ = 0: ℍ konstruieren, P prüfen. (d) 200 zufällige Tripel mit φ₃ ≠ 0: kein P unter den Involutionen ±1 auf ℍ ⊕ ℍ⊥ (Suche über ℍ).
- **T2 (Kontrolle zu 3., Umfang blind):** größter Kernanteil über alle Wörter (alle Klammerungen) vom Grad 3 und 5 in U₀, U₁, U₂, bei
  δ = π/12 und bei δ = π/12 − φ, für (N), (G), die Zwischenlagen und je ein nicht orthonormales Tripel mit φ₃ = 0 und φ₃ ≠ 0.
- **T3 (blind):** Prüfgleichung in **allgemeiner Lage** (Einheitsvektoren, beliebige Gram-Matrix). (a) Scharen: zwei Richtungen im Winkel
  ψ ∈ {60°, 75°, 85°, 90°}, dritte senkrecht in (N)-Lage und in (G)-Lage; gleichwinklige Tripel in einem ungeraden Raum ℍ⊥ (φ₃ = 0) mit
  Paar-Kosinus c ∈ {0; 0,1; 0,3; 0,5}. Kleinster Rest über δ (Raster 0,25°) und σ. (b) 300 Zufallstripel, je lokale Minimierung des Rests
  über Tripel und δ; Bericht, wohin die Minima laufen (Gram-Matrix, φ₃, δ, σ).
  **Erwartung (Vermutung, nicht gerechnet):** Lösungen nur bei orthonormalen Tripeln mit φ₃ ∈ {0, ±1}.
- **T4 (blind):** Wirkung der Ströme auf die Felder. Für die Operatoren L(Y), R(Y), ad(Y): Matrix auf span{U₀, U₁, U₂}, Anteil außerhalb
  und wohin er zeigt (Kern, vierte Richtung, Rest); Rest der Operator-Gleichung [ρ(Y_e), ρ(Y_f)] = λ·c·ρ((2G)Y_g) auf den Feldern und auf
  ganz 𝕊, am Baum, für (N) und (G).
- **T5 (Gegenkandidaten; Erwartung notiert):** (a) Dimension der erzeugten Algebra; (b) Schlussrest des reellen Spanns von Kern, Feldern,
  Strömen über δ; (c) Tripel-Wort gegen Kern.
- **T6 (blind):** Nullteiler. Annihilator von F_Σ (links und rechts): Dimension und Lage (Anteile in den komplexen Geraden der Felder, der
  Ströme, der vierten Richtung, im Rest), für (N), (G) und eine Zwischenlage. Dazu: Nullteiler im reellen Spann der Felder und der Ströme.
- **T7 (nicht blind, Bericht):** Punkt 6 in Zahlen.

## Kriterien
- **K1:** T1 und T2: Die Parität P gibt es in allen Fällen genau bei φ₃ = 0; ungerade Kernwörter verschwinden genau dann (Schranke 10⁻¹⁰).
- **K2:** T3: Alle gefundenen Lösungen der Prüfgleichung (Rest < 10⁻⁷) sind orthonormal mit φ₃ ∈ {0, ±1}.
- **K3:** Mindestens eine Forderung, die im Bestand **schon gestellt ist** (Abschluss/Leck H238/H242; ℤ₃ H241; Kopie = Generation H265;
  Darstellung H269/H293; Nullteiler H139; Spin-Lift H247; Messbarkeit H291), wählt (N) eindeutig, und keine wählt (G).
- **Urteil.** *Trägt:* K1, K2 und K3. *Trägt teilweise:* K1 gilt und (N) ist durch **eine benannte neue Forderung** eindeutig festgelegt
  (Einzel-Paritäten der Generationen), aber K3 fällt; K2 wird berichtet. *Widerlegt:* K1 fällt, oder der Bestand wählt (G) und keine
  benannte Forderung wählt (N).
- **Ehrliche Erwartung:** trägt teilweise. Punkt 4 lässt erwarten, dass K3 fällt. Eine neue Forderung, die zu (N) gleichwertig ist, wäre
  eine Umformulierung mit physikalischem Namen (Vorzeichen jeder Generation ist Konvention; Felder ungerade, Ströme gerade), kein Beweis.

## Folge, vorab festgelegt
Register unverändert, SÂ bleibt Setzung, OP4 bleibt offen, gleich wie das Urteil ausfällt. Keine Companion-Runde ohne Entscheidung des
Autors. Bei „trägt“ wird dem Autor vorgeschlagen, die Begründungsspalte von SÂ umzustellen. Die Ergebnis-Notiz enthält eine Bilanz der
Setzungen H293/H295/H298.

## Werkzeuge
Python (numpy, scipy) für Aufzählung, Wörter, Minimierung (`k515_test_h298.py` → `k515_out.txt`); Wolfram Language exakt für den
Paritäts-Satz, die ungeraden Kernwörter und die Scharen aus T3 (`k515b_gegenprobe.wl` → `k515b_out.txt`). Qiskit und HDL-Vergleich nicht
einschlägig (keine Schaltung, kein endlicher Steuerablauf).
