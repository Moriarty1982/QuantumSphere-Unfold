# H382 · Legt die Spinbilanz der OP5-Triade die Kopplungen des W-Vermittlers fest? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Autor „strang wieder aufnehmen“ (W/OP5) nach v5-r09; offen waren die triadischen OP5-Slots und die
gemeinsame Ablesung. Gewählt: triadische Slots, weil der Companion dafür einen expliziten Block hat. Rechnung k610 (Python), k610b (Wolfram).
Seed-Eintrag: **Z2** nur mittelbar (wie H381); allein senkt H382 keinen Eintrag, weil W auch die gemeinsame Ablesung braucht. Ziel ist die Lücke
„Diagonalenergie/Kopplungsverhältnis“ von W.

## Frage
Companion, Proposition `prop:triadic-two-probe`: Ω_△ = [[Ω₁, g_Y T₁₂, 0],[g_Y T₂₁, Ω₂, 0],[0, 0, Ω_⊥]] + χ [[0,0,T₁⊥],[0,0,T₂⊥],[T_⊥1,T_⊥2,0]].
Symmetrische Reduktion: Ω₁ = Ω₂ = 0, Ω_⊥ = ε, T = 1 (bzw. Spin-Operator), g := g_Y. Der W-Arbeitspunkt (#627) verlangt in der Summen-/Differenzbasis
die Kanalstärken (3g, −g) bei z = 3g, also 2χ²/(z − ε) = 2g, d. h. **χ² = g(3g − ε)**: eine Gleichung für zwei freie Größen (ε, χ/g).
H381 zeigte: die Koframe-Dynamik legt ε nicht fest.

Die OP5-Triaden des Bestands tragen eine **Spinbilanz**: zwei Sonden mit Spin auf, die dritte mit Spin ab, Gesamt-Axialspin null
(`analysis/OP5_Triadic_Conserved_Density_Test.md`: A, B ∝ u↑, C ∝ u↓, |C|² = |A|² + |B|²; `OP5_Boosted_Triad_And_Coframe_Feedback.md`:
A₀ = B₀ = √(n₀/4) u↑, C₀ = √(n₀/2) u↓). Die rein vektorielle Torsion (#628) verlangt verschwindende axiale Raumquelle.
**Hypothese:** Ist die Triade ein stationärer Zustand des Triadenblocks mit Spinbilanz, dann folgt ε = g_Y (Gewicht der dritten Sonde ½); mit der
W-Bedingung bleibt nur χ/g_Y = √2. Legt der Bestand dieses Verhältnis fest?

## Vorwissen geprüft
- `prop:triadic-two-probe` (Companion, Teil generation-coupling/native-operator-link): Block mit g_Y und χ; „No native values of μ, Δ or the triadic
  matrix elements“ (`native-operator-link.tex`, Prop. `v480:native-flat-gap-mass`); Triadenkanäle ≠ Generationen.
- `analysis/HC_Triadic_Gauss_Compatibility.md`, `HC_Triadic_Gauge_Factorization.md`, `HC_Triadic_Intertwiner_Classification.md`: Triade als
  geschlossenes Feld in C7 (dritte Komponente nicht außerhalb C7); Kopplungen vorbereitet, nicht nativ.
- `analysis/OP5_Triadic_Conserved_Density_Test.md`: spinbilanzierte Triade mit konstanter Dichte; Austauschprofil invers konstruiert, nicht nativ.
- `analysis/OP5_Triadic_Joint_Energy.md`, `OP5_Triadic_Energy_Independent.md`, `OP5_Triadic_Invariant_Plane.md`, `OP5_Triadic_Closure_Compatibility.md`:
  gemeinsame Energie, invariante Ebene, Schließung (vor der Rechnung auf Kopplungsverhältnisse durchsehen; Befund kommt in die Ergebnis-Notiz).
- `kern_hc_halb_h380/Erkundung_W_Vermittler.md` (#627): Schurterm diag(g + v²/(z−ε), −g), v = √2χ, Mode (1,1,2) bei ε = 2g, χ = g.
- `analysis/OP5_Triadic_Sonde_Field_Equation.md` (#628) und H381: Koframe mit spin-diagonalem M (u 3×2, u†u = sI₂); legt ε nicht fest.
- Kein früherer Befund verbindet Spinbilanz und W-Arbeitspunkt (Suche nach „3g“, „2g“, „spin balance“, „Spinbilanz“ in `analysis/` und `notes/research/`).

## Teile
- **A (nicht blind).** Spin-diagonale Kopplung (T = 1 ⊗ I_spin, wie #628): Spinbilanz u†u ∝ I₂ legt die Gewichte nicht fest; jede Wahl ε
  zulässig. Bestätigen.
- **B (nicht blind).** Spin-umklappende Dreierkopplung (T_i⊥ ∝ Spin-Umklapp, T₁₂ spin-diagonal), Zustand (A↑, B↑, C↓): Eigenzustand mit
  Axialspin null ⇒ |C|² = ½, symmetrisch (1,1,√2)/2 ⇒ ε = g_Y für jedes χ, Eigenwert z = g_Y + √2 χ. Mit W (z = 3g): χ = √2 g_Y.
  Prüfen, dass dann Schurquotient (3g, −g) und Kreuzblock-Rang 2 aus #627 gelten.
- **C (blind).** Dynamische Spinbilanz: Für welche (ε, χ/g) gibt es Zustände der spin-umklappenden Triade mit Axialspin null **für alle t**
  (wie es der Koframe-Zweig für alle t verlangt) und nicht verschwindendem Kreuzstrom Re(A†B)? Menge bestimmen (exakt: Axialspin als
  Erwartungswert einer Observablen, Bedingung über ihre Zerlegung in Eigenbasis von H). Wird χ/g = √2 oder ε = g ausgezeichnet?
- **D (blind).** Kandidaten des Bestands für χ/g_Y: (i) gleiche Norm der Kanaloperatoren ‖χT_⊥‖ = ‖g_Y T₁₂‖ (pro Sonde oder pro normierter
  Summe), (ii) HC mit gleichen Hälften (H311: ½(1 + j)) auf der geraden Ebene, (iii) gemeinsame Energie/Virial der Triade (Joint-Energy-Notiz),
  (iv) Spur- oder Schließungsbedingung Tr(Ω_△ P) = 0 auf der Triade, (v) Gram-/Pacer-Bedingung (`v480:generation-unitary-dilation`).
  Je Kandidat: welches χ/g folgt, und ist es √2?
- **Kontrolle.** ε = 0: Eigenwerte {2g, −g, −g} bei χ = g; Mode (1,1,2) bei ε = 2g, χ = g (#627); Gleichung χ² = g(3g − ε) exakt.

## Kriterien (vor der Rechnung)
- **trägt:** Spinbilanz (B oder C) legt ε fest und ein Kandidat aus D legt χ/g_Y = √2 ohne neue Setzung fest. Dann ist die Kopplungslücke von W aus
  OP5 geschlossen (die Ablese-Lücke bleibt).
- **trägt teilweise:** B/C legen ε = g_Y fest (Lücke auf das Verhältnis χ/g_Y = √2 verschoben), aber kein Kandidat aus D gibt √2 ohne Setzung;
  oder die Spin-umklappende Kopplung selbst ist gesetzt.
- **widerlegt:** Spinbilanz verträgt sich nicht mit dem W-Arbeitspunkt (kein (ε, χ) mit beiden), oder C zeigt, dass Spinbilanz für alle t bei
  χ ≠ 0 nur ohne Kreuzstrom möglich ist.

## Erwartung (offen)
A und B stehen auf Papier fest (nicht blind). Ich erwarte in D kein √2 aus dem Bestand (Gleich-Norm pro normierter Summe gibt √2χ = … eher 1 oder √2,
offen), in C eine Auszeichnung der Eigenzustände. Erwartet: **trägt teilweise**. Seed-Zahl gleich.

## Werkzeuge
Python (SymPy exakt, NumPy für C) `k610_test_h382.py` → `k610_out.txt`; Wolfram `k610b_gegenprobe.wl` → `k610b_out.txt`. Keine Schaltung, kein Qiskit.
Hypothese, Kriterium, Urteil: starkes Modell; Rechnung und Notizen: kleines Modell (Regel des Autors).
