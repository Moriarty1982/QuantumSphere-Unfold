import QSFormal.Turmsaetze.Basis

/-!
# Morenos Satz über alternative Elemente einer Verdopplung (Theoremlet v5-r158.3, Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-- **Lemma v5-r158.4 (a)**: `⟨xy, z⟩ = ⟨y, x̄z⟩ = ⟨x, zȳ⟩`. -/
theorem adjungierte {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    dot n (mul n x y) z = dot n y (mul n (conj n x) z)
      ∧ dot n (mul n x y) z = dot n x (mul n z (conj n y)) := by
  sorry

/-- **Lemma v5-r158.5 (a)**: das flexible Gesetz `(xy)x = x(yx)` auf jeder Stufe. -/
theorem flexibel {F : Type} [CommRing F] (n : Nat) (x y : CD F n) :
    mul n (mul n x y) x = mul n x (mul n y x) := by
  sorry

/-- **Lemma v5-r158.5 (b)**: `(x, y, z) = −(z, y, x)`. -/
theorem assoz_antisymm {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    assoz n x y z = neg n (assoz n z y x) := by
  sorry

/-- **Theoremlet v5-r158.3 (A), Richtung „⇒“**: ist `(a, b)` mit reinen `a, b` ein alternatives
Element von `A_{n+1}`, `n ≥ 3`, so sind `a` und `b` alternative Elemente von `A_n` und linear
abhängig. -/
theorem moreno_hin {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (hab : AltEl (n+1) (paar n a b)) :
    AltEl n a ∧ AltEl n b ∧ LinAbh n a b := by
  sorry

/-- **Theoremlet v5-r158.3 (A), Richtung „⇐“**: sind die reinen `a, b` alternative Elemente von
`A_n` und linear abhängig, so ist `(a, b)` ein alternatives Element von `A_{n+1}`. -/
theorem moreno_rueck {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (haa : AltEl n a) (hbb : AltEl n b) (hab : LinAbh n a b) :
    AltEl (n+1) (paar n a b) := by
  sorry

/-- **Theoremlet v5-r158.3 (A)**. -/
theorem moreno_A {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b) :
    AltEl (n+1) (paar n a b) ↔ (AltEl n a ∧ AltEl n b ∧ LinAbh n a b) := by
  sorry

/-- **Theoremlet v5-r158.3 (B)**: sind `a, b` rein in `A_n`, `n ≥ 3`, und ist `(a, x, b) = 0`
für alle `x`, so sind `a` und `b` linear abhängig. -/
theorem moreno_B {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (h : ∀ x : CD F n, assoz n a x b = null n) :
    LinAbh n a b := by
  sorry

end QSFormal.Kopienturm
