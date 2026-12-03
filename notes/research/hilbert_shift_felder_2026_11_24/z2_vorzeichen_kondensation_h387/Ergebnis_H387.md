# H387 · Legt der Heisenberg-Kompensator der Feldwirkung das Vorzeichen β > 0 fest (Z2 als Kondensat)? Ergebnis

03.12.2026. Vorab `Vorab_H387.md` (f31c7e8). Hauptrechnung k615 (Python/SymPy, `k615_test_h387.py` → `k615_out.txt`), Gegenprobe k615b (Wolfram,
`k615b_out.txt`). Rechnung von einem kleinen Modell, Hypothese, Kriterium und Urteil vom starken Modell. Python und Wolfram stimmen überein.

**Urteil: trägt teilweise.** Der Mechanismus trägt: Integriert man den Heisenberg-Kompensator 𝓗_C mit positiver Strafe aus, entsteht eine
anziehende Quartik, und **im J_B-Kanal liegt das Minimum exakt bei 45° (K = ⅔)**, für beliebige Masse und Zusatzquartik. Im C-Kanal liegt dort ein
Maximum, ohne Einschränkung des Kanals ist die Quartik flach. Der Bestand legt aber weder den Kanal von 𝓗_C noch das Vorzeichen von λ_H fest, und
er hat kein Ψ⁴-Glied, das das Potential nach unten beschränkt. Das offene Vorzeichen β aus H386 ist damit **umbenannt** in „𝓗_C liegt im
Kompensator-Kanal von J_B (nicht von J = L8⁻¹R8), und λ_H > 0“; dazu kommt eine Beschränktheitsbedingung α₀ > g. Seed-Zahl: **gleich**.

## A · Kanaltabelle (nicht blind, exakt)
V_ind = −g Σ_X ⟨z, Xz⟩², g = γ²/4λ_H, V = α|z|⁴ + β⟨z, Cz⟩².
| Kanal von 𝓗_C | (α, β) | 2a − b | Lage bei 45° |
|---|---|---|---|
| {1} | (−g/2, 0) | 0 | flach |
| {C} | (0, −g/2) | −2g | Maximum (Minima 0°, 90°, K = ⅓) |
| {J_B} | (−g/2, +g/2) | +2g | **Minimum, K = ⅔** |
| {1, J_B} | (−g, +g/2) | +2g | **Minimum, K = ⅔** |
| {P₊ = ½(1 + J_B)} | (−g/2, g/4) + C-ungerader Rest | +g | Minimum, K = ⅔ (P₋: 135°) |
| {1, C}, {1, C, J_B}, alle hermiteschen | – | ≤ 0 | Maximum bzw. flach |

## B · Bestand (blind)
- **B1 · Kanal:** 𝓗_C ist ein Matrixfeld auf 𝓗_sept (`10_sphaera_and_physics.tex:2038–2048`, in D_μ Z. 2065, in Ω Z. 2095, in U_HC Z. 2221),
  positiv semidefinit über Λ = (ρ + σ)R_C†R_C (Z. 2270–2290) und null bei exaktem Abschluss (`12_structural_core.tex:928`). **Keine Fundstelle legt
  𝓗_C in span{1, J} oder span{C_HC}.** Mit J = L8⁻¹R8 (r79.1(c)) ist der Kompensator auf dem Kern die Identität (Kanal {1}, flach); mit J_B
  (r83.6(d)) ist er P₊ (Minimum bei 45°). Der Bestand wählt nicht.
- **B2 · Vorzeichen:** γ, κ, η reell, ρ, σ ≥ 0 stehen im Bestand; für λ_H steht kein Vorzeichen. λ_H > 0 ist die Lesart von „Strafe“; bei λ_H < 0
  kehrt sich alles um. Ein J_B-symmetrisches Λ ändert die Lage nicht (Vorzeichen von γ·l_J wählt zwischen 45° und 135°, beide K = ⅔); ein C-Anteil
  in Λ bricht die Symmetrie. Eine Bestandsform von Λ auf dem Kern gibt es nicht.
- **B3 · Gesamtpotential** (Kanal {1, J_B}, mit μ²|z|² + α₀|z|⁴): V = μ²r² + (α₀ − g)r⁴ + (g/2)r⁴cos² 2θ; θ-Minimum bei 45° mit Krümmung 4g r⁴,
  K = ⅔ exakt für alle μ², α₀. In r63-Schreibweise λ = α₀ − g/2, κ = 2α₀ − 3g, 2λ − κ = 2g; beschränkt nur für α₀ > g, Klasse κ < 0 (r63.3) für
  α₀ < 3g/2. Ein α₀ > g gibt der Bestand nicht her.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Ausintegrierter Kompensator gibt anziehende Quartik; J_B-Kanal ⇒ Minimum 45°, K = ⅔ exakt | hergeleitet (A, nicht blind) |
| Bestand legt den Kanal von 𝓗_C nicht fest (J_B vs. L8⁻¹R8) | hergeleitet (B1, blind) |
| λ_H > 0 | gesetzt (Lesart „Strafe“) |
| Beschränktheit α₀ > g | gesetzt (kein Ψ⁴-Glied im Bestand) |
| 𝓗_C im Kompensator-Kanal von J_B | gesetzt |
| Grenze: statisch, klassisch; für Dirac-Ψ wäre eine NJL-Lückengleichung das Analogon | nicht gerechnet |

## Bilanz H386–H387 (Regel nach zwei „trägt teilweise“ zur selben offenen Voraussetzung)
- **H386:** Z2 = S1 auf dem Kern (J_B, 1 gegen 1, keine Verschiebung) + Vorzeichen β > 0. Hergeleitet: Symmetrie der Feldregel mit t ↦ −t, K = ⅔ exakt
  im Fluss. Gesetzt: β > 0.
- **H387:** β > 0 ⇔ Kompensator-Kanal J_B mit λ_H > 0, plus Beschränktheit α₀ > g. Hergeleitet: der Mechanismus. Gesetzt: Kanal, λ_H-Vorzeichen, α₀.
- **Wohin die Wahl gewandert ist:** von „Wert ⅔“ (vor H386) zu „ein Vorzeichen“ (H386) zu „Kanal des Kompensators“ (H387). Der Wert ⅔ ist seit H386
  nicht mehr angepasst; was gesetzt bleibt, ist ein Bit, keine Zahl. Das Bit ist in H387 nur umbenannt, die Beschränktheit kommt als neue Eingabe dazu.
- **Ist das Ziel selbst gesetzt?** Nein: K = ⅔ ist gemessen (−0,43σ). **Entsteht die Frage nur in einer Zerlegung?** Teilweise: Die zwei J-Lesarten
  (J_B gegen L8⁻¹R8) sind zwei Wörterbücher für „Kompensator“; der Bestand benutzt beide an verschiedenen Stellen (r79 und r83). Diese stillschweigende
  Weggabel liegt beim Autor.

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile: „das Vorzeichen β > 0 ist gleichwertig mit ‚Heisenberg-Kompensator im J_B-Kanal, λ_H > 0‘ (H387); dazu
  Beschränktheit α₀ > g“.
- **Weggabel bei Marc:** (a) Strang Z2 anhalten, H382–H387 als Runde v5-r10 einbauen (Empfehlung); (b) die Wörterbuch-Frage entscheiden: welches J
  meint der Kompensator, J_B (r83) oder L8⁻¹R8 (r79)? Eine Festlegung auf J_B wäre eine Setzung, würde aber Z2 auf „S1 + Kompensator-Wörterbuch“
  bringen; (c) zurück zu OP5.
