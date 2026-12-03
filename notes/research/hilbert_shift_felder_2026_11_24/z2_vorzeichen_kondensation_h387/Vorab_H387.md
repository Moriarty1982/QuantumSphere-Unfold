# H387 · Legt der Heisenberg-Kompensator der Feldwirkung das Vorzeichen β > 0 fest (Z2 als Kondensat)? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach H386 die Karte „H387: Vorzeichen β aus Kondensation“.
Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage (H386)
Mit J_B = L8·C als Tausch stehen auf dem Kern 1 gegen 1 Komponenten; jede J_B-symmetrische Quartik ist V = α|z|⁴ + β⟨z, Cz⟩² (bis auf c₃₁),
2a − b = 4β. K = ⅔ ist Minimum genau bei β > 0. Bestandsgrößen geben beide Vorzeichen: ⟨z, Cz⟩² (+), ⟨z, J_B z⟩² = |z|⁴ − ⟨z, Cz⟩² (−).

## Hypothese
Die Feldwirkung des Companion (`thm:variational-form`, `sources/research/parts/v470/10_sphaera_and_physics.tex` um Zeile 2200) enthält den
Heisenberg-Kompensator 𝓗_C als Hilfsfeld: Kopplung γ Ψ̄ 𝓗_C Ψ im Resonanzoperator Ω (`thm:master-field-equation`) und Strafterm
U_HC = λ_H ‖𝓗_C − Λ‖². Integriert man 𝓗_C aus (Hubbard–Stratonovich, Strafe λ_H > 0), entsteht eine **anziehende** Quartik
V_ind = −(γ²/4λ_H) Σ_X (Ψ̄ X Ψ)² über eine Orthonormalbasis X des Raums, in dem 𝓗_C liegt. Das ist eine Kondensation (Idee I4) mit festem
Vorzeichen. Auf dem Kern gilt je Kanal: X = 1 → flach; X = C → Maximum bei 45° (2a − b = −4c); **X = J_B → Minimum bei 45° (2a − b = +4c)**;
X = L8 → null für reelle z. Liegt 𝓗_C im Kompensator-Kanal span{1, J_B} (C(f) = ½(f + Jf), `prop:compensator`; C_HC = ½(1 + J_B), r83), dann
folgt β > 0 ohne Wahl, und mit H386 (S1, 1 gegen 1) K = ⅔ als Minimum.

## Vorwissen geprüft
- r63.2/r63.3 und H150 (`generationszahl_h138/Ergebnis_H150_Vorzeichen_2a_minus_b.md`): Vorzeichen nur aus „skalenfrei + Skala entsteht“ (κ < 0);
  H150f: HC-Form η(B − μ²A)² gibt κ ≤ 0 und 2a − b > 0 durch Beschränktheit, Minimum bei tan θ = μ (μ = 1 ⇒ π/4). Dort war die HC-Form gesetzt,
  nicht aus der Wirkung abgeleitet; ein Ausintegrieren von 𝓗_C wurde nicht geprüft.
- H386 (`z2_frame_tausch_h386/`), H385, H380, H383 (U_HC ist Strafe auf das Feld 𝓗_C, kein Operator auf Ψ).
- Zwei Bestandslesarten von J im Kompensator: **J_B** (r83: C_HC = ½(1 + J_B), gemeinsamer Teil von M und T; `prop:compensator` mit z × J_B z)
  und **J = L8⁻¹R8** (r79.1(c): C = ½(1 + J) ist die Projektion auf den Kern; auf dem Kern J = 1).
- Zurückgestellte Idee I4 (`notes/research/v4_10_0_w1/Zurueckgestellte_Ideen.md`): Kondensation als Quelle von Masse.
- Seed-Liste: Z2, S1; Z6 (Skala gemessen) bleibt unberührt.

## Test
- **A (nicht blind):** Hubbard–Stratonovich-Algebra exakt: Minimierung über 𝓗_C, V_ind; Kanaltabelle auf dem Kern (1, C, J_B, L8 und Summen),
  je (α, β), 2a − b, Lage des Minimums, K am Minimum.
- **B1 (blind):** In welchem Operatorraum liegt 𝓗_C laut Bestand, eingeschränkt auf den Kern? Fundstellen zu Definition `def` von 𝓗_C, `prop:compensator`,
  Kompensatormatrix, r79.1(c), r83.6; beide J-Lesarten getrennt auswerten. Welche Lesart legt der Bestand für den Feldterm 𝓗_C fest?
- **B2 (blind):** Vorzeichen von λ_H und Realität von γ im Bestand (λ_H > 0 als Strafe erzwungen? γ ∈ ℝ?). Rolle von Λ auf dem Kern
  (J_B-symmetrisch? quadratischer Term γΨ̄ΛΨ verschiebt die Lage?).
- **B3 (blind):** Gesamtpotential am Kern (V_ind + quadratischer Teil + ggf. α|z|⁴ aus anderen Termen): bleibt das Minimum bei 45°, ist K = ⅔ exakt,
  ist das Kondensat von der Klasse κ < 0 aus r63.3 (κ, λ angeben)?

## Kriterium
- **trägt:** Der Bestand legt 𝓗_C auf dem Kern in einen Kanal mit J_B (ohne C-Anteil, der es aufheben würde) und λ_H > 0 fest ⇒ β > 0 ohne Wahl,
  K = ⅔ als Minimum aus S1 und der Feldwirkung. Z2 fällt (Seed-Zahl sinkt um eins).
- **trägt teilweise:** Es trägt nur in einer der zwei J-Lesarten, oder der Kanal von 𝓗_C muss gewählt werden; Z2 = S1 + diese Lesart. Zahl gleich.
- **widerlegt:** In beiden Lesarten ist die induzierte Quartik flach oder hat bei 45° ein Maximum.
Erwartung: trägt teilweise (Mehrdeutigkeit von J).

## Werkzeuge
Python/SymPy `k615_test_h387.py` → `k615_out.txt`; Wolfram-Gegenprobe `k615b_gegenprobe.wl` → `k615b_out.txt`.
