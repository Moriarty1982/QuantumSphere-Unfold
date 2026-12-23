import QSFormal.Kopienturm.Grund

/-!
# H639, Teil 1 des Satzes: Bilinearität, Strukturformel, Symmetrie von `M_n`, `K_n(v, v) = |v|² f₀`

Über jedem kommutativen Ring `F`, für jede Stufe.
-/

namespace QSFormal.Kopienturm
open Lean Grind

/-- `e₀` ist beidseitige Eins des Turms. -/
theorem eins_mul {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n (basis n 0) x = x ∧ mul n x (basis n 0) = x := by
  sorry

/-- Das Produkt des Turms ist additiv im ersten Argument. -/
theorem mul_add_links {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n (add n x y) z = add n (mul n x z) (mul n y z) := by
  sorry

/-- Das Produkt des Turms ist additiv im zweiten Argument. -/
theorem mul_add_rechts {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n x (add n y z) = add n (mul n x y) (mul n x z) := by
  sorry

/-- `M_n` ist symmetrisch. -/
theorem dirMul_symm {F : Type} [CommRing F] (k : Nat) (v w : CD F k) :
    dirMul k v w = dirMul k w v := by
  sorry

/-- `M_n` ist additiv im ersten Argument. -/
theorem dirMul_add {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    dirMul k (add k u v) w = add k (dirMul k u w) (dirMul k v w) := by
  sorry

/-- `M_n` ist homogen im ersten Argument. -/
theorem dirMul_smul {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    dirMul k (smul k c v) w = smul k c (dirMul k v w) := by
  sorry

/-- `K_n(v, v) = |v|² f₀`. -/
theorem kern_diag {F : Type} [CommRing F] (k : Nat) (v : CD F k) :
    kern k v v = smul k (dot k v v) (basis k 0) := by
  sorry

/-- Polarisation: `K_n(v, w) + K_n(w, v) = 2 ⟨v, w⟩ f₀`. -/
theorem kern_polar {F : Type} [CommRing F] (k : Nat) (v w : CD F k) :
    add k (kern k v w) (kern k w v) = smul k (2 * dot k v w) (basis k 0) := by
  sorry

/-- Für imaginäre Oktonionen ist `Re(p q) = −⟨p, q⟩`. -/
theorem re_mul_imag {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    reO (mul 3 p q) = -(dot 3 p q) := by
  sorry

/-- **Strukturformel** für jede Stufe und beliebige imaginäre Oktonionen `p, q`:
`(p ⊗ v)(q ⊗ w) = Im(p q) ⊗ M_n(v, w) + Re(p q) · (1 ⊗ K_n(v, w))`.
Mit `Re(p q) = −⟨p, q⟩` und `Im(p q) = p × q` ist das Teil 1 des Satzes. -/
theorem struktur_allgemein {F : Type} [CommRing F] (k : Nat) (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) (v w : CD F k) :
    mul (k+3) (tensor k p v) (tensor k q w)
      = add (k+3) (tensor k (imO (mul 3 p q)) (dirMul k v w))
          (tensor k (reellO (reO (mul 3 p q))) (kern k v w)) := by
  sorry

end QSFormal.Kopienturm
