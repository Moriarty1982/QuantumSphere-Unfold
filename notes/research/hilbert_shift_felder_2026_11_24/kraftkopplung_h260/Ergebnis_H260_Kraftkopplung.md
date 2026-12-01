# Ergebnis H260 (k477): Warum nur der Versatz koppelt: Kopplung an die Kraft des Kopien-Feldes

**Datum:** 2026-11-29. **Vorab:** `Vorab_H260_Kraftkopplung.md` (Commit 0386134, vor der Rechnung). **Rechnung:** `k477_test_h260.py` → `k477_out.txt`;
**Gegenprobe:** `k477b_gegenprobe.wl` → `k477b_out.txt` (Wolfram, exakt). Mit Opus.

**Urteil nach Vorab: trägt teilweise.** S1–S3 erfüllt, S4 nicht.

## Befunde
- **S1 (nicht blind, erfüllt):** Die Kraft F = −V′(δ)·∂o/∂δ des symmetrischen Kopien-Potentials V = cos 6δ ist am Baum exakt null (1,8·10⁻¹⁵), am Vakuum linear
  in x (Exponent 0,99). **Der Baum-Anteil, der in H258 von Hand abgezogen werden musste, fällt von selbst weg.**
- **S2 (blind, erfüllt):** Lage im Fenster: Z01 −32,27° (= −30° − x, die Stromvariante W1 aus H254), Z11 −27,73° (= −30° + x, der Nabe-Anker aus H251).
  Exakt: F ∝ ∂o/∂δ am Vakuum, Versatz Δo ∝ ∂o/∂δ am Mittelpunkt π/6 − x/2; deshalb liegen Kraft- und Versatzkopplung um x/2 auseinander.
- **S3 (blind, erfüllt):** Mit Stärke nach Regel (iv): Z01 θ₁₃ −1,50σ, θ₁₂ +0,02σ, θ₂₃ +1,45σ, δ_CP 101,8°; Z11 θ₁₂ +0,40σ, δ_CP 100,1°.
- **S4 (blind, nicht erfüllt):** Ohne Anpassung (λ = 1, ‖L u‖ = 2) ist κ das 54- bzw. 55,6-fache von κ*. Exakt |F|/|Δo| = 3 sin 6x/sin(x/2) = 36 − 214,5x²: Die
  Kraft ist der Versatz mal der Steifigkeit V″ = 36. Mit λ = 1/V″ (lineare Antwort: Verschiebung = Kraft/Steifigkeit) wird die Kraftkopplung zur
  Versatzkopplung aus H258, und es bleibt der Faktor 2/3 (54 = 36 · 3/2). Das Vorzeichen von λ (hier −1 für das Fenster) bleibt gesetzt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach):** F(Baum) = 0; F = 6 sin 6x·∂o/∂δ(π/6 − x); Δo = −2 sin(x/2)·∂o/∂δ(π/6 − x/2); |F|/|Δo| = 3 sin 6x / sin(x/2); Lagen −30° ∓ x.
- **Gesetzt:** V_sym = cos 6δ (einfachste ℤ₆-Form mit Minimum am Baum), Zuordnung Z01/Z11, Vorzeichen von λ, Stärke λ (bzw. Faktor 2/3 nach 1/V″).
- **Nachträglich:** Die drei Lesarten Knotenkopie (−30°), Versatz (−30° ∓ x/2) und Kraft/Strom (−30° ∓ x) sind dieselbe Kopplung, ausgewertet am Baum, am
  Mittelpunkt und am Vakuum. θ₁₂ trennt sie um höchstens 0,4σ.

## Einordnung
Prinzip 1 aus H258 („nur der Versatz koppelt“) hat damit eine natürliche Form: Die Störung koppelt an die Kraft, die das Vakuum vom symmetrischen Punkt
weghält; am symmetrischen Punkt verschwindet sie. Das ist eine Setzung mit klarer Lesart, keine Herleitung aus einer Wirkung. Offen bleiben die
Stärke (λ·V″ bzw. 2/3), das Vorzeichen und die Zuordnung (H259: nicht aus der Chiralität).

Vergeben: H260, k477. Nächste frei: H261, k478.
