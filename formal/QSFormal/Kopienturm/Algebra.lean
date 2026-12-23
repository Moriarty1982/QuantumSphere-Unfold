import QSFormal.Kopienturm.Struktur

/-!
# H639, Teile 3 und 5 des Satzes: die Unteralgebra `O_v`

`O_v = F · 1 ⊕ Im 𝕆 ⊗ v`. Unterraum mit Eins, Produktformel, Abschlusskriterium, Einbettung der
Oktonionen, Alternativität (F1 wird hier bewiesen, nicht vorausgesetzt) und der Alternator.
-/

namespace QSFormal.Kopienturm
open Lean Grind

attribute [local instance] gesetzeR_von_ring

private theorem reO_add {F : Type} [CommRing F] (p q : CD F 3) :
    reO (add 3 p q) = reO p + reO q := koord_add 3 p q 0

private theorem reO_smul {F : Type} [CommRing F] (c : F) (p : CD F 3) :
    reO (smul 3 c p) = c * reO p := koord_smul 3 c p 0

private theorem koord_reellO {F : Type} [CommRing F] (c : F) (i : Nat) (hi : i < 8) :
    koord 3 (reellO c) i = if i = 0 then c else 0 := by
  match i, hi with
  | 0, _ => rfl
  | 1, _ => rfl
  | 2, _ => rfl
  | 3, _ => rfl
  | 4, _ => rfl
  | 5, _ => rfl
  | 6, _ => rfl
  | 7, _ => rfl

private theorem tensor_eq_el {F : Type} [CommRing F] (k : Nat) (v : CD F k) (p : CD F 3) :
    tensor k p v = el k v 0 p := by
  unfold el
  cd_linear

private theorem reell_tensor {F : Type} [CommRing F] (k : Nat) (c d : F) :
    tensor k (reellO c) (smul k d (basis k 0)) = smul (k+3) (c * d) (basis (k+3) 0) := by
  apply koord_ext_block
  intro b hb i hi
  have h8 := block_lt k b i hb hi
  rw [koord_tensor_block k _ _ b i hi, koord_smul, koord_smul, koord_basis (α := F) k 0 b hb,
    koord_basis (α := F) (k+3) 0 _ h8, koord_reellO c i hi]
  have e : (8 * b + i = 0) ↔ (b = 0 ∧ i = 0) := by omega
  simp only [e]
  by_cases h1 : b = 0 <;> by_cases h2 : i = 0 <;>
    simp only [h1, h2, and_true, and_false, ↓reduceIte] <;> grind

private theorem reell_null_tensor {F : Type} [CommRing F] (k : Nat) (x : CD F (k+3))
    (w : CD F k) : add (k+3) x (tensor k (reellO 0) w) = x := by
  apply koord_ext_block
  intro b hb i hi
  rw [koord_add, koord_tensor_block k _ _ b i hi, koord_reellO 0 i hi]
  split <;> grind

section Fest
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

private theorem e1e1 {F : Type} [CommRing F] :
    mul 3 (basis (α := F) 3 1) (basis 3 1) = reellO (-1) := by
  simp [basis, ofFn, mul, add, sub, neg, conj, reellO, Prod.mk.injEq]
  try (and_intros <;> grind)

private theorem e1e2 {F : Type} [CommRing F] :
    mul 3 (basis (α := F) 3 1) (basis 3 2) = basis 3 3 := by
  simp [basis, ofFn, mul, add, sub, neg, conj, Prod.mk.injEq]
  try (and_intros <;> grind)

private theorem e1e3 {F : Type} [CommRing F] :
    mul 3 (basis (α := F) 3 1) (basis 3 3) = neg 3 (basis 3 2) := by
  simp [basis, ofFn, mul, add, sub, neg, conj, Prod.mk.injEq]
  try (and_intros <;> grind)

private theorem reO_e {F : Type} [CommRing F] :
    reO (basis (α := F) 3 1) = 0 ∧ reO (basis (α := F) 3 2) = 0
      ∧ reO (basis (α := F) 3 3) = 0 := ⟨rfl, rfl, rfl⟩

private theorem imO_e3 {F : Type} [CommRing F] : imO (basis (α := F) 3 3) = basis 3 3 := rfl

private theorem imO_neg_e2 {F : Type} [CommRing F] :
    imO (neg 3 (basis (α := F) 3 2)) = neg 3 (basis 3 2) := by
  simp [basis, ofFn, imO, neg, Prod.mk.injEq]
  try (and_intros <;> grind)

private theorem reO_neg_e2 {F : Type} [CommRing F] : reO (neg 3 (basis (α := F) 3 2)) = 0 := by
  show -(0 : F) = 0
  grind

private theorem imO_reell {F : Type} [CommRing F] (c : F) : imO (reellO c) = null 3 := rfl

private theorem reO_reell {F : Type} [CommRing F] (c : F) : reO (reellO c) = c := rfl

private theorem reO_mul {F : Type} [CommRing F] (x y : CD F 3) :
    reO (mul 3 x y) = reO x * reO y + reO (mul 3 (imO x) (imO y)) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  obtain ⟨⟨⟨y0, y1⟩, ⟨y2, y3⟩⟩, ⟨⟨y4, y5⟩, ⟨y6, y7⟩⟩⟩ := y
  simp only [reO, imO, mul, add, sub, neg, conj]
  grind

private theorem imO_mul {F : Type} [CommRing F] (x y : CD F 3) :
    imO (mul 3 x y)
      = add 3 (add 3 (smul 3 (reO x) (imO y)) (smul 3 (reO y) (imO x)))
          (smul 3 1 (imO (mul 3 (imO x) (imO y)))) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  obtain ⟨⟨⟨y0, y1⟩, ⟨y2, y3⟩⟩, ⟨⟨y4, y5⟩, ⟨y6, y7⟩⟩⟩ := y
  simp only [reO, imO, mul, add, sub, neg, conj, smul, Prod.mk.injEq]
  and_intros <;> grind

private theorem zerlege {F : Type} [CommRing F] (a : F) (p : CD F 3) (hp : reO p = 0) :
    reO (add 3 (reellO a) p) = a ∧ imO (add 3 (reellO a) p) = p := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  simp only [reO] at hp
  simp only [reO, imO, reellO, add, Prod.mk.injEq]
  and_intros <;> grind

end Fest

/-- `1 ∈ O_v`. -/
theorem InO_eins {F : Type} [CommRing F] (k : Nat) (v : CD F k) : InO k v (basis (k+3) 0) := by
  refine ⟨1, null 3, koord_null 3 0, ?_⟩
  unfold el
  cd_linear

/-- `O_v` ist unter der Addition abgeschlossen. -/
theorem InO_add {F : Type} [CommRing F] (k : Nat) (v : CD F k) (x y : CD F (k+3)) :
    InO k v x → InO k v y → InO k v (add (k+3) x y) := by
  rintro ⟨a, p, hp, rfl⟩ ⟨b, q, hq, rfl⟩
  refine ⟨a + b, add 3 p q, ?_, ?_⟩
  · rw [reO_add, hp, hq]; grind
  · unfold el
    cd_linear

/-- `O_v` ist unter Vielfachen abgeschlossen. -/
theorem InO_smul {F : Type} [CommRing F] (k : Nat) (v : CD F k) (c : F) (x : CD F (k+3)) :
    InO k v x → InO k v (smul (k+3) c x) := by
  rintro ⟨a, p, hp, rfl⟩
  refine ⟨c * a, smul 3 c p, ?_, ?_⟩
  · rw [reO_smul, hp]; grind
  · unfold el
    cd_linear

/-- Der Unterraum bestimmt die Gerade: ist `v ≠ 0` und `O_v ⊆ O_v'`, so ist `v` ein
Vielfaches ≠ 0 von `v'`. Verschiedene Geraden geben also verschiedene `O_v`. -/
theorem InO_gerade {F : Type} [CommRing F] (k : Nat) (v v' : CD F k) (hv : v ≠ null k)
    (hsub : ∀ x : CD F (k+3), InO k v x → InO k v' x) :
    ∃ c : F, c ≠ 0 ∧ v = smul k c v' := by
  obtain ⟨a', p', _, h⟩ := hsub (tensor k (basis 3 1) v)
    ⟨0, basis 3 1, (reO_e (F := F)).1, tensor_eq_el k v _⟩
  have hv' : v = smul k (koord 3 p' 1) v' := by
    apply koord_ext
    intro b hb
    have h1 : (1 : Nat) < 8 := by omega
    have h8 := block_lt k b 1 hb h1
    have := congrArg (fun x => koord (k+3) x (8 * b + 1)) h
    have e : ¬ (8 * b + 1 = 0) := by omega
    have he : koord 3 (basis (α := F) 3 1) 1 = 1 := koord_basis (α := F) 3 1 1 (by decide)
    simp only [el, koord_add, koord_smul, koord_basis (α := F) (k+3) 0 _ h8,
      koord_tensor_block k _ _ b 1 h1, e, ↓reduceIte, he] at this
    rw [koord_smul]
    grind
  refine ⟨koord 3 p' 1, ?_, hv'⟩
  intro hc
  apply hv
  rw [hv', hc]
  cd_linear

/-- Vielfache ≠ 0 von `v` geben denselben Unterraum: `O_{c v} = O_v`. -/
theorem InO_skal {F : Type} [Field F] (k : Nat) (v : CD F k) (c : F) (hc : c ≠ 0)
    (x : CD F (k+3)) : InO k (smul k c v) x ↔ InO k v x := by
  constructor
  · rintro ⟨a, p, hp, rfl⟩
    refine ⟨a, smul 3 c p, ?_, ?_⟩
    · rw [reO_smul, hp]; grind
    · unfold el
      cd_linear
  · rintro ⟨a, p, hp, rfl⟩
    refine ⟨a, smul 3 c⁻¹ p, ?_, ?_⟩
    · rw [reO_smul, hp]; grind
    · have h1 : c * c⁻¹ = 1 := Field.mul_inv_cancel hc
      unfold el
      cd_linear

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
  have h1 : ∀ y : CD F (k+3), mul (k+3) (smul (k+3) a (basis (k+3) 0)) y = smul (k+3) a y := by
    intro y
    rw [(smul_mul a (k+3) _ _).1, (eins_mul (k+3) y).1]
  have h2 : ∀ x : CD F (k+3), mul (k+3) x (smul (k+3) b (basis (k+3) 0)) = smul (k+3) b x := by
    intro x
    rw [(smul_mul b (k+3) _ _).2, (eins_mul (k+3) x).2]
  unfold el
  rw [mul_add_links, mul_add_rechts, mul_add_rechts, h1, h1, h2,
    struktur_allgemein k p q hp hq, hM, kern_diag, reell_tensor]
  cd_linear

/-- **Abschlusskriterium** (Teil 3, erste Äquivalenz): `O_v` ist genau dann unter dem
wirklichen Produkt abgeschlossen, wenn `M(v, v) ∈ F · v`. -/
theorem abschluss_wirklich {F : Type} [CommRing F] (k : Nat) (v : CD F k) :
    (∀ x y : CD F (k+3), InO k v x → InO k v y → InO k v (mul (k+3) x y))
      ↔ ∃ μ : F, dirMul k v v = smul k μ v := by
  constructor
  · intro h
    obtain ⟨he1, he2, he3⟩ := reO_e (F := F)
    obtain ⟨a, p, _, hxy⟩ := h _ _ ⟨0, basis 3 1, he1, tensor_eq_el k v _⟩
      ⟨0, basis 3 2, he2, tensor_eq_el k v _⟩
    rw [struktur_allgemein k _ _ he1 he2, e1e2, he3, imO_e3, reell_null_tensor] at hxy
    refine ⟨koord 3 p 3, ?_⟩
    apply koord_ext
    intro b hb
    have h3 : (3 : Nat) < 8 := by omega
    have h8 := block_lt k b 3 hb h3
    have := congrArg (fun x => koord (k+3) x (8 * b + 3)) hxy
    have e : ¬ (8 * b + 3 = 0) := by omega
    have he : koord 3 (basis (α := F) 3 3) 3 = 1 := koord_basis (α := F) 3 3 3 (by decide)
    simp only [el, koord_add, koord_smul, koord_basis (α := F) (k+3) 0 _ h8,
      koord_tensor_block k _ _ b 3 h3, e, ↓reduceIte, he] at this
    rw [koord_smul]
    grind
  · rintro ⟨μ, hM⟩ x y ⟨a, p, hp, rfl⟩ ⟨b, q, hq, rfl⟩
    rw [produkt_form k v μ hM a b p q hp hq]
    refine ⟨_, _, ?_, rfl⟩
    have h0 : reO (imO (mul 3 p q)) = 0 := rfl
    rw [reO_add, reO_add, reO_smul, reO_smul, reO_smul, hp, hq, h0]
    grind

section Okt
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

/-- **F1**: die Oktonionen über `F` sind alternativ (hier bewiesen). -/
theorem okt_alternativ {F : Type} [CommRing F] (x y : CD F 3) :
    mul 3 (mul 3 x x) y = mul 3 x (mul 3 x y)
      ∧ mul 3 (mul 3 y x) x = mul 3 y (mul 3 x x) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  obtain ⟨⟨⟨y0, y1⟩, ⟨y2, y3⟩⟩, ⟨⟨y4, y5⟩, ⟨y6, y7⟩⟩⟩ := y
  simp only [mul, add, sub, neg, conj, Prod.mk.injEq]
  and_intros <;> grind

end Okt

/-- Ist `M(u, u) = u` und `|u|² = 1`, so ist `x ↦ Re(x) + Im(x) ⊗ u` multiplikativ. -/
theorem einb_mul {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = u) (hN : dot k u u = 1) (x y : CD F 3) :
    einb k u (mul 3 x y) = mul (k+3) (einb k u x) (einb k u y) := by
  have hM' : dirMul k u u = smul k 1 u := by
    rw [hM]
    cd_linear
  have h0 : ∀ z : CD F 3, reO (imO z) = 0 := fun _ => rfl
  unfold einb
  rw [produkt_form k u 1 hM' _ _ _ _ (h0 x) (h0 y), hN, reO_mul x y, imO_mul x y]
  congr 1
  grind

/-- Das Bild der Einbettung ist `O_u`. -/
theorem einb_bild {F : Type} [CommRing F] (k : Nat) (u : CD F k) (z : CD F (k+3)) :
    InO k u z ↔ ∃ x : CD F 3, z = einb k u x := by
  constructor
  · rintro ⟨a, p, hp, rfl⟩
    refine ⟨add 3 (reellO a) p, ?_⟩
    unfold einb
    rw [(zerlege a p hp).1, (zerlege a p hp).2]
  · rintro ⟨x, rfl⟩
    exact ⟨reO x, imO x, rfl, rfl⟩

/-- Ist `M(u, u) = u` und `|u|² = 1`, so ist `O_u` alternativ. -/
theorem alternativ_okt {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = u) (hN : dot k u u = 1) (x y : CD F (k+3))
    (hx : InO k u x) (hy : InO k u y) :
    mul (k+3) (mul (k+3) x x) y = mul (k+3) x (mul (k+3) x y)
      ∧ mul (k+3) (mul (k+3) y x) x = mul (k+3) y (mul (k+3) x x) := by
  obtain ⟨x', rfl⟩ := (einb_bild k u x).1 hx
  obtain ⟨y', rfl⟩ := (einb_bild k u y).1 hy
  simp only [← einb_mul k u hM hN]
  exact ⟨congrArg _ (okt_alternativ x' y').1, congrArg _ (okt_alternativ x' y').2⟩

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
  obtain ⟨he1, he2, he3⟩ := reO_e (F := F)
  have hxx : mul (k+3) (tensor k (basis 3 1) u) (tensor k (basis 3 1) u)
      = smul (k+3) (-1 * dot k u u) (basis (k+3) 0) := by
    rw [struktur_allgemein k _ _ he1 he1, e1e1, imO_reell, reO_reell, kern_diag, reell_tensor]
    cd_linear
  have hxy : mul (k+3) (tensor k (basis 3 1) u) (tensor k (basis 3 2) u)
      = tensor k (basis 3 3) (smul k μ u) := by
    rw [struktur_allgemein k _ _ he1 he2, e1e2, he3, imO_e3, reell_null_tensor, hM]
  have hM2 : dirMul k u (smul k μ u) = smul k μ (smul k μ u) := by
    rw [dirMul_symm, dirMul_smul, hM]
  have hxz : mul (k+3) (tensor k (basis 3 1) u) (tensor k (basis 3 3) (smul k μ u))
      = tensor k (neg 3 (basis 3 2)) (smul k μ (smul k μ u)) := by
    rw [struktur_allgemein k _ _ he1 he3, e1e3, reO_neg_e2, imO_neg_e2, reell_null_tensor, hM2]
  rw [hxx, hxy, hxz, (smul_mul _ (k+3) _ _).1, (eins_mul (k+3) _).1]
  cd_linear

/-- Die Darstellung `a + p ⊗ u` ist für `u ≠ 0` eindeutig. -/
theorem el_inj {F : Type} [Field F] (k : Nat) (u : CD F k) (hu : u ≠ null k)
    (a a' : F) (p p' : CD F 3) (hp : reO p = 0) (hp' : reO p' = 0) :
    el k u a p = el k u a' p' → a = a' ∧ p = p' := by
  intro h
  have ha : a = a' := by
    have h8 : (0 : Nat) < 2^(k+3) := Nat.two_pow_pos _
    have := congrArg (fun x => koord (k+3) x (8 * 0 + 0)) h
    have h0 : (0 : Nat) < 8 := by omega
    have r : koord 3 p 0 = 0 := hp
    have r' : koord 3 p' 0 = 0 := hp'
    have e : 8 * 0 + 0 = 0 := rfl
    simp only [el, koord_add, koord_smul, koord_tensor_block k _ _ 0 0 h0] at this
    simp only [e, koord_basis (α := F) (k+3) 0 0 h8, r, r', ↓reduceIte] at this
    grind
  refine ⟨ha, ?_⟩
  have hb : ∃ b, b < 2^k ∧ koord k u b ≠ 0 := by
    apply Classical.byContradiction
    intro hn
    apply hu
    apply koord_ext
    intro i hi
    rw [koord_null]
    apply Classical.byContradiction
    intro hne
    exact hn ⟨i, hi, hne⟩
  obtain ⟨b, hb, hne⟩ := hb
  apply koord_ext
  intro c hc
  have hc8 : c < 8 := hc
  by_cases h0 : c = 0
  · subst h0
    exact (show koord 3 p 0 = 0 from hp).trans (show koord 3 p' 0 = 0 from hp').symm
  · have h8 := block_lt k b c hb hc8
    have := congrArg (fun x => koord (k+3) x (8 * b + c)) h
    have e : ¬ (8 * b + c = 0) := by omega
    simp only [el, koord_add, koord_smul, koord_basis (α := F) (k+3) 0 _ h8,
      koord_tensor_block k _ _ b c hc8, e, ↓reduceIte] at this
    grind

/-- Die Einbettung ist für `u ≠ 0` injektiv. -/
theorem einb_inj {F : Type} [Field F] (k : Nat) (u : CD F k) (hu : u ≠ null k)
    (x y : CD F 3) : einb k u x = einb k u y → x = y := by
  intro h
  have h0 : ∀ z : CD F 3, reO (imO z) = 0 := fun _ => rfl
  obtain ⟨h1, h2⟩ := el_inj k u hu _ _ _ _ (h0 x) (h0 y) h
  have hz : ∀ z : CD F 3, z = add 3 (reellO (reO z)) (imO z) := by
    intro z
    apply koord_ext
    intro i hi
    have hi8 : i < 8 := hi
    have him : koord 3 (imO z) i = if i = 0 then 0 else koord 3 z i := by
      match i, hi8 with
      | 0, _ => rfl
      | 1, _ => rfl
      | 2, _ => rfl
      | 3, _ => rfl
      | 4, _ => rfl
      | 5, _ => rfl
      | 6, _ => rfl
      | 7, _ => rfl
    have hre : reO z = koord 3 z 0 := rfl
    rw [koord_add, koord_reellO _ i hi8, him, hre]
    split
    · next h => subst h; grind
    · grind
  rw [hz x, hz y, h1, h2]

end QSFormal.Kopienturm
