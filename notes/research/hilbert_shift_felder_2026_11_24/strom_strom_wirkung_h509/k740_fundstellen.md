# k740 Fundstellen (K4, H509): Wird der axiale Strom j des Vier-Fermion-Terms von W1 auf den Kopien-/Generationsstrom abgebildet?

Rechnung: grep im Repo (Stand Zweig claude/project-thread-ba5nho), ohne Urteil. Pfade relativ zu `notes/research/`.

## Der Term selbst
- `v4_10_0_r01/README.md:8`: „r01.2 | Author decision (6 Nov 2026): W1 corrected to S_grav = −(1/2κ)∫e R. Then G̃ = κT^eff, L_4f = +(3/16)κ j·j, T^(4f) = −(3κ/16) j² g.“ Regel (Setzung des Autors, Vorzeichen), j ohne Index. Zeile 7 (r01.1): „T^eff = T^Bel − g L_W + T^Maxwell − g λ j·j, λ = −σ_g·3κ/16“. Zeile 9: Vorzeichenkorrekturen, „r82.4 pairing channel repulsive“.
- `w1_holst_frame_maps_2026_11_22/Methoden_Notiz.md:16`: „`../v4_10_0_r01/README.md`: W1 nichtlinear, Vorzeichen −(1/2κ); Vier-Fermion-Term +(3/16)κ j·j.“ Nur Verweis (Vorwissen), keine Abbildung.

## Definition von j (Flavor-/Generationsindex?)
- `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:8`: „Spinor Ψ ∈ C⊗ℍ⊗𝕆 ≅ ℂ³² nach Aufteilung D (r41): Lorentz durch Linksmultiplikation auf ℍ, also **ein** linkshändiger Weyl-Index, kein zusätzlicher Dirac-Faktor; das sind die 16 linkshändigen Weyl-Zustände einer Generation mit ν_R (r42.1(b))“. Lesart/Setzung: ein Feld, eine Generation.
- `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:36`: „Mit j^a = Σ_s ψ_s†σ̄^aψ_s (alle 16 Zustände) und j^a_J = Σ_s J_s ψ_s†σ̄^aψ_s:“ Regel: j ist die über die 16 Zustände (Eichmultiplett einer Generation) SUMMIERTE Raumzeit-Vektor-Stromdichte (Index a = Lorentz/Vierbein), kein Generations-/Kopienindex.
- `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:37`: „Weyl je Zustand s: iσ̄^μ ∇̃_μψ_s − q J_s A_μ σ̄^μψ_s − (3κ/8) j_a σ̄^aψ_s = 0“: j wirkt als gemeinsames Feld auf jeden Zustand s gleich (Singlett-Kopplung, flavor-blind).
- `v4_10_0_w1/Wirkung_W1_Dixon_U1.md:24-25`: Im S-Identität: „j^a = Ψ̄γ^aΨ“; „e^μ_{[a} j_{b]} = 0 … j^a = 0“. Index a bleibt Lorentz-Index.
- `v4_10_0_r82/Erkundung_Torsion_Kondensat.md:9`: „W1 liefert nach Elimination der Torsion L = −(3/16)κ j·j (r81.1(b)) … Für zwei linkshändige Felder gilt damit j₁·j₂ = 2|Φ|² mit dem Paarfeld Φ = ψ₂ᵀεψ₁ (Lorentz-Skalar, Ladung q₁ + q₂).“ Zwei Felder kommen vor, aber als Zerlegung des Terms (Fierz), nicht als Generationen; Vorzeichen später korrigiert (r01.3: „pairing channel repulsive“).
- `v4_10_0_r86/README.md:6`: „r86.2 | H88 confirmed (not blind): … torsion −(3/16)κ j·j from all 24 contorsion components, Weyl equation exact, Ward identity (hermitian M).“ Rechnung, kein Generationsindex.
- `predictions/Ergebnis_H90_W1_Einstein_nichtlinear.md:23`: „L_4f = +(3/16) κ j·j statt −(3/16) κ j·j. Der Betrag 3/16 aus H88 und k173 bleibt.“

## Wörterbuch Raumzeit-Index <-> Im 𝕆-Richtung / Kopien
- Im W1-Bestand: kein Treffer. Der Lorentz-Index a des j (Vierbein, ℍ-Faktor, Linksmultiplikation, Z. 8) ist nicht auf eine Richtung in Im 𝕆 abgebildet; Im 𝕆 steckt im Zustandsraum (𝕆-Faktor, 16 Zustände), nicht im Strom-Index.
- Im Kopien-Teil: Der Strom der Feldgleichung der Kopien hat den Index μ = 1..8 der Richtungen e_μ (Γ_μ(θ) = L(u_θ(e_μ)), Γ_8 = L(e8)): `hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/Ergebnis_H270_OP2_Dirac_nativ.md:18` („Symbol H_θ(k) = Σ_{μ=1..8} k_μ iΓ_μ, Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈)“) und `sources/research/parts/v4100-post-release-layers.tex:10934-10936` (D_θ = S(θ) D_0 S(θ)^T). Diese μ sind Impulsrichtungen im 8-dimensionalen Argument, nicht die Vierbein-Indizes von W1. Eine Gleichsetzung beider steht dort nicht (Fundlage von k738, `zwei_kopien_term_h507/k738_fundstellen.md:25-30`, Abschnitt (D): „EIN Weyl-/Dirac-Feld Ψ; keine Generationen/Kopien-Indizes“).
- `hilbert_shift_felder_2026_11_24/kopien_freiheitsgrad_h258/Vorab_H258_Kopien_Freiheitsgrad.md` und H390 (`kanal_symmetrie_h390`): Lesart „Kopplung an einen Noether-Strom des Kopienkreises“ bzw. „kein Noether-Satz“ (nach Vorab_H509.md Zeilen 25); nicht W1.

## Kopien (Mehrfeld-Terme)
- `hilbert_shift_felder_2026_11_24/zwei_kopien_term_h507/k738_fundstellen.md:25` (Ergebnis (D)): „W1 ist Ein-Feld-Wirkung ohne Generationsindex.“ und Zusammenfassung dort: „(D) W1 ist Ein-Feld-Wirkung ohne Generationsindex.“ Bestätigt durch obige Zeilen.
- Kein Fund für: Wirkung mit Σ über Generationen/Kopien eines j-Terms; Abbildung j^a -> J^μ_ab (Kopie a, Kopie b); Flavor-Matrix im 4f-Term.

## Zusammenfassung (ohne Urteil)
Der Term L_4f = +(3/16)κ j·j steht im Bestand als Kontaktterm des über die 16 Zustände einer Generation summierten axialen Raumzeit-Stroms ohne Generations- oder Kopienindex. Eine Abbildung von j auf den Kopien-/Generationsstrom J_ab oder ein Wörterbuch Vierbein-Index <-> Im 𝕆-Richtung der Feldgleichung der Kopien wurde nicht gefunden (K4: leer, soweit gesucht; Suche per grep in notes/, sources/, wiki/; nicht ausgeschlossen: Fundstellen unter anderen Stichworten, z. B. H281–H295 „Wand, ℂ ⊕ ℂ⁷“, nur stichprobenhaft angesehen).
