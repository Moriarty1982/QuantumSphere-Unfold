import QSFormal.Turmsaetze.Basis

/-!
# Morenos Satz über alternative Elemente einer Verdopplung (Theoremlet v5-r158.3, Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-! ## Hilfssätze: lineare Rechnung mit Voraussetzungen -/

/-- `cd_mit [h₁, …]`: lineare Folgerung aus Vektorgleichungen `h₁, …`, koordinatenweise. -/
local syntax "cd_mit" "[" term,* "]" : tactic
local macro_rules
  | `(tactic| cd_mit [$hs,*]) => do
    let hs := hs.getElems
    `(tactic| (apply koord_ext; intro i hi
               $[(have h : koord _ _ i = koord _ _ i := congrArg (fun v => koord _ v i) $hs
                  try simp only [koord_add, koord_sub, koord_neg, koord_smul, koord_null] at h)]*
               try simp only [koord_add, koord_sub, koord_neg, koord_smul, koord_null]
               grind))

/-! ## Hilfssätze: Konjugation, Bilinearität, Realteil -/

section Ring
variable {F : Type} [CommRing F]

private theorem nullf (n : Nat) (x : CD F n) : smul n (0 : F) x = null n := by cd_linear

private theorem mul_null_l (n : Nat) (x : CD F n) : mul n (null n) x = null n := by
  have h := (smul_mul (0 : F) n (null n) x).1
  rwa [nullf n (null n), nullf] at h

private theorem mul_null_r (n : Nat) (x : CD F n) : mul n x (null n) = null n := by
  have h := (smul_mul (0 : F) n x (null n)).2
  rwa [nullf n (null n), nullf] at h

private theorem ofFn_nullv : ∀ (n : Nat) (f : Nat → F), (∀ c, f c = 0) → ofFn n f = null n
  | 0, _, h => h 0
  | n+1, f, h => Prod.ext (ofFn_nullv n f h) (ofFn_nullv n _ (fun _ => h _))

private theorem eins_succ (n : Nat) : (eins (n+1) : CD F (n+1)) = (eins n, null n) := by
  refine Prod.ext rfl ?_
  refine ofFn_nullv n _ (fun c => ?_)
  have h : 2^n + c ≠ 0 := by
    have := Nat.two_pow_pos n
    omega
  simp only [h, ↓reduceIte]

private theorem mul_eins_l (n : Nat) (x : CD F n) : mul n (eins n) x = x := (eins_mul n x).1
private theorem mul_eins_r (n : Nat) (x : CD F n) : mul n x (eins n) = x := (eins_mul n x).2
private theorem smul_l (n : Nat) (c : F) (x y : CD F n) :
    mul n (smul n c x) y = smul n c (mul n x y) := (smul_mul c n x y).1
private theorem smul_r (n : Nat) (c : F) (x y : CD F n) :
    mul n x (smul n c y) = smul n c (mul n x y) := (smul_mul c n x y).2
private theorem sub_l (n : Nat) (x y z : CD F n) :
    mul n (sub n x y) z = sub n (mul n x z) (mul n y z) := by
  rw [sub_eq_add_neg', mul_add_links, neg_mul, ← sub_eq_add_neg']
private theorem sub_r (n : Nat) (x y z : CD F n) :
    mul n x (sub n y z) = sub n (mul n x y) (mul n x z) := by
  rw [sub_eq_add_neg', mul_add_rechts, mul_neg, ← sub_eq_add_neg']

end Ring

/-- Ausmultiplizieren aller Produkte. -/
local macro "aus" : tactic =>
  `(tactic| simp only [mul_add_links, mul_add_rechts, sub_l, sub_r, neg_mul, mul_neg, smul_l,
      smul_r, mul_eins_l, mul_eins_r, mul_null_l, mul_null_r])

section Ring
variable {F : Type} [CommRing F]

/-- `x̄ = 2 Re(x) · 1 − x`. -/
private theorem conj_spur : ∀ (n : Nat) (x : CD F n),
    conj n x = sub n (smul n (2 * re0 n x) (eins n)) x
  | 0, x => by
    have h : ∀ a : F, a = 2 * a * 1 - a := by intro a; grind
    exact h x
  | n+1, x => by
    refine Prod.ext ?_ ?_
    · rw [eins_succ]; exact conj_spur n x.1
    · rw [eins_succ]
      show neg n x.2 = sub n (smul n (2 * re0 n x.1) (null n)) x.2
      cd_linear

private theorem re0_add : ∀ (n : Nat) (x y : CD F n), re0 n (add n x y) = re0 n x + re0 n y
  | 0, _, _ => rfl
  | n+1, x, y => re0_add n x.1 y.1
private theorem re0_sub : ∀ (n : Nat) (x y : CD F n), re0 n (sub n x y) = re0 n x - re0 n y
  | 0, _, _ => rfl
  | n+1, x, y => re0_sub n x.1 y.1
private theorem re0_neg : ∀ (n : Nat) (x : CD F n), re0 n (neg n x) = - re0 n x
  | 0, _ => rfl
  | n+1, x => re0_neg n x.1
private theorem re0_smul : ∀ (n : Nat) (c : F) (x : CD F n), re0 n (smul n c x) = c * re0 n x
  | 0, _, _ => rfl
  | n+1, c, x => re0_smul n c x.1
private theorem re0_eins : ∀ (n : Nat), re0 n (eins n : CD F n) = 1
  | 0 => rfl
  | n+1 => by rw [eins_succ]; exact re0_eins n

private theorem conj_addv (n : Nat) (x y : CD F n) :
    conj n (add n x y) = add n (conj n x) (conj n y) := by
  rw [conj_spur, conj_spur n x, conj_spur n y, re0_add]; cd_linear
private theorem conj_subv (n : Nat) (x y : CD F n) :
    conj n (sub n x y) = sub n (conj n x) (conj n y) := by
  rw [conj_spur, conj_spur n x, conj_spur n y, re0_sub]; cd_linear
private theorem conj_negv (n : Nat) (x : CD F n) : conj n (neg n x) = neg n (conj n x) := by
  rw [conj_spur, conj_spur n x, re0_neg]; cd_linear
private theorem conj_smulv (n : Nat) (c : F) (x : CD F n) :
    conj n (smul n c x) = smul n c (conj n x) := by
  rw [conj_spur, conj_spur n x, re0_smul]; cd_linear
private theorem conj_conj : ∀ (n : Nat) (x : CD F n), conj n (conj n x) = x
  | 0, _ => rfl
  | n+1, x => Prod.ext (conj_conj n x.1) (by show neg n (neg n x.2) = x.2; cd_linear)
private theorem conj_null' (n : Nat) : conj n (null n : CD F n) = null n := by
  rw [← nullf n (null n), conj_smulv, nullf, nullf]

private theorem conj_mul : ∀ (n : Nat) (x y : CD F n),
    conj n (mul n x y) = mul n (conj n y) (conj n x)
  | 0, x, y => CommSemiring.mul_comm (α := F) x y
  | n+1, x, y => by
    obtain ⟨a, b⟩ := x
    obtain ⟨c, d⟩ := y
    refine Prod.ext ?_ ?_
    · show conj n (sub n (mul n a c) (mul n (conj n d) b))
        = sub n (mul n (conj n c) (conj n a)) (mul n (conj n (neg n b)) (neg n d))
      rw [conj_subv, conj_mul n a c, conj_mul n _ b, conj_conj, conj_negv]
      aus; cd_linear
    · show neg n (add n (mul n d a) (mul n b (conj n c)))
        = add n (mul n (neg n b) (conj n c)) (mul n (neg n d) (conj n (conj n a)))
      rw [conj_conj]
      aus; cd_linear

/-! ## Das Skalarprodukt -/

private theorem dot_comm : ∀ (n : Nat) (x y : CD F n), dot n x y = dot n y x
  | 0, x, y => CommSemiring.mul_comm (α := F) x y
  | n+1, x, y => by
    show dot n x.1 y.1 + dot n x.2 y.2 = dot n y.1 x.1 + dot n y.2 x.2
    rw [dot_comm n x.1, dot_comm n x.2]
private theorem dot_add_l : ∀ (n : Nat) (x y z : CD F n),
    dot n (add n x y) z = dot n x z + dot n y z
  | 0, x, y, z => Semiring.right_distrib (α := F) x y z
  | n+1, x, y, z => by
    have h1 := dot_add_l n x.1 y.1 z.1
    have h2 := dot_add_l n x.2 y.2 z.2
    simp only [dot, add]; grind
private theorem dot_smul_l : ∀ (n : Nat) (c : F) (x z : CD F n),
    dot n (smul n c x) z = c * dot n x z
  | 0, c, x, z => Semiring.mul_assoc (α := F) c x z
  | n+1, c, x, z => by
    have h1 := dot_smul_l n c x.1 z.1
    have h2 := dot_smul_l n c x.2 z.2
    simp only [dot, smul]; grind
private theorem dot_neg_l (n : Nat) (x z : CD F n) : dot n (neg n x) z = - dot n x z := by
  rw [neg_eq_smul, dot_smul_l]; grind
private theorem dot_sub_l (n : Nat) (x y z : CD F n) :
    dot n (sub n x y) z = dot n x z - dot n y z := by
  rw [sub_eq_add_neg', dot_add_l, dot_neg_l]; grind
private theorem dot_add_r (n : Nat) (x y z : CD F n) :
    dot n x (add n y z) = dot n x y + dot n x z := by
  rw [dot_comm, dot_add_l, dot_comm n y, dot_comm n z]
private theorem dot_smul_r (n : Nat) (c : F) (x z : CD F n) :
    dot n x (smul n c z) = c * dot n x z := by
  rw [dot_comm, dot_smul_l, dot_comm n z]
private theorem dot_neg_r (n : Nat) (x z : CD F n) : dot n x (neg n z) = - dot n x z := by
  rw [dot_comm, dot_neg_l, dot_comm n z]
private theorem dot_sub_r (n : Nat) (x y z : CD F n) :
    dot n x (sub n y z) = dot n x y - dot n x z := by
  rw [dot_comm, dot_sub_l, dot_comm n y, dot_comm n z]
private theorem dot_null_l (n : Nat) (x : CD F n) : dot n (null n) x = 0 := by
  rw [← nullf n (null n), dot_smul_l]; grind
private theorem dot_null_r (n : Nat) (x : CD F n) : dot n x (null n) = 0 := by
  rw [dot_comm, dot_null_l]
private theorem dot_eins : ∀ (n : Nat) (x : CD F n), dot n x (eins n) = re0 n x
  | 0, x => Semiring.mul_one (α := F) x
  | n+1, x => by
    rw [eins_succ]
    show dot n x.1 (eins n) + dot n x.2 (null n) = re0 n x.1
    rw [dot_eins, dot_null_r]; grind
private theorem dot_eins_l (n : Nat) (x : CD F n) : dot n (eins n) x = re0 n x := by
  rw [dot_comm, dot_eins]

end Ring

/-- Skalarprodukte linearer Ausdrücke ausrechnen. -/
local macro "dotaus" : tactic =>
  `(tactic| simp only [dot_add_l, dot_add_r, dot_sub_l, dot_sub_r, dot_smul_l, dot_smul_r,
      dot_neg_l, dot_neg_r, dot_eins, dot_eins_l, dot_null_l, dot_null_r, re0_add, re0_sub,
      re0_smul, re0_neg, re0_eins])

section Ring
variable {F : Type} [CommRing F]

private theorem dot_conj : ∀ (n : Nat) (x y : CD F n), dot n (conj n x) (conj n y) = dot n x y
  | 0, _, _ => rfl
  | n+1, x, y => by
    show dot n (conj n x.1) (conj n y.1) + dot n (neg n x.2) (neg n y.2)
      = dot n x.1 y.1 + dot n x.2 y.2
    rw [dot_conj n x.1]; dotaus; grind

private theorem dot_conj' (n : Nat) (x y : CD F n) : dot n (conj n x) y = dot n x (conj n y) := by
  rw [← dot_conj n x, conj_conj]

private theorem adj1 : ∀ (n : Nat) (x y z : CD F n),
    dot n (mul n x y) z = dot n y (mul n (conj n x) z)
  | 0, x, y, z => by
    have h : ∀ a b c : F, a * b * c = b * (a * c) := by intro a b c; grind
    exact h x y z
  | n+1, x, y, z => by
    obtain ⟨a, b⟩ := x
    obtain ⟨c, d⟩ := y
    obtain ⟨e, f⟩ := z
    have adj2 : ∀ x y z : CD F n, dot n (mul n x y) z = dot n x (mul n z (conj n y)) := by
      intro x y z
      rw [← dot_conj, conj_mul, adj1 n, conj_conj, ← dot_conj n x, conj_mul, conj_conj]
    have h1 := adj1 n a c e
    have h2 := adj2 (conj n d) b e
    have h3 := adj2 d a f
    have h4 := adj1 n b (conj n c) f
    rw [dot_conj', conj_mul] at h2 h4
    rw [conj_conj] at h2 h4
    show dot n (sub n (mul n a c) (mul n (conj n d) b)) e
        + dot n (add n (mul n d a) (mul n b (conj n c))) f
      = dot n c (sub n (mul n (conj n a) e) (mul n (conj n f) (neg n b)))
        + dot n d (add n (mul n f (conj n a)) (mul n (neg n b) (conj n e)))
    aus; dotaus
    grind

private theorem adj2 (n : Nat) (x y z : CD F n) :
    dot n (mul n x y) z = dot n x (mul n z (conj n y)) := by
  rw [← dot_conj, conj_mul, adj1 n, conj_conj, ← dot_conj n x, conj_mul, conj_conj]

/-! ## Quadrate und das flexible Gesetz -/

/-- `x x = 2 Re(x) x − |x|² · 1`. -/
private theorem mul_selbst : ∀ (n : Nat) (x : CD F n),
    mul n x x = sub n (smul n (2 * re0 n x) x) (smul n (dot n x x) (eins n))
  | 0, x => by
    have h : ∀ a : F, a * a = 2 * a * a - a * a * 1 := by intro a; grind
    exact h x
  | n+1, x => by
    obtain ⟨a, b⟩ := x
    have h1 := mul_selbst n a
    have h2 := mul_selbst n b
    rw [eins_succ]
    refine Prod.ext ?_ ?_
    · show sub n (mul n a a) (mul n (conj n b) b)
        = sub n (smul n (2 * re0 n a) a) (smul n (dot n a a + dot n b b) (eins n))
      rw [conj_spur n b]; aus; rw [h1, h2]; cd_linear
    · show add n (mul n b a) (mul n b (conj n a))
        = sub n (smul n (2 * re0 n a) b) (smul n (dot n a a + dot n b b) (null n))
      rw [conj_spur n a]; aus; cd_linear

private theorem mul_polar (n : Nat) (x y : CD F n) :
    mul n y x = sub n (sub n (add n (smul n (2 * re0 n x) y) (smul n (2 * re0 n y) x))
      (smul n (2 * dot n x y) (eins n))) (mul n x y) := by
  have h := mul_selbst n (add n x y)
  have h1 := mul_selbst n x
  have h2 := mul_selbst n y
  simp only [mul_add_links, mul_add_rechts, dot_add_l, dot_add_r, re0_add] at h
  rw [dot_comm n y x] at h
  cd_mit [h, h1, h2]

end Ring

/-- Konjugationen eliminieren und ausmultiplizieren. -/
local macro "konj" : tactic =>
  `(tactic| (try simp only [conj_addv, conj_subv, conj_negv, conj_smulv, conj_mul, conj_conj]
             simp only [conj_spur]
             aus))

section Ring
variable {F : Type} [CommRing F]

private theorem polarisiert (n : Nat)
    (h : ∀ x y : CD F n, mul n (mul n x y) x = mul n x (mul n y x)) (x y z : CD F n) :
    add n (mul n (mul n x y) z) (mul n (mul n z y) x)
      = add n (mul n x (mul n y z)) (mul n z (mul n y x)) := by
  have h0 := h (add n x z) y
  have h1 := h x y
  have h2 := h z y
  simp only [mul_add_links, mul_add_rechts] at h0
  cd_mit [h0, h1, h2]

/-- `b(bc)` und `(cb)b`: `(bb)c − b(bc) + (cb)b − c(bb) = 0`, `bb` eingesetzt. -/
private theorem quadrat_seite (n : Nat)
    (h : ∀ x y : CD F n, mul n (mul n x y) x = mul n x (mul n y x)) (b c : CD F n) :
    sub n (mul n b (mul n b c)) (smul n (2 * re0 n b) (mul n b c))
      = sub n (mul n (mul n c b) b) (smul n (2 * re0 n b) (mul n c b)) := by
  have h0 := polarisiert n h b b c
  rw [mul_selbst n b] at h0
  simp only [sub_l, sub_r, smul_l, smul_r, mul_eins_l, mul_eins_r] at h0
  cd_mit [h0]

private theorem flex : ∀ (n : Nat) (x y : CD F n),
    mul n (mul n x y) x = mul n x (mul n y x)
  | 0, x, y => by
    have h : ∀ a b : F, a * b * a = a * (b * a) := by intro a b; grind
    exact h x y
  | n+1, x, y => by
    obtain ⟨a, b⟩ := x
    obtain ⟨c, d⟩ := y
    have ih := flex n
    have p := polarisiert n ih
    refine Prod.ext ?_ ?_
    · show sub n (mul n (sub n (mul n a c) (mul n (conj n d) b)) a)
          (mul n (conj n b) (add n (mul n d a) (mul n b (conj n c))))
        = sub n (mul n a (sub n (mul n c a) (mul n (conj n b) d)))
          (mul n (conj n (add n (mul n b c) (mul n d (conj n a)))) b)
      konj
      have h1 := ih a c
      have h2 := quadrat_seite n ih b c
      have h3 := p b d a
      have h4 := congrArg (mul n a) (mul_polar n b d)
      have h5 := congrArg (fun z => mul n z a) (mul_polar n b d)
      simp only [mul_add_links, mul_add_rechts, sub_l, sub_r, smul_l,
        smul_r, mul_eins_l, mul_eins_r] at h4 h5
      clear ih p
      cd_mit [h1, h2, h3, h4, h5]
    · show add n (mul n b (sub n (mul n a c) (mul n (conj n d) b)))
          (mul n (add n (mul n d a) (mul n b (conj n c))) (conj n a))
        = add n (mul n (add n (mul n b c) (mul n d (conj n a))) a)
          (mul n b (conj n (sub n (mul n c a) (mul n (conj n b) d))))
      konj
      cd_linear

private theorem assoz_anti (n : Nat) (x y z : CD F n) :
    assoz n x y z = neg n (assoz n z y x) := by
  have h := polarisiert n (flex n) x y z
  unfold assoz
  cd_mit [h]
end Ring

/-! ## Reine Elemente und das Element `u` der Verdopplung -/

section Koerper
variable {F : Type} [Field F]

private theorem zwei_ne (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) : (2 : F) ≠ 0 := by
  have h := hc 2 (by decide)
  have e : ((2 : Nat) : F) = 2 := (Semiring.ofNat_eq_natCast (α := F) 2).symm
  rwa [e] at h

private theorem rein_re0 (h2 : (2 : F) ≠ 0) (n : Nat) (a : CD F n) (ha : Rein n a) :
    re0 n a = 0 := by
  have h : conj n a = neg n a := ha
  rw [conj_spur] at h
  have h' := congrArg (re0 n) h
  rw [re0_sub, re0_smul, re0_eins, re0_neg] at h'
  grind

private theorem skal_null (n : Nat) (c : F) (hc : c ≠ 0) (x : CD F n)
    (h : smul n c x = null n) : x = null n := by
  have h' := congrArg (smul n c⁻¹) h
  apply koord_ext; intro i hi
  have h1 := congrArg (fun v => koord n v i) h'
  simp only [koord_smul, koord_null] at h1 ⊢
  grind

/-- `a a = −|a|² · 1` für reines `a`. -/
private theorem rein_quadrat (n : Nat) (a : CD F n) (ha : re0 n a = 0) :
    mul n a a = neg n (smul n (dot n a a) (eins n)) := by
  rw [mul_selbst, ha]; cd_linear

/-- **Lemma v5-r158.5 (c)**: `(cb)b = b(bc)` für reines `b`. -/
private theorem rein_seite (n : Nat) (b c : CD F n) (hb : re0 n b = 0) :
    mul n (mul n c b) b = mul n b (mul n b c) := by
  have h := quadrat_seite n (flex n) b c
  rw [hb] at h
  cd_mit [h]

/-- `X(X(c, d))` für `X = (a, b)` mit reinen `a, b` (**Lemma v5-r158.8**, vor dem Umformen). -/
private theorem doppelt (n : Nat) (a b c d : CD F n) (ha : re0 n a = 0) (hb : re0 n b = 0) :
    mul (n+1) (paar n a b) (mul (n+1) (paar n a b) (paar n c d))
      = paar n (add n (add n (mul n a (mul n a c)) (mul n b (mul n b c))) (assoz n a (conj n d) b))
         (add n (add n (mul n a (mul n a d)) (mul n b (mul n b d))) (assoz n b (conj n c) a)) := by
  have h1 := rein_seite n b c hb
  have h2 := rein_seite n a d ha
  refine Prod.ext ?_ ?_
  · show sub n (mul n a (sub n (mul n a c) (mul n (conj n d) b)))
        (mul n (conj n (add n (mul n d a) (mul n b (conj n c)))) b)
      = add n (add n (mul n a (mul n a c)) (mul n b (mul n b c)))
          (sub n (mul n (mul n a (conj n d)) b) (mul n a (mul n (conj n d) b)))
    konj; rw [ha, hb]
    cd_mit [h1]
  · show add n (mul n (add n (mul n d a) (mul n b (conj n c))) a)
        (mul n b (conj n (sub n (mul n a c) (mul n (conj n d) b))))
      = add n (add n (mul n a (mul n a d)) (mul n b (mul n b d)))
          (sub n (mul n (mul n b (conj n c)) a) (mul n b (mul n (conj n c) a)))
    konj; rw [ha, hb]
    cd_mit [h2]

private theorem paar_quadrat (n : Nat) (a b c d : CD F n) (ha : re0 n a = 0) :
    mul (n+1) (mul (n+1) (paar n a b) (paar n a b)) (paar n c d)
      = paar n (neg n (smul n (dot n a a + dot n b b) c))
          (neg n (smul n (dot n a a + dot n b b) d)) := by
  rw [rein_quadrat (n+1) (paar n a b) ha, neg_mul, smul_l, mul_eins_l]
  rfl

/-- Alternativ heißt für reines `a`: `a(ay) = −|a|² y`. -/
private theorem alt_iff (n : Nat) (a : CD F n) (ha : re0 n a = 0) :
    AltEl n a ↔ ∀ y, mul n a (mul n a y) = neg n (smul n (dot n a a) y) := by
  unfold AltEl
  rw [rein_quadrat n a ha]
  constructor
  · intro h y; rw [← h y, neg_mul, smul_l, mul_eins_l]
  · intro h y; rw [h y, neg_mul, smul_l, mul_eins_l]

private theorem assoz_null_r (n : Nat) (x y : CD F n) : assoz n x y (null n) = null n := by
  unfold assoz; aus; cd_linear
private theorem assoz_smul_r (n : Nat) (c : F) (x y z : CD F n) :
    assoz n x y (smul n c z) = smul n c (assoz n x y z) := by
  unfold assoz; aus; cd_linear
private theorem assoz_smul_l (n : Nat) (c : F) (x y z : CD F n) :
    assoz n (smul n c x) y z = smul n c (assoz n x y z) := by
  unfold assoz; aus; cd_linear
private theorem assoz_sub_l (n : Nat) (x x' y z : CD F n) :
    assoz n (sub n x x') y z = sub n (assoz n x y z) (assoz n x' y z) := by
  unfold assoz; aus; cd_linear
private theorem assoz_sub_r (n : Nat) (x y z z' : CD F n) :
    assoz n x y (sub n z z') = sub n (assoz n x y z) (assoz n x y z') := by
  unfold assoz; aus; cd_linear
private theorem assoz_flex (n : Nat) (x y : CD F n) : assoz n x y x = null n := by
  unfold assoz; rw [flex]; cd_linear

/-- Linear abhängig: das eine ist ein Vielfaches des anderen. -/
private theorem abh_fall (n : Nat) (a b : CD F n) (h : LinAbh n a b) :
    (∃ l : F, b = smul n l a) ∨ (∃ l : F, a = smul n l b) := by
  obtain ⟨c, d, h0, h⟩ := h
  by_cases hd : d = 0
  · have hc : c ≠ 0 := by
      cases h0 with
      | inl h => exact h
      | inr h => exact absurd hd h
    refine .inr ⟨-(c⁻¹ * d), ?_⟩
    cd_mit [h]
  · refine .inl ⟨-(d⁻¹ * c), ?_⟩
    cd_mit [h]

private theorem abh_assoz (n : Nat) (a b x : CD F n) (h : LinAbh n a b) :
    assoz n a x b = null n := by
  rcases abh_fall n a b h with ⟨l, rfl⟩ | ⟨l, rfl⟩
  · rw [assoz_smul_r, assoz_flex]; cd_linear
  · rw [assoz_smul_l, assoz_flex]; cd_linear

private theorem rueck (h2 : (2 : F) ≠ 0) (n : Nat) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (haa : AltEl n a) (hbb : AltEl n b) (hab : LinAbh n a b) : AltEl (n+1) (paar n a b) := by
  have ra := rein_re0 h2 n a ha
  have rb := rein_re0 h2 n b hb
  have ha' := (alt_iff n a ra).1 haa
  have hb' := (alt_iff n b rb).1 hbb
  intro y
  obtain ⟨c, d⟩ := y
  show mul (n+1) _ (paar n c d) = mul (n+1) _ (mul (n+1) _ (paar n c d))
  rw [paar_quadrat n a b c d ra, doppelt n a b c d ra rb, assoz_anti n b, abh_assoz n a b _ hab,
    abh_assoz n a b _ hab, ha', hb', ha', hb']
  refine Prod.ext ?_ ?_
  · show neg n (smul n (dot n a a + dot n b b) c) = add n (add n _ _) (null n)
    cd_linear
  · show neg n (smul n (dot n a a + dot n b b) d) = add n (add n _ _) (neg n (null n))
    cd_linear

private theorem eins_plus_quadrat (hr : Formalreell F) (l : F) : 1 + l * l ≠ 0 := by
  intro h
  have h1 := hr 1 ((1 : F), l) (by show (1 : F) * 1 + l * l = 0; grind)
  have h3 : (1 : F) = 0 := congrArg Prod.fst h1
  grind

/-- `b = λ a` und `a(ac) + b(bc) = −(|a|² + |b|²) c` ergeben: `a` und `b` sind alternativ. -/
private theorem vielfach_alt (hr : Formalreell F) (n : Nat) (a : CD F n) (l : F)
    (ha : re0 n a = 0)
    (h : ∀ c, add n (mul n a (mul n a c)) (mul n (smul n l a) (mul n (smul n l a) c))
      = neg n (smul n (dot n a a + dot n (smul n l a) (smul n l a)) c)) :
    AltEl n a ∧ AltEl n (smul n l a) := by
  have hl := eins_plus_quadrat hr l
  have h1 : ∀ y, mul n a (mul n a y) = neg n (smul n (dot n a a) y) := by
    intro y
    have h0 := h y
    simp only [smul_l, smul_r, dot_smul_l, dot_smul_r] at h0
    have h3 : add n (mul n a (mul n a y)) (smul n (dot n a a) y) = null n := by
      apply skal_null n (1 + l * l) hl
      cd_mit [h0]
    cd_mit [h3]
  refine ⟨(alt_iff n a ha).2 h1, (alt_iff n _ (by rw [re0_smul, ha]; grind)).2 ?_⟩
  intro y
  have h0 := h1 y
  simp only [smul_l, smul_r, dot_smul_l, dot_smul_r]
  cd_mit [h0]

private theorem hin (h2 : (2 : F) ≠ 0) (hr : Formalreell F) (n : Nat) (a b : CD F n)
    (ha : Rein n a) (hb : Rein n b)
    (B : (∀ x : CD F n, assoz n a x b = null n) → LinAbh n a b)
    (hab : AltEl (n+1) (paar n a b)) : AltEl n a ∧ AltEl n b ∧ LinAbh n a b := by
  have ra := rein_re0 h2 n a ha
  have rb := rein_re0 h2 n b hb
  have key : ∀ c : CD F n,
      add n (mul n a (mul n a c)) (mul n b (mul n b c))
        = neg n (smul n (dot n a a + dot n b b) c) ∧ assoz n b (conj n c) a = null n := by
    intro c
    have h := hab (paar n c (null n))
    rw [paar_quadrat n a b c _ ra, doppelt n a b c _ ra rb] at h
    have h3 : neg n (smul n (dot n a a + dot n b b) c)
        = add n (add n (mul n a (mul n a c)) (mul n b (mul n b c)))
          (assoz n a (conj n (null n)) b) := congrArg Prod.fst h
    have h4 : neg n (smul n (dot n a a + dot n b b) (null n))
        = add n (add n (mul n a (mul n a (null n))) (mul n b (mul n b (null n))))
          (assoz n b (conj n c) a) := congrArg Prod.snd h
    simp only [conj_null'] at h3
    simp only [mul_null_r] at h4
    constructor
    · have h5 : assoz n a (null n) b = null n := by unfold assoz; aus; cd_linear
      rw [h5] at h3
      cd_mit [h3]
    · cd_mit [h4]
  have hdep : LinAbh n a b := B (fun x => by
    have h := (key (conj n x)).2
    rw [conj_conj, assoz_anti] at h
    cd_mit [h])
  rcases abh_fall n a b hdep with ⟨l, rfl⟩ | ⟨l, rfl⟩
  · have h := vielfach_alt hr n a l ra (fun c => (key c).1)
    exact ⟨h.1, h.2, hdep⟩
  · have h := vielfach_alt hr n b l rb (fun c => by
      have h := (key c).1
      cd_mit [h])
    exact ⟨h.2, h.1, hdep⟩

/-! ## Regeln für `u` (**Lemma v5-r158.7**) -/

private theorem uu_r (m : Nat) (z : CD F (m+1)) :
    mul (m+1) z (uu m) = paar m (neg m z.2) z.1 := by
  refine Prod.ext ?_ ?_
  · show sub m (mul m z.1 (null m)) (mul m (conj m (eins m)) z.2) = neg m z.2
    rw [conj_spur, re0_eins]; aus; cd_linear
  · show add m (mul m (eins m) z.1) (mul m z.2 (conj m (null m))) = z.1
    rw [conj_null']; aus; cd_linear

private theorem uu_l (m : Nat) (z : CD F (m+1)) :
    mul (m+1) (uu m) z = paar m (neg m (conj m z.2)) (conj m z.1) := by
  refine Prod.ext ?_ ?_
  · show sub m (mul m (null m) z.1) (mul m (conj m z.2) (eins m)) = neg m (conj m z.2)
    aus; cd_linear
  · show add m (mul m z.2 (null m)) (mul m (eins m) (conj m z.1)) = conj m z.1
    aus; cd_linear

/-- `w ∈ D = {1, u}^⊥`. -/
private def InD (m : Nat) (w : CD F (m+1)) : Prop := re0 m w.1 = 0 ∧ re0 m w.2 = 0

/-- (c) `(zu)w = −(zw)u` für `w ∈ D`. -/
private theorem regel_c (m : Nat) (z w : CD F (m+1)) (hw : InD m w) :
    mul (m+1) (mul (m+1) z (uu m)) w = neg (m+1) (mul (m+1) (mul (m+1) z w) (uu m)) := by
  have h1 := hw.1
  have h2 := hw.2
  rw [uu_r, uu_r]
  refine Prod.ext ?_ ?_
  · show sub m (mul m (neg m z.2) w.1) (mul m (conj m w.2) z.1)
      = neg m (neg m (add m (mul m w.2 z.1) (mul m z.2 (conj m w.1))))
    konj; rw [h1, h2]; cd_linear
  · show add m (mul m w.2 (neg m z.2)) (mul m z.1 (conj m w.1))
      = neg m (sub m (mul m z.1 w.1) (mul m (conj m w.2) z.2))
    konj; rw [h1, h2]; cd_linear

/-- (d) `w(uz) = −u(wz)` für `w ∈ D`. -/
private theorem regel_d (m : Nat) (w z : CD F (m+1)) (hw : InD m w) :
    mul (m+1) w (mul (m+1) (uu m) z) = neg (m+1) (mul (m+1) (uu m) (mul (m+1) w z)) := by
  have h1 := hw.1
  have h2 := hw.2
  rw [uu_l, uu_l]
  refine Prod.ext ?_ ?_
  · show sub m (mul m w.1 (neg m (conj m z.2))) (mul m (conj m (conj m z.1)) w.2)
      = neg m (neg m (conj m (add m (mul m z.2 w.1) (mul m w.2 (conj m z.1)))))
    konj; rw [h1, h2]; cd_linear
  · show add m (mul m (conj m z.1) w.1) (mul m w.2 (conj m (neg m (conj m z.2))))
      = neg m (conj m (sub m (mul m w.1 z.1) (mul m (conj m z.2) w.2)))
    konj; rw [h1, h2]; cd_linear

/-- (e) `wu = −uw` für `w ∈ D`. -/
private theorem regel_e (m : Nat) (w : CD F (m+1)) (hw : InD m w) :
    mul (m+1) w (uu m) = neg (m+1) (mul (m+1) (uu m) w) := by
  rw [uu_l, uu_r]
  refine Prod.ext ?_ ?_
  · show neg m w.2 = neg m (neg m (conj m w.2))
    rw [conj_spur, hw.2]; cd_linear
  · show w.1 = neg m (conj m w.1)
    rw [conj_spur, hw.1]; cd_linear

/-- (e) `w(w'u) = u(ww')` für `w, w' ∈ D`. -/
private theorem regel_f (m : Nat) (w w' : CD F (m+1)) (hw : InD m w) (hw' : InD m w') :
    mul (m+1) w (mul (m+1) w' (uu m)) = mul (m+1) (uu m) (mul (m+1) w w') := by
  rw [regel_e m w' hw', mul_neg, regel_d m w w' hw]; cd_linear

private theorem uu_uu (m : Nat) (z : CD F (m+1)) :
    mul (m+1) (uu m) (mul (m+1) (uu m) z) = neg (m+1) z := by
  rw [uu_l, uu_l]
  refine Prod.ext ?_ ?_
  · show neg m (conj m (conj m z.1)) = neg m z.1
    rw [conj_conj]
  · show conj m (neg m (conj m z.2)) = neg m z.2
    rw [conj_negv, conj_conj]

private theorem uu_uu_r (m : Nat) (z : CD F (m+1)) :
    mul (m+1) (mul (m+1) z (uu m)) (uu m) = neg (m+1) z := by
  rw [uu_r, uu_r]; rfl

private theorem dot_uu (m : Nat) (z : CD F (m+1)) : dot (m+1) z (uu m) = re0 m z.2 := by
  show dot m z.1 (null m) + dot m z.2 (eins m) = re0 m z.2
  dotaus; grind

private theorem uu_u (m : Nat) : mul (m+1) (uu m : CD F (m+1)) (uu m) = neg (m+1) (eins (m+1)) := by
  have h := uu_uu m (eins (m+1) : CD F (m+1))
  rwa [mul_eins_r] at h

/-- (b) `uz = zu` nur für `z ∈ F·1 + F·u`. -/
private theorem uu_vertauscht (h2 : (2 : F) ≠ 0) (m : Nat) (z : CD F (m+1))
    (h : mul (m+1) (uu m) z = mul (m+1) z (uu m)) :
    z = add (m+1) (smul (m+1) (re0 m z.1) (eins (m+1))) (smul (m+1) (re0 m z.2) (uu m)) := by
  rw [uu_l, uu_r] at h
  have h3 : neg m (conj m z.2) = neg m z.2 := congrArg Prod.fst h
  have h4 : conj m z.1 = z.1 := congrArg Prod.snd h
  rw [conj_spur] at h3 h4
  rw [eins_succ]
  refine Prod.ext ?_ ?_
  · show z.1 = add m (smul m (re0 m z.1) (eins m)) (smul m (re0 m z.2) (null m))
    cd_mit [h4]
  · show z.2 = add m (smul m (re0 m z.1) (null m)) (smul m (re0 m z.2) (eins m))
    cd_mit [h3]

private theorem dot_u_l (m : Nat) (x y : CD F (m+1)) :
    dot (m+1) (mul (m+1) x (uu m)) (mul (m+1) y (uu m)) = dot (m+1) x y := by
  rw [uu_r, uu_r]
  show dot m (neg m x.2) (neg m y.2) + dot m x.1 y.1 = dot m x.1 y.1 + dot m x.2 y.2
  dotaus; grind

/-! ## Zwei Einheiten, deren Rechtsmultiplikation den Betrag erhält

Ersatz für die Spur (**Lemma v5-r158.6**): zwei Basiselemente genügen. -/

private theorem zwei_einheiten : ∀ j : Nat, ∃ e f : CD F (j+2),
    re0 (j+2) e = 0 ∧ re0 (j+2) f = 0 ∧ dot (j+2) e e = 1 ∧ dot (j+2) f f = 1
      ∧ dot (j+2) e f = 0
      ∧ (∀ a, dot (j+2) (mul (j+2) a e) (mul (j+2) a e) = dot (j+2) a a)
      ∧ (∀ a, dot (j+2) (mul (j+2) a f) (mul (j+2) a f) = dot (j+2) a a)
  | 0 => by
    refine ⟨(((0 : F), (1 : F)), ((0 : F), (0 : F))), (((0 : F), (0 : F)), ((1 : F), (0 : F))),
      rfl, rfl, ?_, ?_, ?_, ?_, ?_⟩
    · show (0 : F) * 0 + 1 * 1 + (0 * 0 + 0 * 0) = 1; grind
    · show (0 : F) * 0 + 0 * 0 + (1 * 1 + 0 * 0) = 1; grind
    · show (0 : F) * 0 + 1 * 0 + (0 * 1 + 0 * 0) = 0; grind
    · rintro ⟨⟨a0, a1⟩, ⟨a2, a3⟩⟩
      have h : ∀ a0 a1 a2 a3 : F, dot 2 (mul 2 ((a0, a1), (a2, a3))
          (((0 : F), (1 : F)), ((0 : F), (0 : F)))) (mul 2 ((a0, a1), (a2, a3))
          (((0 : F), (1 : F)), ((0 : F), (0 : F)))) = a0 * a0 + a1 * a1 + (a2 * a2 + a3 * a3) := by
        intro a0 a1 a2 a3
        simp only [dot, mul, add, sub, neg, conj]
        grind
      exact h a0 a1 a2 a3
    · rintro ⟨⟨a0, a1⟩, ⟨a2, a3⟩⟩
      have h : ∀ a0 a1 a2 a3 : F, dot 2 (mul 2 ((a0, a1), (a2, a3))
          (((0 : F), (0 : F)), ((1 : F), (0 : F)))) (mul 2 ((a0, a1), (a2, a3))
          (((0 : F), (0 : F)), ((1 : F), (0 : F)))) = a0 * a0 + a1 * a1 + (a2 * a2 + a3 * a3) := by
        intro a0 a1 a2 a3
        simp only [dot, mul, add, sub, neg, conj]
        grind
      exact h a0 a1 a2 a3
  | j+1 => by
    obtain ⟨e, f, h1, h2, h3, h4, h5, h6, h7⟩ := zwei_einheiten j
    have schritt : ∀ e : CD F (j+2), re0 (j+2) e = 0 →
        (∀ a, dot (j+2) (mul (j+2) a e) (mul (j+2) a e) = dot (j+2) a a) →
        ∀ a, dot (j+3) (mul (j+3) a (paar (j+2) e (null (j+2))))
          (mul (j+3) a (paar (j+2) e (null (j+2)))) = dot (j+3) a a := by
      intro e he h a
      have e1 : mul (j+3) a (paar (j+2) e (null (j+2)))
          = paar (j+2) (mul (j+2) a.1 e) (neg (j+2) (mul (j+2) a.2 e)) := by
        refine Prod.ext ?_ ?_
        · show sub (j+2) (mul (j+2) a.1 e) (mul (j+2) (conj (j+2) (null (j+2))) a.2)
            = mul (j+2) a.1 e
          rw [conj_null']; aus; cd_linear
        · show add (j+2) (mul (j+2) (null (j+2)) a.1) (mul (j+2) a.2 (conj (j+2) e))
            = neg (j+2) (mul (j+2) a.2 e)
          rw [conj_spur, he]; aus; cd_linear
      rw [e1]
      show dot (j+2) (mul (j+2) a.1 e) (mul (j+2) a.1 e)
          + dot (j+2) (neg (j+2) (mul (j+2) a.2 e)) (neg (j+2) (mul (j+2) a.2 e))
        = dot (j+2) a.1 a.1 + dot (j+2) a.2 a.2
      dotaus; rw [h, h]; grind
    have dn : dot (j+2) (null (j+2) : CD F (j+2)) (null (j+2)) = 0 := dot_null_l _ _
    refine ⟨paar (j+2) e (null (j+2)), paar (j+2) f (null (j+2)), h1, h2, ?_, ?_, ?_,
      schritt e h1 h6, schritt f h2 h7⟩
    · show dot (j+2) e e + dot (j+2) (null (j+2)) (null (j+2)) = 1
      rw [h3, dn]; grind
    · show dot (j+2) f f + dot (j+2) (null (j+2)) (null (j+2)) = 1
      rw [h4, dn]; grind
    · show dot (j+2) e f + dot (j+2) (null (j+2)) (null (j+2)) = 0
      rw [h5, dn]; grind

/-! ## Der Beweis von (B) -/

/-- Kern des Widerspruchs: `ax = 0` für alle `x ∈ {1, a, ã, u}^⊥` erzwingt `a = 0`. -/
private theorem kern_null (hr : Formalreell F) (j : Nat) (a : CD F (j+3)) (ha : InD (j+2) a)
    (h : ∀ x : CD F (j+3), InD (j+2) x → dot (j+3) a x = 0
      → dot (j+3) x (mul (j+3) a (uu (j+2))) = 0 → mul (j+3) a x = null (j+3)) :
    a = null (j+3) := by
  by_cases hN : dot (j+3) a a = 0
  · exact hr _ a hN
  exfalso
  obtain ⟨e, f, e1, e2, e3, e4, e5, e6, e7⟩ := zwei_einheiten (F := F) j
  have daa : dot (j+3) a (mul (j+3) a (uu (j+2))) = 0 := by
    rw [uu_r]
    show dot (j+2) a.1 (neg (j+2) a.2) + dot (j+2) a.2 a.1 = 0
    dotaus; rw [dot_comm (j+2) a.2]; grind
  have duu : dot (j+3) (mul (j+3) a (uu (j+2))) (mul (j+3) a (uu (j+2))) = dot (j+3) a a :=
    dot_u_l _ _ _
  have hau : InD (j+2) (mul (j+3) a (uu (j+2))) := by
    rw [uu_r]; exact ⟨by show re0 (j+2) (neg (j+2) a.2) = 0; rw [re0_neg, ha.2]; grind, ha.1⟩
  have hq : mul (j+3) a a = neg (j+3) (smul (j+3) (dot (j+3) a a) (eins (j+3))) :=
    rein_quadrat (j+3) a ha.1
  have haau : mul (j+3) a (mul (j+3) a (uu (j+2)))
      = neg (j+3) (smul (j+3) (dot (j+3) a a) (uu (j+2))) := by
    rw [regel_f _ a a ha ha, hq, mul_neg, smul_r, mul_eins_r]
  -- `a y` für `y ∈ D`
  have ay : ∀ y : CD F (j+3), InD (j+2) y → mul (j+3) a y
      = neg (j+3) (add (j+3) (smul (j+3) (dot (j+3) a y) (eins (j+3)))
          (smul (j+3) (dot (j+3) y (mul (j+3) a (uu (j+2)))) (uu (j+2)))) := by
    intro y hy
    have h0 := h (sub (j+3) (sub (j+3) (smul (j+3) (dot (j+3) a a) y) (smul (j+3) (dot (j+3) a y) a))
      (smul (j+3) (dot (j+3) y (mul (j+3) a (uu (j+2)))) (mul (j+3) a (uu (j+2)))))
      ⟨by show re0 (j+2) (sub (j+2) (sub (j+2) (smul (j+2) _ y.1) (smul (j+2) _ a.1))
              (smul (j+2) _ (mul (j+3) a (uu (j+2))).1)) = 0
          rw [re0_sub, re0_sub, re0_smul, re0_smul, re0_smul, hy.1, ha.1, hau.1]; grind,
       by show re0 (j+2) (sub (j+2) (sub (j+2) (smul (j+2) _ y.2) (smul (j+2) _ a.2))
              (smul (j+2) _ (mul (j+3) a (uu (j+2))).2)) = 0
          rw [re0_sub, re0_sub, re0_smul, re0_smul, re0_smul, hy.2, ha.2, hau.2]; grind⟩
      (by rw [dot_sub_r, dot_sub_r, dot_smul_r, dot_smul_r, dot_smul_r, daa]; grind)
      (by rw [dot_sub_l, dot_sub_l, dot_smul_l, dot_smul_l, dot_smul_l, daa, duu]; grind)
    rw [sub_r, sub_r, smul_r, smul_r, smul_r, haau, hq] at h0
    have h1 : add (j+3) (mul (j+3) a y) (add (j+3) (smul (j+3) (dot (j+3) a y) (eins (j+3)))
          (smul (j+3) (dot (j+3) y (mul (j+3) a (uu (j+2)))) (uu (j+2)))) = null (j+3) := by
      apply skal_null _ (dot (j+3) a a) hN
      cd_mit [h0]
    cd_mit [h1]
  -- `|a|² = ⟨a, y⟩² + ⟨y, ã⟩²` für die Einheiten `(e, 0)`
  have norm : ∀ e : CD F (j+2), re0 (j+2) e = 0 →
      (∀ a, dot (j+2) (mul (j+2) a e) (mul (j+2) a e) = dot (j+2) a a) →
      dot (j+2) a.1 a.1 + dot (j+2) a.2 a.2
        = dot (j+2) a.1 e * dot (j+2) a.1 e + dot (j+2) a.2 e * dot (j+2) a.2 e := by
    intro e he hi
    have h0 := ay (paar (j+2) e (null (j+2)))
      ⟨he, by show re0 (j+2) (null (j+2)) = 0; rw [← dot_eins, dot_null_l]⟩
    have c1 : dot (j+3) a (paar (j+2) e (null (j+2))) = dot (j+2) a.1 e := by
      show dot (j+2) a.1 e + dot (j+2) a.2 (null (j+2)) = _
      dotaus; grind
    have c2 : dot (j+3) (paar (j+2) e (null (j+2))) (mul (j+3) a (uu (j+2)))
        = - dot (j+2) a.2 e := by
      rw [uu_r]
      show dot (j+2) e (neg (j+2) a.2) + dot (j+2) (null (j+2)) a.1 = _
      dotaus; rw [dot_comm (j+2) e]; grind
    rw [c1, c2, eins_succ] at h0
    have h3 : sub (j+2) (mul (j+2) a.1 e) (mul (j+2) (conj (j+2) (null (j+2))) a.2)
        = neg (j+2) (add (j+2) (smul (j+2) (dot (j+2) a.1 e) (eins (j+2)))
            (smul (j+2) (- dot (j+2) a.2 e) (null (j+2)))) := congrArg Prod.fst h0
    have h4 : add (j+2) (mul (j+2) (null (j+2)) a.1) (mul (j+2) a.2 (conj (j+2) e))
        = neg (j+2) (add (j+2) (smul (j+2) (dot (j+2) a.1 e) (null (j+2)))
            (smul (j+2) (- dot (j+2) a.2 e) (eins (j+2)))) := congrArg Prod.snd h0
    rw [conj_null', mul_null_l] at h3
    rw [conj_spur, he, mul_null_l, sub_r, smul_r] at h4
    have h5 : mul (j+2) a.1 e = smul (j+2) (- dot (j+2) a.1 e) (eins (j+2)) := by cd_mit [h3]
    have h6 : mul (j+2) a.2 e = smul (j+2) (- dot (j+2) a.2 e) (eins (j+2)) := by cd_mit [h4]
    have i1 := hi a.1
    have i2 := hi a.2
    rw [h5] at i1
    rw [h6] at i2
    simp only [dot_smul_r, dot_eins, re0_smul, re0_eins] at i1 i2
    grind
  have n1 := norm e e1 e6
  have n2 := norm f e2 e7
  -- Summe von Quadraten: `|a|² + |r₁|² + |r₂|² = 0`
  let r : CD F (j+2) → CD F (j+2) := fun z =>
    sub (j+2) (sub (j+2) z (smul (j+2) (dot (j+2) z e) e)) (smul (j+2) (dot (j+2) z f) f)
  have rr : ∀ z, dot (j+2) (r z) (r z) = dot (j+2) z z - dot (j+2) z e * dot (j+2) z e
      - dot (j+2) z f * dot (j+2) z f := by
    intro z
    show dot (j+2) (sub (j+2) (sub (j+2) z _) _) (sub (j+2) (sub (j+2) z _) _) = _
    simp only [dot_sub_l, dot_sub_r, dot_smul_l, dot_smul_r, e3, e4, e5, dot_comm (j+2) f e,
      dot_comm (j+2) e z, dot_comm (j+2) f z]
    grind
  have h9 := hr (j+4) (paar (j+3) a (paar (j+2) (r a.1) (r a.2))) (by
    show dot (j+2) a.1 a.1 + dot (j+2) a.2 a.2
      + (dot (j+2) (r a.1) (r a.1) + dot (j+2) (r a.2) (r a.2)) = 0
    rw [rr, rr]; grind)
  have h10 : a = null (j+3) := congrArg Prod.fst h9
  exact hN (by rw [h10, dot_null_l])

/-- (B) für `a ∈ D` und `b ⊥ a`: dann ist `b = 0` oder `a = 0`. -/
private theorem b_orth (h2 : (2 : F) ≠ 0) (hr : Formalreell F) (j : Nat) (a b : CD F (j+3))
    (ha : InD (j+2) a) (hb : re0 (j+3) b = 0) (hab : dot (j+3) a b = 0)
    (S : ∀ x : CD F (j+3), assoz (j+3) a x b = null (j+3)) :
    a = null (j+3) ∨ b = null (j+3) := by
  by_cases hb0 : b = null (j+3)
  · exact .inr hb0
  refine .inl (kern_null hr j a ha ?_)
  have hau0 : dot (j+3) a (uu (j+2)) = 0 := by rw [dot_uu]; exact ha.2
  have hq : mul (j+3) a a = neg (j+3) (smul (j+3) (dot (j+3) a a) (eins (j+3))) :=
    rein_quadrat (j+3) a ha.1
  have haau : mul (j+3) a (mul (j+3) a (uu (j+2)))
      = neg (j+3) (smul (j+3) (dot (j+3) a a) (uu (j+2))) := by
    rw [regel_f _ a a ha ha, hq, mul_neg, smul_r, mul_eins_r]
  -- `b = b' + q u`, `z = a b'`
  obtain ⟨q, hqd⟩ : ∃ q, q = re0 (j+2) b.2 := ⟨_, rfl⟩
  obtain ⟨b', hb'⟩ : ∃ b', b' = sub (j+3) b (smul (j+3) q (uu (j+2))) := ⟨_, rfl⟩
  have hbb : b = add (j+3) b' (smul (j+3) q (uu (j+2))) := by rw [hb']; cd_linear
  have hD' : InD (j+2) b' := by
    rw [hb']
    constructor
    · show re0 (j+2) (sub (j+2) b.1 (smul (j+2) q (null (j+2)))) = 0
      have : re0 (j+2) b.1 = 0 := hb
      rw [re0_sub, re0_smul, this, ← dot_eins, dot_null_l]; grind
    · show re0 (j+2) (sub (j+2) b.2 (smul (j+2) q (eins (j+2)))) = 0
      rw [re0_sub, re0_smul, re0_eins]; grind
  obtain ⟨z, hz⟩ : ∃ z, z = mul (j+3) a b' := ⟨_, rfl⟩
  have huz : mul (j+3) (uu (j+2)) z = mul (j+3) z (uu (j+2)) := by
    have h0 := S (uu (j+2))
    unfold assoz at h0
    rw [hbb] at h0
    simp only [mul_add_rechts, smul_r] at h0
    have k1 : mul (j+3) (uu (j+2)) b' = neg (j+3) (mul (j+3) b' (uu (j+2))) := by
      rw [regel_e _ b' hD']; cd_linear
    rw [regel_c _ a b' hD', uu_uu_r, uu_u, k1, mul_neg, regel_f _ a b' ha hD', mul_neg,
      mul_eins_r, ← hz] at h0
    cd_mit [h0]
  have hz1 := uu_vertauscht h2 _ z huz
  obtain ⟨s, hs⟩ : ∃ s, s = re0 (j+2) z.2 := ⟨_, rfl⟩
  have hz0 : re0 (j+2) z.1 = 0 := by
    show re0 (j+3) z = 0
    rw [← dot_eins, hz, adj1, mul_eins_r, conj_spur]
    have : re0 (j+3) a = 0 := ha.1
    have e0 : re0 (j+3) b' = 0 := hD'.1
    rw [this, hb']
    rw [hb'] at e0
    simp only [dot_sub_l, dot_sub_r, dot_smul_l, dot_smul_r, dot_eins]
    rw [e0, dot_comm _ b, hab, dot_comm _ (uu (j+2)), hau0]
    grind
  rw [hz0, ← hs] at hz1
  have hab1 : mul (j+3) a b = add (j+3) (smul (j+3) s (uu (j+2)))
      (smul (j+3) q (mul (j+3) a (uu (j+2)))) := by
    rw [hbb, mul_add_rechts, smul_r, ← hz]
    cd_mit [hz1]
  -- `|a|² b = −s ã + q |a|² u`
  have hNb : smul (j+3) (dot (j+3) a a) b
      = sub (j+3) (smul (j+3) (q * dot (j+3) a a) (uu (j+2)))
          (smul (j+3) s (mul (j+3) a (uu (j+2)))) := by
    have h0 := S a
    unfold assoz at h0
    rw [hab1, hq, neg_mul, smul_l, mul_eins_l, mul_add_rechts, smul_r, smul_r, haau] at h0
    cd_mit [h0]
  intro x hx hax hxau
  by_cases hN : dot (j+3) a a = 0
  · rw [hr _ a hN, mul_null_l]
  -- `ax ∈ D`
  have rx : re0 (j+3) (mul (j+3) a x) = 0 := by
    have : re0 (j+3) a = 0 := ha.1
    have ex : re0 (j+3) x = 0 := hx.1
    rw [← dot_eins, adj1, mul_eins_r, conj_spur, this]
    simp only [dot_sub_r, dot_smul_r, dot_eins]
    rw [ex, dot_comm, hax]; grind
  have adjs : ∀ y y' : CD F (j+3), dot (j+3) (mul (j+3) a y) y'
      = - dot (j+3) y (mul (j+3) a y') := by
    intro y y'
    have : re0 (j+3) a = 0 := ha.1
    rw [adj1, conj_spur, this, sub_l, smul_l]
    simp only [dot_sub_r, dot_smul_r]; grind
  have dx : InD (j+2) (mul (j+3) a x) := by
    refine ⟨rx, ?_⟩
    rw [← dot_uu, adjs, hxau]; grind
  have hxa : mul (j+3) x a = neg (j+3) (mul (j+3) a x) := by
    rw [mul_polar _ a x, hax, show re0 (j+3) a = 0 from ha.1, show re0 (j+3) x = 0 from hx.1]
    cd_linear
  have t1 : assoz (j+3) a x (uu (j+2))
      = smul (j+3) (-2) (mul (j+3) (uu (j+2)) (mul (j+3) a x)) := by
    unfold assoz
    rw [regel_e _ _ dx, regel_f _ a x ha hx]; cd_linear
  have t2 : assoz (j+3) a x (mul (j+3) a (uu (j+2)))
      = smul (j+3) (-2) (mul (j+3) (uu (j+2)) (mul (j+3) a (mul (j+3) a x))) := by
    unfold assoz
    rw [regel_f _ _ a dx ha, regel_f _ x a hx ha, flex, hxa]
    simp only [mul_neg]
    rw [regel_d _ a _ ha]; cd_linear
  have t3 : smul (j+3) s (mul (j+3) a (mul (j+3) a x))
      = smul (j+3) (q * dot (j+3) a a) (mul (j+3) a x) := by
    have h0 := congrArg (assoz (j+3) a x) hNb
    rw [assoz_smul_r, S x, assoz_sub_r, assoz_smul_r, assoz_smul_r, t1, t2] at h0
    have h1 : mul (j+3) (uu (j+2)) (sub (j+3) (smul (j+3) s (mul (j+3) a (mul (j+3) a x)))
        (smul (j+3) (q * dot (j+3) a a) (mul (j+3) a x))) = null (j+3) := by
      apply skal_null _ 2 h2
      rw [sub_r, smul_r, smul_r]
      cd_mit [h0]
    have h3 := congrArg (mul (j+3) (uu (j+2))) h1
    rw [uu_uu, mul_null_r] at h3
    cd_mit [h3]
  have t4 : dot (j+3) (mul (j+3) a (mul (j+3) a x)) (mul (j+3) a x) = 0 := by
    have h0 := adjs (mul (j+3) a x) (mul (j+3) a x)
    rw [dot_comm _ (mul (j+3) a x) (mul (j+3) a (mul (j+3) a x))] at h0
    grind
  apply hr
  by_cases hq0 : q = 0
  · have hs0 : s ≠ 0 := by
      intro hs0
      apply hb0
      apply skal_null _ _ hN
      rw [hNb, hq0, hs0]; cd_linear
    have h5 : mul (j+3) a (mul (j+3) a x) = null (j+3) := by
      apply skal_null _ s hs0
      rw [t3, hq0]; cd_linear
    rw [adjs, h5, dot_null_r]; grind
  · have h5 := congrArg (fun v => dot (j+3) v (mul (j+3) a x)) t3
    simp only [dot_smul_l] at h5
    rw [t4] at h5
    grind

/-- (B) für `a ∈ D`. -/
private theorem b_kern (h2 : (2 : F) ≠ 0) (hr : Formalreell F) (j : Nat) (a b : CD F (j+3))
    (ha : InD (j+2) a) (hb : re0 (j+3) b = 0)
    (S : ∀ x : CD F (j+3), assoz (j+3) a x b = null (j+3)) : LinAbh (j+3) a b := by
  by_cases hN : dot (j+3) a a = 0
  · have := hr _ a hN
    refine ⟨1, 0, .inl (by grind), ?_⟩
    rw [this]; cd_linear
  have h := b_orth h2 hr j a (sub (j+3) (smul (j+3) (dot (j+3) a a) b) (smul (j+3) (dot (j+3) a b) a))
    ha (by rw [re0_sub, re0_smul, re0_smul, hb, show re0 (j+3) a = 0 from ha.1]; grind)
    (by rw [dot_sub_r, dot_smul_r, dot_smul_r]; grind)
    (fun x => by rw [assoz_sub_r, assoz_smul_r, assoz_smul_r, S, assoz_flex]; cd_linear)
  rcases h with h | h
  · exact absurd (by rw [h, dot_null_l]) hN
  · exact ⟨-dot (j+3) a b, dot (j+3) a a, .inr hN, by cd_mit [h]⟩

private theorem b_voll (h2 : (2 : F) ≠ 0) (hr : Formalreell F) (j : Nat) (a b : CD F (j+3))
    (ha : re0 (j+3) a = 0) (hb : re0 (j+3) b = 0)
    (S : ∀ x : CD F (j+3), assoz (j+3) a x b = null (j+3)) : LinAbh (j+3) a b := by
  by_cases h0 : re0 (j+2) a.2 = 0
  · exact b_kern h2 hr j a b ⟨ha, h0⟩ hb S
  have ha' : re0 (j+2) a.1 = 0 := ha
  have hb' : re0 (j+2) b.1 = 0 := hb
  have S' : ∀ x, assoz (j+3) b x a = null (j+3) := by
    intro x; rw [assoz_anti, S x]; cd_linear
  obtain ⟨c, d, hcd, h⟩ := b_kern h2 hr j
    (sub (j+3) (smul (j+3) (re0 (j+2) b.2) a) (smul (j+3) (re0 (j+2) a.2) b)) a
    ⟨by show re0 (j+2) (sub (j+2) (smul (j+2) _ a.1) (smul (j+2) _ b.1)) = 0
        rw [re0_sub, re0_smul, re0_smul, ha', hb']; grind,
     by show re0 (j+2) (sub (j+2) (smul (j+2) _ a.2) (smul (j+2) _ b.2)) = 0
        rw [re0_sub, re0_smul, re0_smul]; grind⟩ ha
    (fun x => by rw [assoz_sub_l, assoz_smul_l, assoz_smul_l, S', assoz_flex]; cd_linear)
  refine ⟨c * re0 (j+2) b.2 + d, -(c * re0 (j+2) a.2), ?_, by cd_mit [h]⟩
  by_cases hc : c = 0
  · left; cases hcd <;> grind
  · right; grind
end Koerper

private theorem moreno_B_kern {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (h : ∀ x : CD F n, assoz n a x b = null n) : LinAbh n a b := by
  obtain ⟨j, rfl⟩ : ∃ j, n = j + 3 := ⟨n - 3, by omega⟩
  have h2 := zwei_ne hc
  exact b_voll h2 hr j a b (rein_re0 h2 _ a ha) (rein_re0 h2 _ b hb) h

/-! ## Die Zielaussagen -/

/-- **Lemma v5-r158.4 (a)**: `⟨xy, z⟩ = ⟨y, x̄z⟩ = ⟨x, zȳ⟩`. -/
theorem adjungierte {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    dot n (mul n x y) z = dot n y (mul n (conj n x) z)
      ∧ dot n (mul n x y) z = dot n x (mul n z (conj n y)) := by
  exact ⟨adj1 n x y z, adj2 n x y z⟩

/-- **Lemma v5-r158.5 (a)**: das flexible Gesetz `(xy)x = x(yx)` auf jeder Stufe. -/
theorem flexibel {F : Type} [CommRing F] (n : Nat) (x y : CD F n) :
    mul n (mul n x y) x = mul n x (mul n y x) := by
  exact flex n x y

/-- **Lemma v5-r158.5 (b)**: `(x, y, z) = −(z, y, x)`. -/
theorem assoz_antisymm {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    assoz n x y z = neg n (assoz n z y x) := by
  exact assoz_anti n x y z

/-- **Theoremlet v5-r158.3 (A), Richtung „⇒“**: ist `(a, b)` mit reinen `a, b` ein alternatives
Element von `A_{n+1}`, `n ≥ 3`, so sind `a` und `b` alternative Elemente von `A_n` und linear
abhängig. -/
theorem moreno_hin {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (hab : AltEl (n+1) (paar n a b)) :
    AltEl n a ∧ AltEl n b ∧ LinAbh n a b := by
  exact hin (zwei_ne hc) hr n a b ha hb (moreno_B_kern hc hr n hn a b ha hb) hab

/-- **Theoremlet v5-r158.3 (A), Richtung „⇐“**: sind die reinen `a, b` alternative Elemente von
`A_n` und linear abhängig, so ist `(a, b)` ein alternatives Element von `A_{n+1}`. -/
theorem moreno_rueck {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (haa : AltEl n a) (hbb : AltEl n b) (hab : LinAbh n a b) :
    AltEl (n+1) (paar n a b) := by
  exact rueck (zwei_ne hc) n a b ha hb haa hbb hab

/-- **Theoremlet v5-r158.3 (A)**. -/
theorem moreno_A {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b) :
    AltEl (n+1) (paar n a b) ↔ (AltEl n a ∧ AltEl n b ∧ LinAbh n a b) := by
  exact ⟨moreno_hin hc hr n hn a b ha hb,
    fun h => moreno_rueck hc hr n hn a b ha hb h.1 h.2.1 h.2.2⟩

/-- **Theoremlet v5-r158.3 (B)**: sind `a, b` rein in `A_n`, `n ≥ 3`, und ist `(a, x, b) = 0`
für alle `x`, so sind `a` und `b` linear abhängig. -/
theorem moreno_B {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (a b : CD F n) (ha : Rein n a) (hb : Rein n b)
    (h : ∀ x : CD F n, assoz n a x b = null n) :
    LinAbh n a b := by
  exact moreno_B_kern hc hr n hn a b ha hb h

end QSFormal.Kopienturm
