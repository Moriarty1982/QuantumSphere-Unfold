import QSFormal.Kopienturm.Struktur

/-!
# H639, Teile 1 und 2 des Satzes: die Vorzeichenformel und P1 für jede Stufe

Über `Int`, auf der Basis. Stufe `n = k + 3`, Blöcke `a, b < 2^k`.
-/

namespace QSFormal.Kopienturm

/-- **Vorzeichenformel**: `M_n(f_a, f_b) = (−1)^{|a ∨ b|} f_{a ⊕ b}` in jeder Stufe. -/
theorem dirMul_basis_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    dirMul k (e k a) (e k b) = smul k ((-1 : Int) ^ bits k (a ||| b)) (e k (a ^^^ b)) := by
  sorry

/-- Für `k ≤ 8` stimmt `bits k` mit der bisherigen Zählung `popcount` überein. -/
theorem bits_eq_popcount (k a : Nat) (hk : k ≤ 8) (ha : a < 2^k) : bits k a = popcount a := by
  sorry

/-- `e_i ⊗ f_a` ist der Basisvektor `e_{8a+i}` der Stufe `k + 3`. -/
theorem ef_basis_alle (k i a : Nat) (ha : a < 2^k) (hi : i < 8) :
    ef k i a = e (k+3) (8*a+i) := by
  sorry

/-- **P1 (a) für jede Stufe**: das wirkliche Produkt `(e_i ⊗ f_a)(e_j ⊗ f_b)` für `i ≠ j`. -/
theorem p1a_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    ∀ i ∈ imag, ∀ j ∈ imag, i ≠ j → StrukturAk k a b i j := by
  sorry

/-- **P1 (c) für jede Stufe**: `(e₁ ⊗ f_a)(e₁ ⊗ f_b)` liegt im Kern, ist für `a = b` gleich
`−e₀` und sonst schiefsymmetrisch. (P1 (b) ist `p1b` und gilt schon für jede Stufe.) -/
theorem p1c_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) : StrukturC k a b := by
  sorry

end QSFormal.Kopienturm
