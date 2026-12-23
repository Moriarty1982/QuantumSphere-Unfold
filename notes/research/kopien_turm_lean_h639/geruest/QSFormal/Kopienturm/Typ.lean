import QSFormal.Kopienturm.Zaehlsatz

/-!
# H639, Teil 5 des Satzes: der Typ der Kopien

Über einem Körper `F` mit `h = 1/2`, `w = √3`. „Charakteristik 0“ heißt hier:
`(n : F) ≠ 0` für jede natürliche Zahl `n > 0`.
-/

namespace QSFormal.Kopienturm
open Lean Grind

-- Die kanonische Abbildung `Nat → F` eines Halbrings, für die Schreibweise `((r : Nat) : F)`.
attribute [local instance] Semiring.natCast

/-- Für `r = R` ist das Idempotent normiert: `M(u, u) = u` und `|u|² = 1`. -/
theorem okt_kopie {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j) :
    dirMul (j+1) (loesung h w 1 j t) (loesung h w 1 j t) = loesung h w 1 j t
      ∧ dot (j+1) (loesung h w 1 j t) (loesung h w 1 j t) = 1 := by
  sorry

/-- **`r = R` ⇒ `O_u ≅ 𝕆`**: die Einbettung ist multiplikativ, injektiv und hat Bild `O_u`. -/
theorem okt_kopie_iso {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j) :
    (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) (mul 3 x y)
        = mul (j+1+3) (einb (j+1) (loesung h w 1 j t) x) (einb (j+1) (loesung h w 1 j t) y))
      ∧ (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) x = einb (j+1) (loesung h w 1 j t) y
          → x = y)
      ∧ (∀ z : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) z
          ↔ ∃ x : CD F 3, z = einb (j+1) (loesung h w 1 j t) x) := by
  sorry

/-- **`r = R` ⇒ alternativ.** -/
theorem okt_kopie_alternativ {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j)
    (x y : CD F (j+1+3)) (hx : InO (j+1) (loesung h w 1 j t) x)
    (hy : InO (j+1) (loesung h w 1 j t) y) :
    mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
      ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x) := by
  sorry

/-- **`r < R` ⇒ nicht alternativ** (in Charakteristik 0). -/
theorem nicht_alternativ {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hμ : μ ≠ 0) (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) (hr : anzahlNN j t < 2 ^ j) :
    ∃ x y : CD F (j+1+3), InO (j+1) (loesung h w μ j t) x ∧ InO (j+1) (loesung h w μ j t) y
      ∧ mul (j+1+3) (mul (j+1+3) x x) y ≠ mul (j+1+3) x (mul (j+1+3) x y) := by
  sorry

/-- **Alternativ genau für `r = R`** (in Charakteristik 0). -/
theorem alternativ_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) :
    (∀ x y : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
        mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
          ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x))
      ↔ anzahlNN j t = 2 ^ j := by
  sorry

/-- **Gleiches `r` ⇒ isomorph**: bei gleichem `r` haben `O_u` und `O_u'` in den Koordinaten
`(a, p) ↦ a + p ⊗ u` dieselbe Multiplikationstafel. Mit `el_inj` ist `a + p ⊗ u ↦ a + p ⊗ u'`
ein Isomorphismus. -/
theorem iso_gleiches_r {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t t' : CD T4 j) (hr : anzahlNN j t = anzahlNN j t')
    (a b : F) (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    ∃ (c : F) (s : CD F 3), reO s = 0
      ∧ mul (j+1+3) (el (j+1) (loesung h w 1 j t) a p) (el (j+1) (loesung h w 1 j t) b q)
          = el (j+1) (loesung h w 1 j t) c s
      ∧ mul (j+1+3) (el (j+1) (loesung h w 1 j t') a p) (el (j+1) (loesung h w 1 j t') b q)
          = el (j+1) (loesung h w 1 j t') c s := by
  sorry

/-- **Isomorph ⇒ gleiches `r`** (in Charakteristik 0): gibt es eine auf `O_u` additive,
homogene, multiplikative und injektive Abbildung mit Bild `O_u'`, so ist `r = r'`.
`λ² = R/r` ist also eine Invariante des Isomorphietyps. -/
theorem iso_nur_gleiches_r {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j)
    (φ : CD F (j+1+3) → CD F (j+1+3))
    (hadd : ∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
      φ (add (j+1+3) x y) = add (j+1+3) (φ x) (φ y))
    (hsm : ∀ (c : F) x, InO (j+1) (loesung h w 1 j t) x →
      φ (smul (j+1+3) c x) = smul (j+1+3) c (φ x))
    (hmul : ∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
      φ (mul (j+1+3) x y) = mul (j+1+3) (φ x) (φ y))
    (hbild : ∀ x, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t') (φ x))
    (hinj : ∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
      φ x = φ y → x = y)
    (hsurj : ∀ y, InO (j+1) (loesung h w 1 j t') y →
      ∃ x, InO (j+1) (loesung h w 1 j t) x ∧ φ x = y) :
    anzahlNN j t = anzahlNN j t' := by
  sorry

end QSFormal.Kopienturm
