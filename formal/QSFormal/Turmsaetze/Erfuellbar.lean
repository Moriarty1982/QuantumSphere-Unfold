import QSFormal.Turmsaetze.Sorten

/-!
# Die Voraussetzungen der drei Sätze sind erfüllbar (Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-- Keine rationale Zahl hat das Quadrat 3. -/
private theorem kein_quadrat3 (q : Rat) (h : q * q = 3) : False := by
  have h2 : q ^ 2 = 3 := by rw [Rat.pow_succ, Rat.pow_succ, Rat.pow_zero, Rat.one_mul]; exact h
  have h3 : q.num ^ 2 = 3 := by rw [← Rat.num_pow, h2]; rfl
  have h4 : q.num.natAbs * q.num.natAbs = 3 := by
    rw [← Int.natAbs_mul, show q.num * q.num = 3 by
      rw [← h3, Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]]
    rfl
  generalize q.num.natAbs = n at h4
  match n, h4 with
  | 0, h4 => simp at h4
  | 1, h4 => simp at h4
  | m+2, h4 =>
    have : 2 * 2 ≤ (m+2) * (m+2) := Nat.mul_le_mul (by omega) (by omega)
    omega

private theorem kein_wurzel3 (x y : Rat) (h : x * x = 3 * (y * y)) : x = 0 ∧ y = 0 := by
  by_cases hy : y = 0
  · subst hy
    have hx : x * x = 0 := by rw [h]; grind
    rcases Rat.mul_eq_zero.mp hx with h0 | h0 <;> exact ⟨h0, rfl⟩
  · exact (kein_quadrat3 (x / y) (by grind)).elim

/-- `x + y √3`. -/
@[ext] private structure Q3 where
  x : Rat
  y : Rat

private instance (n : Nat) : OfNat Q3 n := ⟨⟨(n : Rat), 0⟩⟩
private instance : NatCast Q3 := ⟨fun n => ⟨(n : Rat), 0⟩⟩
private instance : IntCast Q3 := ⟨fun i => ⟨(i : Rat), 0⟩⟩
private instance : Add Q3 := ⟨fun a b => ⟨a.x + b.x, a.y + b.y⟩⟩
private instance : Sub Q3 := ⟨fun a b => ⟨a.x - b.x, a.y - b.y⟩⟩
private instance : Neg Q3 := ⟨fun a => ⟨-a.x, -a.y⟩⟩
private instance : Mul Q3 := ⟨fun a b => ⟨a.x * b.x + 3 * (a.y * b.y), a.x * b.y + a.y * b.x⟩⟩
private instance : SMul Nat Q3 := ⟨fun n a => ⟨(n : Rat) * a.x, (n : Rat) * a.y⟩⟩
private instance : SMul Int Q3 := ⟨fun i a => ⟨(i : Rat) * a.x, (i : Rat) * a.y⟩⟩

private def Q3.norm (a : Q3) : Rat := a.x * a.x - 3 * (a.y * a.y)
private instance : Inv Q3 := ⟨fun a => ⟨a.x / a.norm, -(a.y / a.norm)⟩⟩
private instance : Div Q3 := ⟨fun a b => a * b⁻¹⟩

private def Q3.npow (a : Q3) : Nat → Q3
  | 0 => 1
  | n+1 => Q3.npow a n * a
private instance : HPow Q3 Nat Q3 := ⟨Q3.npow⟩

private def Q3.zpow (a : Q3) : Int → Q3
  | .ofNat n => Q3.npow a n
  | .negSucc n => (Q3.npow a (n+1))⁻¹
private instance : HPow Q3 Int Q3 := ⟨Q3.zpow⟩

@[simp] private theorem Q3.add_x (a b : Q3) : (a + b).x = a.x + b.x := rfl
@[simp] private theorem Q3.add_y (a b : Q3) : (a + b).y = a.y + b.y := rfl
@[simp] private theorem Q3.sub_x (a b : Q3) : (a - b).x = a.x - b.x := rfl
@[simp] private theorem Q3.sub_y (a b : Q3) : (a - b).y = a.y - b.y := rfl
@[simp] private theorem Q3.neg_x (a : Q3) : (-a).x = -a.x := rfl
@[simp] private theorem Q3.neg_y (a : Q3) : (-a).y = -a.y := rfl
@[simp] private theorem Q3.mul_x (a b : Q3) : (a * b).x = a.x * b.x + 3 * (a.y * b.y) := rfl
@[simp] private theorem Q3.mul_y (a b : Q3) : (a * b).y = a.x * b.y + a.y * b.x := rfl
@[simp] private theorem Q3.zero_x : (0 : Q3).x = 0 := rfl
@[simp] private theorem Q3.zero_y : (0 : Q3).y = 0 := rfl
@[simp] private theorem Q3.one_x : (1 : Q3).x = 1 := rfl
@[simp] private theorem Q3.one_y : (1 : Q3).y = 0 := rfl

private theorem Q3.mul_assoc' (a b c : Q3) : a * b * c = a * (b * c) := by
  ext <;> simp only [Q3.mul_x, Q3.mul_y] <;> grind
private theorem Q3.mul_one' (a : Q3) : a * 1 = a := by
  ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.one_x, Q3.one_y] <;> grind
private theorem Q3.one_mul' (a : Q3) : 1 * a = a := by
  ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.one_x, Q3.one_y] <;> grind

private theorem Q3.zero_ne_one' : (0 : Q3) ≠ 1 := by
  intro h
  have : (0 : Rat) = 1 := congrArg Q3.x h
  exact absurd this (by decide)

private theorem Q3.inv_zero' : (0 : Q3)⁻¹ = 0 := by
  ext
  · show (0 : Rat) / Q3.norm 0 = 0
    rw [Rat.div_def, Rat.zero_mul]
  · show -((0 : Rat) / Q3.norm 0) = 0
    rw [Rat.div_def, Rat.zero_mul]; rfl

private theorem Q3.mul_inv_cancel' (a : Q3) (ha : a ≠ 0) : a * a⁻¹ = 1 := by
  have hn : a.norm ≠ 0 := by
    intro h
    have h' : a.x * a.x = 3 * (a.y * a.y) := by unfold Q3.norm at h; grind
    obtain ⟨hx, hy⟩ := kein_wurzel3 _ _ h'
    exact ha (Q3.ext hx hy)
  have hi : a.norm * a.norm⁻¹ = 1 := Rat.mul_inv_cancel _ hn
  ext
  · show a.x * (a.x / a.norm) + 3 * (a.y * -(a.y / a.norm)) = 1
    rw [Rat.div_def, Rat.div_def, ← hi]
    generalize a.norm⁻¹ = m
    unfold Q3.norm
    grind
  · show a.x * -(a.y / a.norm) + a.y * (a.x / a.norm) = 0
    rw [Rat.div_def, Rat.div_def]
    grind

private theorem Q3.inv_one' : (1 : Q3)⁻¹ = 1 := by
  have h := Q3.mul_inv_cancel' 1 (fun h => Q3.zero_ne_one' h.symm)
  rwa [Q3.one_mul'] at h

private theorem Q3.inv_inv' (a : Q3) : a⁻¹⁻¹ = a := by
  by_cases ha : a = 0
  · subst ha; rw [Q3.inv_zero', Q3.inv_zero']
  · have h1 := Q3.mul_inv_cancel' a ha
    have hb : a⁻¹ ≠ 0 := by
      intro h
      rw [h] at h1
      have : a * 0 = (0 : Q3) := by
        ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.zero_x, Q3.zero_y] <;> grind
      rw [this] at h1
      exact Q3.zero_ne_one' h1
    have h2 := Q3.mul_inv_cancel' a⁻¹ hb
    calc a⁻¹⁻¹ = (a * a⁻¹) * a⁻¹⁻¹ := by rw [h1, Q3.one_mul']
      _ = a * (a⁻¹ * a⁻¹⁻¹) := Q3.mul_assoc' _ _ _
      _ = a := by rw [h2, Q3.mul_one']

private instance : Field Q3 where
  add_zero a := by ext <;> simp only [Q3.add_x, Q3.add_y, Q3.zero_x, Q3.zero_y] <;> grind
  add_comm a b := by ext <;> simp only [Q3.add_x, Q3.add_y] <;> grind
  add_assoc a b c := by ext <;> simp only [Q3.add_x, Q3.add_y] <;> grind
  mul_assoc := Q3.mul_assoc'
  mul_comm a b := by ext <;> simp only [Q3.mul_x, Q3.mul_y] <;> grind
  mul_one := Q3.mul_one'
  one_mul := Q3.one_mul'
  left_distrib a b c := by
    ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.add_x, Q3.add_y] <;> grind
  right_distrib a b c := by
    ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.add_x, Q3.add_y] <;> grind
  zero_mul a := by ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.zero_x, Q3.zero_y] <;> grind
  mul_zero a := by ext <;> simp only [Q3.mul_x, Q3.mul_y, Q3.zero_x, Q3.zero_y] <;> grind
  pow_zero _ := rfl
  pow_succ _ _ := rfl
  ofNat_succ n := by
    ext
    · show ((n + 1 : Nat) : Rat) = (n : Rat) + ((1 : Nat) : Rat)
      exact Rat.natCast_add _ _
    · show (0 : Rat) = 0 + 0
      rw [Rat.add_zero]
  ofNat_eq_natCast _ := rfl
  nsmul_eq_natCast_mul n a := by
    ext
    · show (n : Rat) * a.x = (n : Rat) * a.x + 3 * (0 * a.y)
      grind
    · show (n : Rat) * a.y = (n : Rat) * a.y + 0 * a.x
      grind
  neg_add_cancel a := by
    ext <;> simp only [Q3.add_x, Q3.add_y, Q3.neg_x, Q3.neg_y, Q3.zero_x, Q3.zero_y] <;> grind
  sub_eq_add_neg a b := by
    ext <;> simp only [Q3.add_x, Q3.add_y, Q3.neg_x, Q3.neg_y, Q3.sub_x, Q3.sub_y] <;> grind
  neg_zsmul i a := by
    ext
    · show ((-i : Int) : Rat) * a.x = -((i : Rat) * a.x)
      rw [Rat.intCast_neg, Rat.neg_mul]
    · show ((-i : Int) : Rat) * a.y = -((i : Rat) * a.y)
      rw [Rat.intCast_neg, Rat.neg_mul]
  zsmul_natCast_eq_nsmul _ _ := rfl
  intCast_ofNat _ := rfl
  intCast_neg i := by
    ext
    · show ((-i : Int) : Rat) = -(i : Rat)
      exact Rat.intCast_neg _
    · show (0 : Rat) = -0
      decide
  div_eq_mul_inv _ _ := rfl
  zero_ne_one := Q3.zero_ne_one'
  inv_zero := Q3.inv_zero'
  mul_inv_cancel := Q3.mul_inv_cancel' _
  zpow_zero _ := rfl
  zpow_succ _ _ := rfl
  zpow_neg a n := by
    match n with
    | .ofNat 0 => exact Q3.inv_one'.symm
    | .ofNat (_+1) => rfl
    | .negSucc _ => exact (Q3.inv_inv' _).symm

private theorem Q3.quad_nonneg (a : Rat) : 0 ≤ a * a := by
  rcases (Rat.le_total : 0 ≤ a ∨ a ≤ 0) with ha | ha
  · exact Rat.mul_nonneg ha ha
  · have h' : 0 ≤ -a := by grind
    have := Rat.mul_nonneg h' h'
    grind

/-- Der rationale Teil von `⟨x, x⟩` ist nichtnegativ und verschwindet nur für `x = 0`. -/
private theorem Q3.dot_pos : ∀ (n : Nat) (x : CD Q3 n),
    0 ≤ (dot n x x).x ∧ ((dot n x x).x = 0 → x = null n) := by
  intro n
  induction n with
  | zero =>
    intro x
    obtain ⟨a, b⟩ : Q3 := x
    have ha := Q3.quad_nonneg a
    have hb := Q3.quad_nonneg b
    refine ⟨?_, ?_⟩
    · show 0 ≤ a * a + 3 * (b * b)
      grind
    · intro h
      change a * a + 3 * (b * b) = 0 at h
      have ha0 : a * a = 0 := by grind
      have hb0 : b * b = 0 := by grind
      have ha' : a = 0 := by rcases Rat.mul_eq_zero.mp ha0 with h0 | h0 <;> exact h0
      have hb' : b = 0 := by rcases Rat.mul_eq_zero.mp hb0 with h0 | h0 <;> exact h0
      subst ha'
      subst hb'
      rfl
  | succ n ih =>
    intro x
    obtain ⟨x1, x2⟩ := x
    have h1 := ih x1
    have h2 := ih x2
    refine ⟨?_, ?_⟩
    · show 0 ≤ (dot n x1 x1).x + (dot n x2 x2).x
      exact Rat.add_nonneg h1.1 h2.1
    · intro h
      change (dot n x1 x1).x + (dot n x2 x2).x = 0 at h
      have e1 : (dot n x1 x1).x = 0 := by grind
      have e2 : (dot n x2 x2).x = 0 := by grind
      rw [h1.2 e1, h2.2 e2]
      rfl

private theorem Q3.formalreell : Formalreell Q3 := by
  intro n x h
  exact (Q3.dot_pos n x).2 (by rw [h]; rfl)

/-- Es gibt einen Körper der Charakteristik 0, der formal reell ist und `1/2` und `√3` enthält
(nämlich `ℚ(√3)`). -/
theorem turmsaetze_erfuellbar :
    ∃ (F : Type) (_ : Field F) (h w : F),
      2 * h = 1 ∧ w * w = 3 ∧ (∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) ∧ Formalreell F := by
  refine ⟨Q3, inferInstance, ⟨1/2, 0⟩, ⟨0, 1⟩, ?_, ?_, ?_, Q3.formalreell⟩
  · ext
    · show ((2 : Nat) : Rat) * (1/2) + 3 * (0 * 0) = ((1 : Nat) : Rat)
      decide +kernel
    · show ((2 : Nat) : Rat) * 0 + 0 * (1/2) = 0
      decide +kernel
  · ext
    · show (0 : Rat) * 0 + 3 * (1 * 1) = ((3 : Nat) : Rat)
      decide +kernel
    · show (0 : Rat) * 1 + 1 * 0 = 0
      decide +kernel
  · intro n hn h
    have : (n : Rat) = ((0 : Nat) : Rat) := congrArg Q3.x h
    have := Rat.natCast_inj.mp this
    omega

end QSFormal.Kopienturm
