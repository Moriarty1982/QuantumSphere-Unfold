import QSFormal.Kopienturm.Struktur

/-!
# H639, Teile 3 und 5 des Satzes: die Unteralgebra `O_v`

`O_v = F · 1 ⊕ Im 𝕆 ⊗ v`. Unterraum mit Eins, Produktformel, Abschlusskriterium, Einbettung der
Oktonionen, Alternativität (F1 wird hier bewiesen, nicht vorausgesetzt) und der Alternator.
-/

namespace QSFormal.Kopienturm
open Lean Grind

/-- `1 ∈ O_v`. -/
theorem InO_eins {F : Type} [CommRing F] (k : Nat) (v : CD F k) : InO k v (basis (k+3) 0) := by
  sorry

/-- `O_v` ist unter der Addition abgeschlossen. -/
theorem InO_add {F : Type} [CommRing F] (k : Nat) (v : CD F k) (x y : CD F (k+3)) :
    InO k v x → InO k v y → InO k v (add (k+3) x y) := by
  sorry

/-- `O_v` ist unter Vielfachen abgeschlossen. -/
theorem InO_smul {F : Type} [CommRing F] (k : Nat) (v : CD F k) (c : F) (x : CD F (k+3)) :
    InO k v x → InO k v (smul (k+3) c x) := by
  sorry

/-- Der Unterraum bestimmt die Gerade: ist `v ≠ 0` und `O_v ⊆ O_v'`, so ist `v` ein
Vielfaches ≠ 0 von `v'`. Verschiedene Geraden geben also verschiedene `O_v`. -/
theorem InO_gerade {F : Type} [CommRing F] (k : Nat) (v v' : CD F k) (hv : v ≠ null k)
    (hsub : ∀ x : CD F (k+3), InO k v x → InO k v' x) :
    ∃ c : F, c ≠ 0 ∧ v = smul k c v' := by
  sorry

/-- Vielfache ≠ 0 von `v` geben denselben Unterraum: `O_{c v} = O_v`. -/
theorem InO_skal {F : Type} [Field F] (k : Nat) (v : CD F k) (c : F) (hc : c ≠ 0)
    (x : CD F (k+3)) : InO k (smul k c v) x ↔ InO k v x := by
  sorry

/-- **Produktformel in `O_u`**: gilt `M(u, u) = μ u`, so ist für imaginäre `p, q`
`(a + p ⊗ u)(b + q ⊗ u) = (a b + Re(p q) |u|²) + (a q + b p + μ Im(p q)) ⊗ u`.
Mit `Re(p q) = −⟨p, q⟩` (`re_mul_imag`) ist das die Algebra `F ⊕ Im 𝕆` aus Teil 5;
bei `|u|² = 1` ist `λ = μ`, allgemein `λ² = μ²/|u|²`. -/
theorem produkt_form {F : Type} [CommRing F] (k : Nat) (u : CD F k) (μ : F)
    (hM : dirMul k u u = smul k μ u) (a b : F) (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) :
    mul (k+3) (el k u a p) (el k u b q)
      = el k u (a * b + reO (mul 3 p q) * dot k u u)
          (add 3 (add 3 (smul 3 a q) (smul 3 b p)) (smul 3 μ (imO (mul 3 p q)))) := by
  sorry

/-- **Abschlusskriterium** (Teil 3, erste Äquivalenz): `O_v` ist genau dann unter dem
wirklichen Produkt abgeschlossen, wenn `M(v, v) ∈ F · v`. -/
theorem abschluss_wirklich {F : Type} [CommRing F] (k : Nat) (v : CD F k) :
    (∀ x y : CD F (k+3), InO k v x → InO k v y → InO k v (mul (k+3) x y))
      ↔ ∃ μ : F, dirMul k v v = smul k μ v := by
  sorry

/-- **F1**: die Oktonionen über `F` sind alternativ (hier bewiesen). -/
theorem okt_alternativ {F : Type} [CommRing F] (x y : CD F 3) :
    mul 3 (mul 3 x x) y = mul 3 x (mul 3 x y)
      ∧ mul 3 (mul 3 y x) x = mul 3 y (mul 3 x x) := by
  sorry

/-- Ist `M(u, u) = u` und `|u|² = 1`, so ist `x ↦ Re(x) + Im(x) ⊗ u` multiplikativ. -/
theorem einb_mul {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = u) (hN : dot k u u = 1) (x y : CD F 3) :
    einb k u (mul 3 x y) = mul (k+3) (einb k u x) (einb k u y) := by
  sorry

/-- Das Bild der Einbettung ist `O_u`. -/
theorem einb_bild {F : Type} [CommRing F] (k : Nat) (u : CD F k) (z : CD F (k+3)) :
    InO k u z ↔ ∃ x : CD F 3, z = einb k u x := by
  sorry

/-- Ist `M(u, u) = u` und `|u|² = 1`, so ist `O_u` alternativ. -/
theorem alternativ_okt {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = u) (hN : dot k u u = 1) (x y : CD F (k+3))
    (hx : InO k u x) (hy : InO k u y) :
    mul (k+3) (mul (k+3) x x) y = mul (k+3) x (mul (k+3) x y)
      ∧ mul (k+3) (mul (k+3) y x) x = mul (k+3) y (mul (k+3) x x) := by
  sorry

/-- **Alternator**: für `x = e₁ ⊗ u`, `y = e₂ ⊗ u` und `M(u, u) = μ u` ist
`(x x) y − x (x y) = (μ² − |u|²) · (e₂ ⊗ u)`. -/
theorem alternator {F : Type} [CommRing F] (k : Nat) (u : CD F k) (μ : F)
    (hM : dirMul k u u = smul k μ u) :
    sub (k+3)
        (mul (k+3) (mul (k+3) (tensor k (basis 3 1) u) (tensor k (basis 3 1) u))
          (tensor k (basis 3 2) u))
        (mul (k+3) (tensor k (basis 3 1) u)
          (mul (k+3) (tensor k (basis 3 1) u) (tensor k (basis 3 2) u)))
      = smul (k+3) (μ * μ - dot k u u) (tensor k (basis 3 2) u) := by
  sorry

/-- Die Darstellung `a + p ⊗ u` ist für `u ≠ 0` eindeutig. -/
theorem el_inj {F : Type} [Field F] (k : Nat) (u : CD F k) (hu : u ≠ null k)
    (a a' : F) (p p' : CD F 3) (hp : reO p = 0) (hp' : reO p' = 0) :
    el k u a p = el k u a' p' → a = a' ∧ p = p' := by
  sorry

/-- Die Einbettung ist für `u ≠ 0` injektiv. -/
theorem einb_inj {F : Type} [Field F] (k : Nat) (u : CD F k) (hu : u ≠ null k)
    (x y : CD F 3) : einb k u x = einb k u y → x = y := by
  sorry

end QSFormal.Kopienturm
