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
attribute [local instance] gesetzeR_von_ring

private theorem eins_smul_vek {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n (1 : F) x = x := by
  apply koord_ext; intro i _; rw [koord_smul]; grind

private theorem zwei_pow_einheit {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) :
    ∀ j : Nat, (2 : F) ^ j * h ^ j = 1
  | 0 => by grind
  | j+1 => by
    have := zwei_pow_einheit h2 j
    grind

private theorem cast_zwei_pow {F : Type} [CommRing F] (j : Nat) :
    ((2 ^ j : Nat) : F) = (2 : F) ^ j := by
  rw [Semiring.natCast_pow]
  have : ((2 : Nat) : F) = 2 := (Semiring.ofNat_eq_natCast 2).symm
  rw [this]

private theorem loesung_ne_null {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hμ : μ ≠ 0)
    (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) : loesung h w μ j t ≠ null (j+1) :=
  fun e => ht ((loesung_null_iff h2 hμ j t).mp e)

private theorem tupel_ne_null (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j) :
    t ≠ nullT j := by
  intro e
  have h0 : anzahlNN j t = 0 := (anzahlNN_null j t).mpr e
  have := Nat.two_pow_pos j
  omega

private theorem reO_basis {F : Type} [CommRing F] (i : Nat) (hi : 0 ≠ i) :
    reO (basis (α := F) 3 i) = 0 := by
  show koord 3 (basis (α := F) 3 i) 0 = 0
  rw [koord_basis (α := F) 3 i 0 (by omega)]
  simp only [hi, ↓reduceIte]

private theorem InO_tensor {F : Type} [CommRing F] (k : Nat) (u : CD F k) (p : CD F 3)
    (hp : reO p = 0) : InO k u (tensor k p u) := by
  refine ⟨0, p, hp, ?_⟩
  unfold el
  cd_linear

private theorem okt_im_null {F : Type} [CommRing F] (p q s : CD F 3) :
    add 3 (add 3 (smul 3 (0 : F) q) (smul 3 (0 : F) p)) (smul 3 (1 : F) s) = s := by
  cd_linear

private theorem el_null {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c : F) :
    smul (k+3) c (basis (k+3) 0) = el k u c (null 3) := by
  unfold el
  cd_linear

private theorem el_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (a b : F) (p q : CD F 3) :
    add (k+3) (el k u a p) (el k u b q) = el k u (a + b) (add 3 p q) := by
  unfold el
  cd_linear

private theorem el_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c a : F) (p : CD F 3) :
    smul (k+3) c (el k u a p) = el k u (c * a) (smul 3 c p) := by
  unfold el
  cd_linear

private theorem reO_null {F : Type} [CommRing F] : reO (null (α := F) 3) = 0 :=
  koord_null (α := F) 3 0

private theorem reO_smul {F : Type} [CommRing F] (c : F) (p : CD F 3) (hp : reO p = 0) :
    reO (smul 3 c p) = 0 := by
  have hp0 : koord 3 p 0 = 0 := hp
  show koord 3 (smul 3 c p) 0 = 0
  rw [koord_smul, hp0]; grind

private theorem reO_add {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    reO (add 3 p q) = 0 := by
  have hp0 : koord 3 p 0 = 0 := hp
  have hq0 : koord 3 q 0 = 0 := hq
  show koord 3 (add 3 p q) 0 = 0
  rw [koord_add, hp0, hq0]; grind

private theorem reO_imO {F : Type} [CommRing F] (p : CD F 3) : reO (imO p) = 0 := rfl

private theorem vielfaches_null {F : Type} [Field F] (n : Nat) (c : F) (x : CD F n)
    (h : smul n c x = null n) (hx : x ≠ null n) : c = 0 := by
  refine Classical.byContradiction fun hc => hx ?_
  apply koord_ext
  intro i _
  have hk := congrArg (fun z => koord n z i) h
  simp only [koord_smul, koord_null] at hk
  rw [koord_null]
  rcases Field.of_mul_eq_zero hk with h' | h'
  · exact absurd h' hc
  · exact h'

section Fest
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

private theorem okt_imO_eq {F : Type} [CommRing F] (x : CD F 3) (hx : reO x = 0) : imO x = x := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := x
  simp only [reO] at hx
  simp only [imO, Prod.mk.injEq]
  and_intros <;> grind

private theorem okt_pp {F : Type} [CommRing F] (p : CD F 3) (hp : reO p = 0) :
    mul 3 p p = smul 3 (-(dot 3 p p)) (basis 3 0)
      ∧ imO (mul 3 p p) = null 3 := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  have hb : basis (α := F) 3 0 = (((1, 0), (0, 0)), ((0, 0), (0, 0))) := rfl
  simp only [reO] at hp
  subst hp
  rw [hb]
  simp only [mul, add, sub, neg, conj, smul, dot, imO, null, Prod.mk.injEq]
  and_intros <;> grind

private theorem okt_re_symm {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0)
    (hq : reO q = 0) : reO (mul 3 q p) = reO (mul 3 p q) := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  obtain ⟨⟨⟨q0, q1⟩, ⟨q2, q3⟩⟩, ⟨⟨q4, q5⟩, ⟨q6, q7⟩⟩⟩ := q
  simp only [reO] at hp hq
  simp only [reO, mul, add, sub, neg, conj]
  grind

private theorem okt_basis_rel {F : Type} [CommRing F] :
    reO (mul 3 (basis (α := F) 3 1) (basis 3 1)) = -1
      ∧ imO (mul 3 (basis (α := F) 3 1) (basis 3 1)) = null 3
      ∧ reO (mul 3 (basis (α := F) 3 2) (basis 3 2)) = -1
      ∧ imO (mul 3 (basis (α := F) 3 2) (basis 3 2)) = null 3
      ∧ reO (mul 3 (basis (α := F) 3 1) (basis 3 2)) = 0
      ∧ imO (mul 3 (basis (α := F) 3 1) (basis 3 2)) = basis 3 3
      ∧ reO (mul 3 (basis (α := F) 3 2) (basis 3 1)) = 0
      ∧ imO (mul 3 (basis (α := F) 3 2) (basis 3 1)) = smul 3 (-1) (basis 3 3)
      ∧ reO (mul 3 (basis (α := F) 3 1) (basis 3 3)) = 0
      ∧ imO (mul 3 (basis (α := F) 3 1) (basis 3 3)) = smul 3 (-1) (basis 3 2) := by
  have h1 : basis (α := F) 3 1 = (((0, 1), (0, 0)), ((0, 0), (0, 0))) := rfl
  have h2 : basis (α := F) 3 2 = (((0, 0), (1, 0)), ((0, 0), (0, 0))) := rfl
  have h3 : basis (α := F) 3 3 = (((0, 0), (0, 1)), ((0, 0), (0, 0))) := rfl
  rw [h1, h2, h3]
  simp only [reO, mul, add, sub, neg, conj, smul, imO, null, Prod.mk.injEq]
  and_intros <;> grind

end Fest

-- Produkte in `O_u` für ein Idempotent `u`.
private theorem mul_el0 {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = smul k 1 u) (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    mul (k+3) (el k u 0 p) (el k u 0 q)
      = el k u (reO (mul 3 p q) * dot k u u) (imO (mul 3 p q)) := by
  rw [produkt_form k u 1 hM 0 0 p q hp hq, okt_im_null]
  congr 1
  grind

private theorem mul_el_quad {F : Type} [CommRing F] (k : Nat) (u : CD F k)
    (hM : dirMul k u u = smul k 1 u) (a : F) (p : CD F 3) (hp : reO p = 0) :
    mul (k+3) (el k u a p) (el k u a p)
      = el k u (a * a + -(dot 3 p p) * dot k u u) (smul 3 (a + a) p) := by
  rw [produkt_form k u 1 hM a a p p hp hp, re_mul_imag p p hp hp, (okt_pp p hp).2]
  congr 1
  cd_linear

/-- Ein Element von `O_u`, dessen Quadrat `−N · 1` ist, ist ein Vielfaches der Eins oder
`p ⊗ u` mit `|p|² |u|² = N`. -/
private theorem wurzel {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (k : Nat) (u : CD F k)
    (hu : u ≠ null k) (hM : dirMul k u u = smul k 1 u) (N a : F) (p : CD F 3) (hp : reO p = 0)
    (hsq : mul (k+3) (el k u a p) (el k u a p) = smul (k+3) (-N) (basis (k+3) 0))
    (hpn : p ≠ null 3) : a = 0 ∧ dot 3 p p * dot k u u = N := by
  rw [mul_el_quad k u hM a p hp, el_null k u] at hsq
  obtain ⟨h1, h3⟩ := el_inj k u hu _ _ _ _ (reO_smul _ _ hp) reO_null hsq
  have ha := vielfaches_null 3 (a + a) p h3 hpn
  have ha0 : a = 0 := by grind
  refine ⟨ha0, ?_⟩
  subst ha0
  grind

private theorem dot_ne_null {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0) (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) :
    dot (j+1) (loesung h w 1 j t) (loesung h w 1 j t) ≠ 0 := by
  intro h0
  have hN := loesung_norm (μ := 1) h2 hw j t
  have hpos : 0 < anzahlNN j t :=
    Nat.pos_of_ne_zero fun e => ht ((anzahlNN_null j t).mp e)
  apply hchar _ hpos
  rw [h0] at hN
  grind

/-- Für `r = R` ist das Idempotent normiert: `M(u, u) = u` und `|u|² = 1`. -/
theorem okt_kopie {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j) :
    dirMul (j+1) (loesung h w 1 j t) (loesung h w 1 j t) = loesung h w 1 j t
      ∧ dot (j+1) (loesung h w 1 j t) (loesung h w 1 j t) = 1 := by
  have hM := loesung_gleichung (μ := 1) h2 hw j t
  rw [eins_smul_vek] at hM
  refine ⟨hM, ?_⟩
  have hN := loesung_norm (μ := 1) h2 hw j t
  rw [ht, cast_zwei_pow] at hN
  have he := zwei_pow_einheit h2 j
  grind

/-- **`r = R` ⇒ `O_u ≅ 𝕆`**: die Einbettung ist multiplikativ, injektiv und hat Bild `O_u`.
Dass sie auch additiv und homogen ist, steht in `einb_add` und `einb_smul`
(Datei `Ergaenzung.lean`). -/
theorem okt_kopie_iso {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j) :
    (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) (mul 3 x y)
        = mul (j+1+3) (einb (j+1) (loesung h w 1 j t) x) (einb (j+1) (loesung h w 1 j t) y))
      ∧ (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) x = einb (j+1) (loesung h w 1 j t) y
          → x = y)
      ∧ (∀ z : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) z
          ↔ ∃ x : CD F 3, z = einb (j+1) (loesung h w 1 j t) x) := by
  obtain ⟨hM, hN⟩ := okt_kopie h2 hw j t ht
  have h10 : (1 : F) ≠ 0 := by grind
  have hu := loesung_ne_null (w := w) h2 h10 j t (tupel_ne_null j t ht)
  exact ⟨fun x y => einb_mul _ _ hM hN x y, fun x y => einb_inj _ _ hu x y,
    fun z => einb_bild _ _ z⟩

/-- **`r = R` ⇒ alternativ.** -/
theorem okt_kopie_alternativ {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (j : Nat) (t : CD T4 j) (ht : anzahlNN j t = 2 ^ j)
    (x y : CD F (j+1+3)) (hx : InO (j+1) (loesung h w 1 j t) x)
    (hy : InO (j+1) (loesung h w 1 j t) y) :
    mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
      ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x) := by
  obtain ⟨hM, hN⟩ := okt_kopie h2 hw j t ht
  exact alternativ_okt _ _ hM hN x y hx hy

/-- **`r < R` ⇒ nicht alternativ** (in Charakteristik 0). -/
theorem nicht_alternativ {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hμ : μ ≠ 0) (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) (hr : anzahlNN j t < 2 ^ j) :
    ∃ x y : CD F (j+1+3), InO (j+1) (loesung h w μ j t) x ∧ InO (j+1) (loesung h w μ j t) y
      ∧ mul (j+1+3) (mul (j+1+3) x x) y ≠ mul (j+1+3) x (mul (j+1+3) x y) := by
  have hu := loesung_ne_null (w := w) h2 hμ j t ht
  have hM := loesung_gleichung (μ := μ) h2 hw j t
  have hN := loesung_norm (μ := μ) h2 hw j t
  have halt := alternator (j+1) (loesung h w μ j t) μ hM
  refine ⟨tensor (j+1) (basis 3 1) (loesung h w μ j t),
    tensor (j+1) (basis 3 2) (loesung h w μ j t),
    InO_tensor _ _ _ (reO_basis 1 (by omega)), InO_tensor _ _ _ (reO_basis 2 (by omega)), ?_⟩
  intro heq
  rw [heq] at halt
  have hc : μ * μ - dot (j+1) (loesung h w μ j t) (loesung h w μ j t) ≠ 0 := by
    intro h0
    obtain ⟨d, hd, hd0⟩ : ∃ d, 2 ^ j = anzahlNN j t + d ∧ 0 < d :=
      ⟨2 ^ j - anzahlNN j t, by omega, by omega⟩
    have hcast := congrArg (fun n : Nat => (n : F)) hd
    simp only [cast_zwei_pow, Semiring.natCast_add] at hcast
    have hd' : (d : F) * (μ * μ) = 0 := by grind
    have hdne := hchar d hd0
    have h1 : (d : F) = 0 ∨ μ * μ = 0 := Field.of_mul_eq_zero hd'
    rcases h1 with h1 | h1
    · exact hdne h1
    · have : μ = 0 ∨ μ = 0 := Field.of_mul_eq_zero h1
      rcases this with h | h <;> exact hμ h
  apply hu
  apply koord_ext
  intro b hb
  have hk := congrArg (fun z => koord (j+1+3) z (8 * b + 2)) halt
  simp only [koord_sub, koord_smul] at hk
  rw [koord_tensor_block _ _ _ b 2 (by omega), koord_basis (α := F) 3 2 2 (by omega)] at hk
  simp only [↓reduceIte] at hk
  rw [koord_null]
  have h1 : (μ * μ - dot (j+1) (loesung h w μ j t) (loesung h w μ j t))
      * koord (j+1) (loesung h w μ j t) b = 0 := by grind
  rcases Field.of_mul_eq_zero h1 with h | h
  · exact absurd h hc
  · exact h

/-- **Alternativ genau für `r = R`** (in Charakteristik 0). -/
theorem alternativ_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) :
    (∀ x y : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
        mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
          ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x))
      ↔ anzahlNN j t = 2 ^ j := by
  constructor
  · intro halt
    have hle := anzahlNN_le j t
    refine Classical.byContradiction fun hne => ?_
    have h10 : (1 : F) ≠ 0 := by grind
    obtain ⟨x, y, hx, hy, hxy⟩ := nicht_alternativ h2 hw h10 hchar j t ht (by omega)
    exact hxy (halt x y hx hy).1
  · intro hr x y hx hy
    exact okt_kopie_alternativ h2 hw j t hr x y hx hy

/-- **Gleiches `r` ⇒ isomorph**: bei gleichem `r` haben `O_u` und `O_u'` in den Koordinaten
`(a, p) ↦ a + p ⊗ u` dieselbe Multiplikationstafel. Dass `a + p ⊗ u ↦ a + p ⊗ u'` damit ein
linearer Isomorphismus ist (mit `el_inj`, `el_add`, `el_smul`), steht in `iso_iff_gleiches_r`
(Datei `Ergaenzung.lean`). -/
theorem iso_gleiches_r {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t t' : CD T4 j) (hr : anzahlNN j t = anzahlNN j t')
    (a b : F) (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    ∃ (c : F) (s : CD F 3), reO s = 0
      ∧ mul (j+1+3) (el (j+1) (loesung h w 1 j t) a p) (el (j+1) (loesung h w 1 j t) b q)
          = el (j+1) (loesung h w 1 j t) c s
      ∧ mul (j+1+3) (el (j+1) (loesung h w 1 j t') a p) (el (j+1) (loesung h w 1 j t') b q)
          = el (j+1) (loesung h w 1 j t') c s := by
  have hM := loesung_gleichung (μ := 1) h2 hw j t
  have hM' := loesung_gleichung (μ := 1) h2 hw j t'
  have hN := loesung_norm (μ := 1) h2 hw j t
  have hN' := loesung_norm (μ := 1) h2 hw j t'
  have he := zwei_pow_einheit h2 j
  rw [← hr] at hN'
  have hNN : dot (j+1) (loesung h w 1 j t') (loesung h w 1 j t')
      = dot (j+1) (loesung h w 1 j t) (loesung h w 1 j t) := by grind
  refine ⟨a * b + reO (mul 3 p q) * dot (j+1) (loesung h w 1 j t) (loesung h w 1 j t),
    add 3 (add 3 (smul 3 a q) (smul 3 b p)) (smul 3 1 (imO (mul 3 p q))), ?_,
    produkt_form _ _ _ hM a b p q hp hq, ?_⟩
  · have hp0 : koord 3 p 0 = 0 := hp
    have hq0 : koord 3 q 0 = 0 := hq
    have hi : koord 3 (imO (mul 3 p q)) 0 = 0 := rfl
    show koord 3 (add 3 (add 3 (smul 3 a q) (smul 3 b p)) (smul 3 1 (imO (mul 3 p q)))) 0 = 0
    simp only [koord_add, koord_smul, hp0, hq0, hi]
    grind
  · rw [← hNN]
    exact produkt_form _ _ _ hM' a b p q hp hq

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
  have h10 : (1 : F) ≠ 0 := by grind
  have hu := loesung_ne_null (w := w) h2 h10 j t ht
  have hu' := loesung_ne_null (w := w) h2 h10 j t' ht'
  have hM := loesung_gleichung (μ := 1) h2 hw j t
  have hM' := loesung_gleichung (μ := 1) h2 hw j t'
  have hNne := dot_ne_null h2 hw hchar j t ht
  have hN'ne := dot_ne_null h2 hw hchar j t' ht'
  have hrN := loesung_norm (μ := 1) h2 hw j t
  have hrN' := loesung_norm (μ := 1) h2 hw j t'
  generalize loesung h w 1 j t = u at *
  generalize loesung h w 1 j t' = u' at *
  -- Es genügt, dass die Normen gleich sind.
  suffices hNN : dot (j+1) u' u' = dot (j+1) u u by
    rw [hNN] at hrN'
    have hcast : ((anzahlNN j t : Nat) : F) = ((anzahlNN j t' : Nat) : F) := by grind
    refine Classical.byContradiction fun hne => ?_
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · obtain ⟨d, hd, hd0⟩ : ∃ d, anzahlNN j t' = anzahlNN j t + d ∧ 0 < d :=
        ⟨anzahlNN j t' - anzahlNN j t, by omega, by omega⟩
      rw [hd, Semiring.natCast_add] at hcast
      exact hchar d hd0 (by grind)
    · obtain ⟨d, hd, hd0⟩ : ∃ d, anzahlNN j t = anzahlNN j t' + d ∧ 0 < d :=
        ⟨anzahlNN j t - anzahlNN j t', by omega, by omega⟩
      rw [hd, Semiring.natCast_add] at hcast
      exact hchar d hd0 (by grind)
  -- `φ 1 = 1` und die Linearität auf Vielfachen der Eins.
  have hI1 : InO (j+1) u (basis (j+1+3) 0) := InO_eins _ _
  have h1 : φ (basis (j+1+3) 0) = basis (j+1+3) 0 := by
    obtain ⟨x0, hx0, hφ⟩ := hsurj _ (InO_eins (j+1) u')
    have hm := hmul _ _ hI1 hx0
    rw [(eins_mul _ x0).1, hφ, (eins_mul _ _).2] at hm
    exact hm.symm
  have hskal : ∀ c : F, φ (smul (j+1+3) c (basis (j+1+3) 0))
      = smul (j+1+3) c (basis (j+1+3) 0) := fun c => by rw [hsm c _ hI1, h1]
  -- Die beiden Elemente `X = e₁ ⊗ u`, `Y = e₂ ⊗ u`.
  have he1 : reO (basis (α := F) 3 1) = 0 := reO_basis 1 (by omega)
  have he2 : reO (basis (α := F) 3 2) = 0 := reO_basis 2 (by omega)
  have he3 : reO (basis (α := F) 3 3) = 0 := reO_basis 3 (by omega)
  obtain ⟨r11, i11, r22, i22, r12, i12, r21, i21, r13, i13⟩ := okt_basis_rel (F := F)
  have hX : InO (j+1) u (el (j+1) u 0 (basis 3 1)) := ⟨_, _, he1, rfl⟩
  have hY : InO (j+1) u (el (j+1) u 0 (basis 3 2)) := ⟨_, _, he2, rfl⟩
  have hZ : InO (j+1) u (el (j+1) u 0 (basis 3 3)) := ⟨_, _, he3, rfl⟩
  -- Ein Element `e ⊗ u` mit `e² = −1` geht auf `p ⊗ u'` mit `|p|² N' = N`.
  have hbildE : ∀ i : Nat, (i = 1 ∨ i = 2) → reO (basis (α := F) 3 i) = 0 →
      reO (mul 3 (basis (α := F) 3 i) (basis 3 i)) = -1 →
      imO (mul 3 (basis (α := F) 3 i) (basis 3 i)) = null 3 →
      ∃ p : CD F 3, reO p = 0 ∧ p ≠ null 3 ∧ φ (el (j+1) u 0 (basis 3 i)) = el (j+1) u' 0 p
        ∧ dot 3 p p * dot (j+1) u' u' = dot (j+1) u u := by
    intro i hi hei rii iii
    have hE : InO (j+1) u (el (j+1) u 0 (basis 3 i)) := ⟨_, _, hei, rfl⟩
    have hR1 : mul (j+1+3) (el (j+1) u 0 (basis 3 i)) (el (j+1) u 0 (basis 3 i))
        = smul (j+1+3) (-(dot (j+1) u u)) (basis (j+1+3) 0) := by
      rw [mul_el0 _ u hM _ _ hei hei, rii, iii, el_null (j+1) u]
      congr 1
      grind
    obtain ⟨a, p, hp, hφ⟩ := hbild _ hE
    have hsq := hmul _ _ hE hE
    rw [hR1, hskal, hφ] at hsq
    have hpn : p ≠ null 3 := by
      intro hp0
      rw [hp0, ← el_null (j+1) u', ← hskal a] at hφ
      have hX' := hinj _ _ hE (InO_smul _ _ a _ hI1) hφ
      rw [el_null (j+1) u] at hX'
      obtain ⟨_, he⟩ := el_inj _ u hu _ _ _ _ hei reO_null hX'
      have hk := congrArg (fun z => koord 3 z i) he
      have hi8 : i < 2^3 := by omega
      simp only [koord_null] at hk
      rw [koord_basis (α := F) 3 i i hi8] at hk
      simp only [↓reduceIte] at hk
      exact h10 hk
    obtain ⟨ha, hn⟩ := wurzel h2 (j+1) u' hu' hM' _ a p hp hsq.symm hpn
    exact ⟨p, hp, hpn, ha ▸ hφ, hn⟩
  obtain ⟨p, hp, hpn, hφX, hpN⟩ := hbildE 1 (Or.inl rfl) he1 r11 i11
  obtain ⟨q, hq, hqn, hφY, _⟩ := hbildE 2 (Or.inr rfl) he2 r22 i22
  -- Die Produkte `XY`, `YX`, `X(XY)`.
  have hXY : mul (j+1+3) (el (j+1) u 0 (basis 3 1)) (el (j+1) u 0 (basis 3 2))
      = el (j+1) u 0 (basis 3 3) := by
    rw [mul_el0 _ u hM _ _ he1 he2, r12, i12]
    congr 1
    grind
  have hYX : mul (j+1+3) (el (j+1) u 0 (basis 3 2)) (el (j+1) u 0 (basis 3 1))
      = el (j+1) u 0 (smul 3 (-1) (basis 3 3)) := by
    rw [mul_el0 _ u hM _ _ he2 he1, r21, i21]
    congr 1
    grind
  have hXZ : mul (j+1+3) (el (j+1) u 0 (basis 3 1)) (el (j+1) u 0 (basis 3 3))
      = smul (j+1+3) (-1) (el (j+1) u 0 (basis 3 2)) := by
    rw [mul_el0 _ u hM _ _ he1 he3, r13, i13, el_smul]
    congr 1
    grind
  -- `Re(p q) = 0` aus `XY + YX = 0`.
  have hR2 : add (j+1+3) (el (j+1) u 0 (basis 3 3)) (el (j+1) u 0 (smul 3 (-1) (basis 3 3)))
      = smul (j+1+3) 0 (basis (j+1+3) 0) := by
    rw [el_add, el_null (j+1) u]
    congr 1
    · grind
    · cd_linear
  have hpq : reO (mul 3 p q) = 0 := by
    have hZ' : InO (j+1) u (el (j+1) u 0 (smul 3 (-1) (basis 3 3))) :=
      ⟨_, _, reO_smul _ _ he3, rfl⟩
    have hsum := hadd _ _ hZ hZ'
    rw [hR2, hskal, ← hXY, ← hYX, hmul _ _ hX hY, hmul _ _ hY hX, hφX, hφY,
      mul_el0 _ u' hM' p q hp hq, mul_el0 _ u' hM' q p hq hp, el_add, el_null (j+1) u',
      okt_re_symm p q hp hq] at hsum
    obtain ⟨h0, _⟩ := el_inj _ u' hu' _ _ _ _ reO_null
      (reO_add _ _ (reO_imO _) (reO_imO _)) hsum
    have h2N : (2 * reO (mul 3 p q)) * dot (j+1) u' u' = 0 := by grind
    rcases Field.of_mul_eq_zero h2N with h' | h'
    · grind
    · exact absurd h' hN'ne
  -- `|p|² = 1` aus `X(XY) = −Y`.
  have hpp : dot 3 p p = 1 := by
    have hR3 := hmul _ _ hX hZ
    rw [hXZ, hsm _ _ hY, ← hXY, hmul _ _ hX hY, hφX, hφY, mul_el0 _ u' hM' p q hp hq, hpq] at hR3
    have h00 : (0 : F) * dot (j+1) u' u' = 0 := by grind
    rw [h00, okt_imO_eq _ hpq, mul_el0 _ u' hM' p _ hp hpq, el_smul] at hR3
    obtain ⟨_, he⟩ := el_inj _ u' hu' _ _ _ _ (reO_smul _ _ hq) (reO_imO _) hR3
    have halt : mul 3 p (mul 3 p q) = smul 3 (-(dot 3 p p)) q := by
      rw [← (okt_alternativ p q).1, (okt_pp p hp).1, (smul_mul _ 3 _ _).1, (eins_mul 3 q).1]
    rw [halt, okt_imO_eq _ (reO_smul _ _ hq)] at he
    have hz : smul 3 (dot 3 p p - 1) q = null 3 := by
      apply koord_ext
      intro i _
      have hk := congrArg (fun z => koord 3 z i) he
      simp only [koord_smul] at hk
      rw [koord_smul, koord_null]
      grind
    have := vielfaches_null 3 _ q hz hqn
    grind
  rw [hpp] at hpN
  grind

end QSFormal.Kopienturm
