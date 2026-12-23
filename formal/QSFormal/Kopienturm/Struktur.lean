import QSFormal.Kopienturm.Grund

/-!
# H639, Teil 1 des Satzes: Bilinearität, Strukturformel, Symmetrie von `M_n`, `K_n(v, v) = |v|² f₀`

Über jedem kommutativen Ring `F`, für jede Stufe.
-/

namespace QSFormal.Kopienturm
open Lean Grind

attribute [local instance] gesetzeR_von_ring

private theorem smul_nullf {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n (0 : F) x = null n := by cd_linear

private theorem mul_null_links {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n (null n) x = null n := by
  have h := (smul_mul (0 : F) n (null n) x).1
  rwa [smul_nullf n (null n), smul_nullf] at h

private theorem mul_null_rechts {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n x (null n) = null n := by
  have h := (smul_mul (0 : F) n x (null n)).2
  rwa [smul_nullf n (null n), smul_nullf] at h

private theorem ofFn_null {F : Type} [CommRing F] : ∀ (n : Nat) (f : Nat → F),
    (∀ c, f c = 0) → ofFn n f = null n
  | 0, _, h => h 0
  | n+1, f, h => Prod.ext (ofFn_null n f h) (ofFn_null n _ (fun _ => h _))

private theorem basis_succ {F : Type} [CommRing F] (n : Nat) :
    basis (α := F) (n+1) 0 = (basis n 0, null n) := by
  refine Prod.ext rfl ?_
  refine ofFn_null n _ (fun c => ?_)
  have h : 2^n + c ≠ 0 := by
    have := Nat.two_pow_pos n
    omega
  simp only [h, ↓reduceIte]

private theorem conj_null {F : Type} [CommRing F] : ∀ (n : Nat),
    conj n (null (α := F) n) = null n
  | 0 => rfl
  | n+1 => Prod.ext (conj_null n) (by show neg n (null n) = null (α := F) n; cd_linear)

private theorem conj_basis {F : Type} [CommRing F] : ∀ (n : Nat),
    conj n (basis (α := F) n 0) = basis n 0
  | 0 => rfl
  | n+1 => by
    rw [basis_succ]
    refine Prod.ext (conj_basis n) ?_
    show neg n (null n) = null (α := F) n
    cd_linear

private theorem conj_add {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    conj n (add n x y) = add n (conj n x) (conj n y)
  | 0, _, _ => rfl
  | n+1, x, y => by
    refine Prod.ext (conj_add n x.1 y.1) ?_
    show neg n (add n x.2 y.2) = add n (neg n x.2) (neg n y.2)
    cd_linear

/-- `e₀` ist beidseitige Eins des Turms. -/
theorem eins_mul {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n (basis n 0) x = x ∧ mul n x (basis n 0) = x := by
  induction n with
  | zero =>
    exact ⟨Semiring.one_mul (α := F) x, Semiring.mul_one (α := F) x⟩
  | succ n ih =>
    obtain ⟨x1, x2⟩ := x
    rw [basis_succ]
    constructor
    · refine Prod.ext ?_ ?_
      · show sub n (mul n (basis n 0) x1) (mul n (conj n x2) (null n)) = x1
        rw [(ih x1).1, mul_null_rechts]
        cd_linear
      · show add n (mul n x2 (basis n 0)) (mul n (null n) (conj n x1)) = x2
        rw [(ih x2).2, mul_null_links]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show sub n (mul n x1 (basis n 0)) (mul n (conj n (null n)) x2) = x1
        rw [(ih x1).2, conj_null, mul_null_links]
        cd_linear
      · show add n (mul n (null n) x1) (mul n x2 (conj n (basis n 0))) = x2
        rw [conj_basis, (ih x2).2, mul_null_links]
        cd_linear

private theorem mul_add_beide {F : Type} [CommRing F] : ∀ (n : Nat) (x y z : CD F n),
    mul n (add n x y) z = add n (mul n x z) (mul n y z)
      ∧ mul n x (add n y z) = add n (mul n x y) (mul n x z)
  | 0, x, y, z => ⟨Semiring.right_distrib (α := F) x y z, Semiring.left_distrib (α := F) x y z⟩
  | n+1, x, y, z => by
    have hl : ∀ a b c : CD F n, mul n (add n a b) c = add n (mul n a c) (mul n b c) :=
      fun a b c => (mul_add_beide n a b c).1
    have hr : ∀ a b c : CD F n, mul n a (add n b c) = add n (mul n a b) (mul n a c) :=
      fun a b c => (mul_add_beide n a b c).2
    obtain ⟨x1, x2⟩ := x
    obtain ⟨y1, y2⟩ := y
    obtain ⟨z1, z2⟩ := z
    constructor
    · refine Prod.ext ?_ ?_
      · show sub n (mul n (add n x1 y1) z1) (mul n (conj n z2) (add n x2 y2))
          = add n (sub n (mul n x1 z1) (mul n (conj n z2) x2))
              (sub n (mul n y1 z1) (mul n (conj n z2) y2))
        rw [hl, hr]
        cd_linear
      · show add n (mul n z2 (add n x1 y1)) (mul n (add n x2 y2) (conj n z1))
          = add n (add n (mul n z2 x1) (mul n x2 (conj n z1)))
              (add n (mul n z2 y1) (mul n y2 (conj n z1)))
        rw [hl, hr]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show sub n (mul n x1 (add n y1 z1)) (mul n (conj n (add n y2 z2)) x2)
          = add n (sub n (mul n x1 y1) (mul n (conj n y2) x2))
              (sub n (mul n x1 z1) (mul n (conj n z2) x2))
        rw [conj_add, hl, hr]
        cd_linear
      · show add n (mul n (add n y2 z2) x1) (mul n x2 (conj n (add n y1 z1)))
          = add n (add n (mul n y2 x1) (mul n x2 (conj n y1)))
              (add n (mul n z2 x1) (mul n x2 (conj n z1)))
        rw [conj_add, hl, hr]
        cd_linear

/-- Das Produkt des Turms ist additiv im ersten Argument. -/
theorem mul_add_links {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n (add n x y) z = add n (mul n x z) (mul n y z) := by
  exact (mul_add_beide n x y z).1

/-- Das Produkt des Turms ist additiv im zweiten Argument. -/
theorem mul_add_rechts {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n x (add n y z) = add n (mul n x y) (mul n x z) := by
  exact (mul_add_beide n x y z).2

/-- `M_n` ist symmetrisch. -/
theorem dirMul_symm {F : Type} [CommRing F] (k : Nat) (v w : CD F k) :
    dirMul k v w = dirMul k w v := by
  induction k with
  | zero => exact CommSemiring.mul_comm (α := F) v w
  | succ k ih =>
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    refine Prod.ext ?_ ?_
    · show sub k (dirMul k v1 w1) (dirMul k w2 v2) = sub k (dirMul k w1 v1) (dirMul k v2 w2)
      rw [ih v1 w1, ih w2 v2]
    · show sub k (neg k (dirMul k w2 v1)) (dirMul k v2 w1)
        = sub k (neg k (dirMul k v2 w1)) (dirMul k w2 v1)
      cd_linear

private theorem dirMul_add_beide {F : Type} [CommRing F] : ∀ (k : Nat) (u v w : CD F k),
    dirMul k (add k u v) w = add k (dirMul k u w) (dirMul k v w)
      ∧ dirMul k u (add k v w) = add k (dirMul k u v) (dirMul k u w)
  | 0, x, y, z => ⟨Semiring.right_distrib (α := F) x y z, Semiring.left_distrib (α := F) x y z⟩
  | k+1, u, v, w => by
    have hl : ∀ a b c : CD F k, dirMul k (add k a b) c = add k (dirMul k a c) (dirMul k b c) :=
      fun a b c => (dirMul_add_beide k a b c).1
    have hr : ∀ a b c : CD F k, dirMul k a (add k b c) = add k (dirMul k a b) (dirMul k a c) :=
      fun a b c => (dirMul_add_beide k a b c).2
    obtain ⟨u1, u2⟩ := u
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    constructor
    · refine Prod.ext ?_ ?_
      · show sub k (dirMul k (add k u1 v1) w1) (dirMul k w2 (add k u2 v2))
          = add k (sub k (dirMul k u1 w1) (dirMul k w2 u2))
              (sub k (dirMul k v1 w1) (dirMul k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (neg k (dirMul k w2 (add k u1 v1))) (dirMul k (add k u2 v2) w1)
          = add k (sub k (neg k (dirMul k w2 u1)) (dirMul k u2 w1))
              (sub k (neg k (dirMul k w2 v1)) (dirMul k v2 w1))
        rw [hl, hr]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show sub k (dirMul k u1 (add k v1 w1)) (dirMul k (add k v2 w2) u2)
          = add k (sub k (dirMul k u1 v1) (dirMul k v2 u2))
              (sub k (dirMul k u1 w1) (dirMul k w2 u2))
        rw [hl, hr]
        cd_linear
      · show sub k (neg k (dirMul k (add k v2 w2) u1)) (dirMul k u2 (add k v1 w1))
          = add k (sub k (neg k (dirMul k v2 u1)) (dirMul k u2 v1))
              (sub k (neg k (dirMul k w2 u1)) (dirMul k u2 w1))
        rw [hl, hr]
        cd_linear

/-- `M_n` ist additiv im ersten Argument. -/
theorem dirMul_add {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    dirMul k (add k u v) w = add k (dirMul k u w) (dirMul k v w) := by
  exact (dirMul_add_beide k u v w).1

private theorem dirMul_smul_beide {F : Type} [CommRing F] (c : F) : ∀ (k : Nat) (v w : CD F k),
    dirMul k (smul k c v) w = smul k c (dirMul k v w)
      ∧ dirMul k v (smul k c w) = smul k c (dirMul k v w)
  | 0, v, w => ⟨gesetz_links (α := F) c v w, gesetz_rechts (α := F) c v w⟩
  | k+1, v, w => by
    have hl : ∀ a b : CD F k, dirMul k (smul k c a) b = smul k c (dirMul k a b) :=
      fun a b => (dirMul_smul_beide c k a b).1
    have hr : ∀ a b : CD F k, dirMul k a (smul k c b) = smul k c (dirMul k a b) :=
      fun a b => (dirMul_smul_beide c k a b).2
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    constructor
    · refine Prod.ext ?_ ?_
      · show sub k (dirMul k (smul k c v1) w1) (dirMul k w2 (smul k c v2))
          = smul k c (sub k (dirMul k v1 w1) (dirMul k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (neg k (dirMul k w2 (smul k c v1))) (dirMul k (smul k c v2) w1)
          = smul k c (sub k (neg k (dirMul k w2 v1)) (dirMul k v2 w1))
        rw [hl, hr]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show sub k (dirMul k v1 (smul k c w1)) (dirMul k (smul k c w2) v2)
          = smul k c (sub k (dirMul k v1 w1) (dirMul k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (neg k (dirMul k (smul k c w2) v1)) (dirMul k v2 (smul k c w1))
          = smul k c (sub k (neg k (dirMul k w2 v1)) (dirMul k v2 w1))
        rw [hl, hr]
        cd_linear

/-- `M_n` ist homogen im ersten Argument. -/
theorem dirMul_smul {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    dirMul k (smul k c v) w = smul k c (dirMul k v w) := by
  exact (dirMul_smul_beide c k v w).1

/-- `K_n(v, v) = |v|² f₀`. -/
theorem kern_diag {F : Type} [CommRing F] (k : Nat) (v : CD F k) :
    kern k v v = smul k (dot k v v) (basis k 0) := by
  induction k with
  | zero => exact (Semiring.mul_one (α := F) _).symm
  | succ k ih =>
    obtain ⟨v1, v2⟩ := v
    rw [basis_succ]
    refine Prod.ext ?_ ?_
    · show add k (kern k v1 v1) (kern k v2 v2)
        = smul k (dot k v1 v1 + dot k v2 v2) (basis k 0)
      rw [ih v1, ih v2, add_smul3]
    · show sub k (kern k v2 v1) (kern k v2 v1)
        = smul k (dot k v1 v1 + dot k v2 v2) (null k)
      cd_linear

/-- Polarisation: `K_n(v, w) + K_n(w, v) = 2 ⟨v, w⟩ f₀`. -/
theorem kern_polar {F : Type} [CommRing F] (k : Nat) (v w : CD F k) :
    add k (kern k v w) (kern k w v) = smul k (2 * dot k v w) (basis k 0) := by
  induction k with
  | zero =>
    show HMul.hMul (α := F) (β := F) (γ := F) v w + HMul.hMul (α := F) (β := F) (γ := F) w v
      = HMul.hMul (α := F) (β := F) (γ := F)
          (2 * HMul.hMul (α := F) (β := F) (γ := F) v w) (1 : F)
    generalize (show F from v) = a
    generalize (show F from w) = b
    grind
  | succ k ih =>
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    rw [basis_succ]
    refine Prod.ext ?_ ?_
    · show add k (add k (kern k v1 w1) (kern k w2 v2)) (add k (kern k w1 v1) (kern k v2 w2))
        = smul k (2 * (dot k v1 w1 + dot k v2 w2)) (basis k 0)
      apply koord_ext
      intro i hi
      have h1 := congrArg (fun x => koord k x i) (ih v1 w1)
      have h2 := congrArg (fun x => koord k x i) (ih v2 w2)
      simp only [koord_add, koord_smul] at h1 h2 ⊢
      grind
    · show add k (sub k (kern k w2 v1) (kern k v2 w1)) (sub k (kern k v2 w1) (kern k w2 v1))
        = smul k (2 * (dot k v1 w1 + dot k v2 w2)) (null k)
      cd_linear

section Fest
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

/-- Für imaginäre Oktonionen ist `Re(p q) = −⟨p, q⟩`. -/
theorem re_mul_imag {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    reO (mul 3 p q) = -(dot 3 p q) := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  obtain ⟨⟨⟨q0, q1⟩, ⟨q2, q3⟩⟩, ⟨⟨q4, q5⟩, ⟨q6, q7⟩⟩⟩ := q
  simp only [reO] at hp hq
  simp only [reO, dot, mul, add, sub, neg, conj]
  grind

private theorem imO_mul_tausch {F : Type} [CommRing F] (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) :
    imO (mul 3 q p) = neg 3 (imO (mul 3 p q)) := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  obtain ⟨⟨⟨q0, q1⟩, ⟨q2, q3⟩⟩, ⟨⟨q4, q5⟩, ⟨q6, q7⟩⟩⟩ := q
  simp only [reO] at hp hq
  simp only [imO, mul, add, sub, neg, conj, Prod.mk.injEq]
  and_intros <;> grind

private theorem reO_mul_tausch {F : Type} [CommRing F] (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) :
    reO (mul 3 q p) = reO (mul 3 p q) := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  obtain ⟨⟨⟨q0, q1⟩, ⟨q2, q3⟩⟩, ⟨⟨q4, q5⟩, ⟨q6, q7⟩⟩⟩ := q
  simp only [reO] at hp hq
  simp only [reO, mul, add, sub, neg, conj]
  grind

private theorem imO_add_reellO {F : Type} [CommRing F] (x : CD F 3) :
    add 3 (imO x) (reellO (reO x)) = x := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  simp only [imO, reellO, reO, add, Prod.mk.injEq]
  and_intros <;> grind

end Fest

/-- **Strukturformel** für jede Stufe und beliebige imaginäre Oktonionen `p, q`:
`(p ⊗ v)(q ⊗ w) = Im(p q) ⊗ M_n(v, w) + Re(p q) · (1 ⊗ K_n(v, w))`.
Mit `Re(p q) = −⟨p, q⟩` (`re_mul_imag`) und `Im(p q) = p × q = ½(p q − q p)` (`kreuz_im`,
Datei `Ergaenzung.lean`) ist das Teil 1 des Satzes; dass `K_n` bilinear ist, steht in
`kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts` (ebenda). -/
theorem struktur_allgemein {F : Type} [CommRing F] (k : Nat) (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) (v w : CD F k) :
    mul (k+3) (tensor k p v) (tensor k q w)
      = add (k+3) (tensor k (imO (mul 3 p q)) (dirMul k v w))
          (tensor k (reellO (reO (mul 3 p q))) (kern k v w)) := by
  induction k generalizing p q with
  | zero =>
    show mul 3 (smul (α := F) 3 v p) (smul (α := F) 3 w q)
      = add 3 (smul (α := F) 3 (HMul.hMul (α := F) (β := F) (γ := F) v w) (imO (mul 3 p q)))
          (smul (α := F) 3 (HMul.hMul (α := F) (β := F) (γ := F) v w)
            (reellO (reO (mul 3 p q))))
    rw [← smul_add', imO_add_reellO]
    exact smul_smul_mul (α := F) v w 3 p q
  | succ k ih =>
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    have h1 := ih p q hp hq
    have h2 := ih q p hq hp
    rw [imO_mul_tausch p q hp hq, reO_mul_tausch p q hp hq] at h2
    have hc : ∀ u : CD F k, conj (k+3) (tensor k q u) = neg (k+3) (tensor k q u) :=
      fun u => conj_tensor q (conj_imag q hq) k u
    refine Prod.ext ?_ ?_
    · show sub (k+3) (mul (k+3) (tensor k p v1) (tensor k q w1))
          (mul (k+3) (conj (k+3) (tensor k q w2)) (tensor k p v2))
        = add (k+3)
            (tensor k (imO (mul 3 p q)) (sub k (dirMul k v1 w1) (dirMul k w2 v2)))
            (tensor k (reellO (reO (mul 3 p q))) (add k (kern k v1 w1) (kern k w2 v2)))
      rw [hc, neg_mul, h1, h2]
      cd_linear
    · show add (k+3) (mul (k+3) (tensor k q w2) (tensor k p v1))
          (mul (k+3) (tensor k p v2) (conj (k+3) (tensor k q w1)))
        = add (k+3)
            (tensor k (imO (mul 3 p q)) (sub k (neg k (dirMul k w2 v1)) (dirMul k v2 w1)))
            (tensor k (reellO (reO (mul 3 p q))) (sub k (kern k w2 v1) (kern k v2 w1)))
      rw [hc, mul_neg, h1, h2]
      cd_linear

end QSFormal.Kopienturm
