# Vorab H274 (k491): Ist die Involution J von OP2 eindeutig, und ist die Kompression die richtige Definition von D₋?

**Datum:** 2026-11-29, vor der Rechnung festgeschrieben. **Status: Erkundung, nicht blind.** Alle Aussagen unten sind vorab analytisch
abgeschätzt; die Rechnung prüft sie exakt (Python numerisch, Wolfram exakt). Kein Messwert geht ein. OP2 und OP1 bleiben offen, gleich wie das
Urteil ausfällt.

## Frage
H270 (k487, PR #465) hat J = −L(e₈)R(e₈) gesetzt (S1) und D₋ als Kompression A L₀ A definiert (S3). Offen blieb dort ausdrücklich:
(a) ob J die einzige zulässige Involution ist, (b) ob die Kompression oder das Schur-Komplement
A L₀ A + A L₀ C (λ − C L₀ C)⁻¹ C L₀ A die richtige Definition ist, (c) ob eine andere Definition den Versatz ½ zu β_sym verschiebt.

## Vorwissen geprüft
- `op2_dirac_nativ_h270/` (H270): J diagonal, +1 auf span{1, e₈}, −1 auf 14 Richtungen; Anteil 7/32; Spektrum der Kompression
  (x − k₈)(x + k₈)(x² − |k|²)⁶; Versatz ½. „Andere Kandidaten im Kommutanten von G: nur Vorzeichen und J selbst geprüft.“
- `bit_spiegel_h272/` (H272, k489/k489c): genau 16 von 128 Vorzeichenmustern sind Spiegel der Feldgleichung (8 Oktonion-Vorzeichenautomorphismen
  mal Totalspiegel L(e₈)); diag J ist dort **keine** Symmetrie der Form Θ L(eᵢ) Θᵀ = ±L(eᵢ).
- `beta_lorentz_h271/` (H271): β_sym gegen ½ als Zahlenfrage (trägt teilweise); hier nicht wiederholt.
- H237 (Kern span{1, e₈}), H247 (Ladung ½ auf dem Kopien-Kreis), H266/H267 (G = −½L(e₈) − R(e₈)).
- Suche nach „Kommutant“ in `notes/`, `wiki/`, `analysis/`: Kommutanten wurden für Kopienplätze (k260), HS3-Kopplung (k302) und Trialität (k275)
  gerechnet, nicht für G auf 𝕊.

## Suchrichtung
Rückwärts: Ziel ist „J bis aufs Vorzeichen eindeutig“. Notwendig dafür ist eine Algebra 𝒜 ⊂ End(𝕊) zulässiger Operatoren, deren einzige
Involutionen ±1, ±J sind. Kandidaten für 𝒜 werden aus dem Bestand erzeugt (Funktionen von G; Kommutant von G; Kommutant von G und
Symmetrien), nicht neue Involutionen geraten.

## Festgeschriebene Erwartungen
Bezeichnungen wie k487: 𝕊 per Cayley–Dickson, L8 = L(e₈), R8 = R(e₈), G = −½L8 − R8, J = −L8R8, C = ½(1+J), A = ½(1−J),
Γᵢ = L(u_θ(eᵢ)), Γ₈ = L8, H(k) = Σ k_μ iΓ_μ.

- **E1:** R8 = L8·J, G = −L8(½ + J). Minimalpolynom von G: (x² + 9/4)(x² + 1/4). **J = −G² − (5/4)·1**, also J ∈ ℝ[G]; dim ℝ[G] = 4;
  ℝ[G] = Algebra aus {L8, R8} ≅ ℂ ⊕ ℂ. Involutionen in ℝ[G]: genau **±1, ±J**.
- **E2:** Kommutant von G allein: Dimension **100** (ℂ ⊕ M₇(ℂ)); sein Zentrum ist ℝ[G] (Dimension 4). Im Kommutanten liegt ein Kontinuum von
  Involutionen; G allein legt J also nur als **zentrale** Involution fest.
- **E3:** Kommutant von G und den 16 Spiegeln aus H272: Dimension **16**, kommutativ (ℂ⁸), genau **256** Involutionen (Vorzeichen je Ebene
  span{eᵢ, e₈₊ᵢ}, i = 0..7). Ihr ungerader Anteil an L₀ hängt nur von der Zahl f der umgeklappten Ebenen ab:
  f(8 − f)/32, also **0, 7/32, 3/8, 15/32, 1/2** für f = 0, 1, 2, 3, 4. Den kleinsten nichttrivialen Anteil 7/32 haben 16 Involutionen (±, je eine
  Ebene), J ist eine davon. **Die kleinste Kopplung zeichnet J nicht aus.**
- **E4:** Die Ableitungen D_{a,b} = [L_a, L_b] + [L_a, R_b] + [R_a, R_b] der Oktonionen, diagonal auf 𝕊 = 𝕆 ⊕ 𝕆e₈ fortgesetzt, sind
  Ableitungen von 𝕊, lassen e₈ fest und vertauschen mit L8, R8, G (Lie-Algebra g₂, Dimension 14). Kommutant von G und g₂: Dimension **4**,
  gleich ℝ[G]. Involutionen: genau **±1, ±J**. L₀ ist unter g₂ kovariant (Impuls dreht mit): [D, Γᵢ] = Σ_j D_{ji} Γ_j, [D, Γ₈] = 0.
- **E5 (Schur/Feshbach):** Für λ² ≠ k₈² gilt mit D_eff(λ) = A H A + A H C (λ − C H C)⁻¹ C H A auf H₋ exakt
  **det₁₄(λ − D_eff(λ)) · (λ² − k₈²) = (λ² − |k|²)⁸**. Die nichtlineare Eigenwertaufgabe D_eff(λ)ψ = λψ hat also nur die Lösungen λ = ±|k|,
  je **8-fach** (D_eff(±|k|) hat den Eigenwert ±|k| mit Vielfachheit 8). Die Moden ±k₈ der Kompression sind **keine** Lösungen der vollen
  Gleichung; die Kompression ist der Grenzfall λ → ∞. C H C = k₈ iL8 mit Eigenwerten ±k₈ (Pol).
- **E6 (Versatz):** S(2π) = −1 auf ganz 𝕊 (Ladungen ½ und 3/2); D_eff^{θ₂}(λ) = S D_eff^{θ₁}(λ) Sᵀ mit S = S(θ₂ − θ₁). Der Versatz ½ gilt
  für Kompression und Schur-Komplement gleichermaßen und für jede der Involutionen aus E3 (alle vertauschen mit S). **Keine andere Wahl
  der Definition oder der Involution im Bestand verschiebt den Versatz.**

## Urteil (fest)
- **trägt:** J ist schon unter „vertauscht mit G“ bis aufs Vorzeichen eindeutig (E2 fiele anders aus als erwartet).
- **trägt teilweise:** J ist eindeutig erst unter einer benannten Zusatzbedingung (E1: Funktion von G bzw. von e₈ allein; E4: g₂-invariant),
  nicht aber mit den Spiegeln der Feldgleichung allein (E3); und E5, E6 treffen zu. Das ist die Erwartung.
- **widerlegt:** auch unter g₂ gibt es weitere Involutionen, oder J ∉ ℝ[G].

Weicht eine der Zahlen in E1–E6 ab, wird das als Abweichung berichtet und nicht umgedeutet.

## Werkzeuge
Python (`k491_test_h274.py`, numerisch, Nullräume über SVD) und Wolfram (`k491b_gegenprobe.wl`, exakt rational: Minimalpolynom,
Nullraum-Dimensionen, Determinantenidentität symbolisch in λ und k). Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE,
kein endlicher Suchablauf).
