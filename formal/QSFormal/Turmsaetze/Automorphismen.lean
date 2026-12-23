import QSFormal.Turmsaetze.Moreno

/-!
# Die volle Automorphismengruppe einer Verdopplung (Theoremlet v5-r159.3, Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-! ## Hilfssätze: Realteil, Konjugation, reine Elemente -/

private theorem a1_eins_succ {F : Type} [CommRing F] (n : Nat) :
    eins (F := F) (n+1) = (eins n, null n) := by
  refine Prod.ext rfl ?_
  apply koord_ext
  intro i hi
  rw [koord_null]
  show koord n (ofFn n _) i = 0
  rw [koord_ofFn n _ i hi]
  have h : 2^n + i ≠ 0 := by
    have := Nat.two_pow_pos n
    omega
  simp only [h, ↓reduceIte]

private theorem a1_re0_add {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    re0 n (add n x y) = re0 n x + re0 n y
  | 0, _, _ => rfl
  | n+1, x, y => a1_re0_add n x.1 y.1

private theorem a1_re0_sub {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    re0 n (sub n x y) = re0 n x - re0 n y
  | 0, _, _ => rfl
  | n+1, x, y => a1_re0_sub n x.1 y.1

private theorem a1_re0_neg {F : Type} [CommRing F] : ∀ (n : Nat) (x : CD F n),
    re0 n (neg n x) = - re0 n x
  | 0, _ => rfl
  | n+1, x => a1_re0_neg n x.1

private theorem a1_re0_smul {F : Type} [CommRing F] : ∀ (n : Nat) (c : F) (x : CD F n),
    re0 n (smul n c x) = c * re0 n x
  | 0, _, _ => rfl
  | n+1, c, x => a1_re0_smul n c x.1

private theorem a1_re0_conj {F : Type} [CommRing F] : ∀ (n : Nat) (x : CD F n),
    re0 n (conj n x) = re0 n x
  | 0, _ => rfl
  | n+1, x => a1_re0_conj n x.1

private theorem a1_re0_null {F : Type} [CommRing F] : ∀ (n : Nat), re0 n (null (α := F) n) = 0
  | 0 => rfl
  | n+1 => a1_re0_null n

private theorem a1_re0_eins {F : Type} [CommRing F] : ∀ (n : Nat), re0 n (eins (F := F) n) = 1
  | 0 => rfl
  | n+1 => by rw [a1_eins_succ]; exact a1_re0_eins n

/-- `x̄ = 2 Re x − x`. -/
private theorem a1_conj_eq {F : Type} [CommRing F] : ∀ (n : Nat) (x : CD F n),
    conj n x = sub n (smul n (2 * re0 n x) (eins n)) x
  | 0, x => by
    show (show F from x) = 2 * (show F from x) * 1 - (show F from x)
    grind
  | n+1, x => by
    rw [a1_eins_succ]
    refine Prod.ext ?_ ?_
    · exact a1_conj_eq n x.1
    · show neg n x.2 = sub n (smul n (2 * re0 n x.1) (null n)) x.2
      cd_linear

private theorem a1_conj_conj {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    conj n (conj n x) = x := by
  rw [a1_conj_eq n (conj n x), a1_re0_conj, a1_conj_eq n x]
  cd_linear

private theorem a1_conj_add {F : Type} [CommRing F] (n : Nat) (x y : CD F n) :
    conj n (add n x y) = add n (conj n x) (conj n y) := by
  rw [a1_conj_eq, a1_conj_eq n x, a1_conj_eq n y, a1_re0_add]
  cd_linear

private theorem a1_conj_sub {F : Type} [CommRing F] (n : Nat) (x y : CD F n) :
    conj n (sub n x y) = sub n (conj n x) (conj n y) := by
  rw [a1_conj_eq, a1_conj_eq n x, a1_conj_eq n y, a1_re0_sub]
  cd_linear

private theorem a1_conj_neg {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    conj n (neg n x) = neg n (conj n x) := by
  rw [a1_conj_eq, a1_conj_eq n x, a1_re0_neg]
  cd_linear

private theorem a1_conj_eins {F : Type} [CommRing F] (n : Nat) :
    conj n (eins (F := F) n) = eins n := by
  rw [a1_conj_eq, a1_re0_eins]
  cd_linear

private theorem a1_mul_sub_links {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n (sub n x y) z = sub n (mul n x z) (mul n y z) := by
  rw [sub_eq_add_neg', mul_add_links, neg_mul, ← sub_eq_add_neg']

private theorem a1_mul_sub_rechts {F : Type} [CommRing F] (n : Nat) (x y z : CD F n) :
    mul n x (sub n y z) = sub n (mul n x y) (mul n x z) := by
  rw [sub_eq_add_neg', mul_add_rechts, mul_neg, ← sub_eq_add_neg']

/-- `conj (x y) = ȳ x̄`. -/
private theorem a1_conj_mul {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    conj n (mul n x y) = mul n (conj n y) (conj n x)
  | 0, x, y => CommSemiring.mul_comm (α := F) x y
  | n+1, x, y => by
    obtain ⟨x1, x2⟩ := x
    obtain ⟨y1, y2⟩ := y
    refine Prod.ext ?_ ?_
    · show conj n (sub n (mul n x1 y1) (mul n (conj n y2) x2))
        = sub n (mul n (conj n y1) (conj n x1)) (mul n (conj n (neg n x2)) (neg n y2))
      rw [a1_conj_sub, a1_conj_mul n x1 y1, a1_conj_mul n (conj n y2) x2, a1_conj_conj,
        a1_conj_neg, neg_mul, mul_neg, neg_neg']
    · show neg n (add n (mul n y2 x1) (mul n x2 (conj n y1)))
        = add n (mul n (neg n x2) (conj n y1)) (mul n (neg n y2) (conj n (conj n x1)))
      rw [a1_conj_conj, neg_mul, neg_mul]
      cd_linear

private theorem a1_dot_conj {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    dot n (conj n x) (conj n y) = dot n x y
  | 0, _, _ => rfl
  | n+1, x, y => by
    have hn : ∀ (m : Nat) (a b : CD F m), dot m (neg m a) (neg m b) = dot m a b := by
      intro m
      induction m with
      | zero =>
        intro a b
        show -(show F from a) * -(show F from b) = (show F from a) * (show F from b)
        grind
      | succ m ih =>
        intro a b
        show dot m _ _ + dot m _ _ = dot m _ _ + dot m _ _
        exact congr (congrArg _ (ih a.1 b.1)) (ih a.2 b.2)
    show dot n _ _ + dot n _ _ = dot n _ _ + dot n _ _
    exact congr (congrArg _ (a1_dot_conj n x.1 y.1)) (hn n x.2 y.2)

private theorem a1_dot_symm {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    dot n x y = dot n y x
  | 0, x, y => CommSemiring.mul_comm (α := F) x y
  | n+1, x, y => by
    show dot n x.1 y.1 + dot n x.2 y.2 = dot n y.1 x.1 + dot n y.2 x.2
    rw [a1_dot_symm n x.1 y.1, a1_dot_symm n x.2 y.2]

private theorem a1_dot_neg_rechts {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    dot n x (neg n y) = - dot n x y
  | 0, x, y => by
    show (show F from x) * -(show F from y) = -((show F from x) * (show F from y))
    grind
  | n+1, x, y => by
    show dot n x.1 (neg n y.1) + dot n x.2 (neg n y.2) = -(dot n x.1 y.1 + dot n x.2 y.2)
    rw [a1_dot_neg_rechts n x.1 y.1, a1_dot_neg_rechts n x.2 y.2]
    grind

/-- `Re (x y) = ⟨x, ȳ⟩`. -/
private theorem a1_re0_mul {F : Type} [CommRing F] : ∀ (n : Nat) (x y : CD F n),
    re0 n (mul n x y) = dot n x (conj n y)
  | 0, _, _ => rfl
  | n+1, x, y => by
    show re0 n (sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2))
      = dot n x.1 (conj n y.1) + dot n x.2 (neg n y.2)
    rw [a1_re0_sub, a1_re0_mul n x.1 y.1, a1_re0_mul n (conj n y.2) x.2, a1_dot_conj,
      a1_dot_neg_rechts, a1_dot_symm n y.2 x.2]
    grind

private theorem a1_dot_re0 {F : Type} [CommRing F] (n : Nat) (x y : CD F n) :
    dot n x y = re0 n (mul n x (conj n y)) := by
  rw [a1_re0_mul, a1_conj_conj]

/-- Jedes Element ist `α · 1 + p` mit `Re p = 0`. -/
private theorem a1_zerl {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    ∃ (c : F) (p : CD F n), re0 n p = 0 ∧ x = add n (smul n c (eins n)) p := by
  refine ⟨re0 n x, sub n x (smul n (re0 n x) (eins n)), ?_, by cd_linear⟩
  rw [a1_re0_sub, a1_re0_smul, a1_re0_eins]
  grind

private theorem a1_re0_zerl {F : Type} [CommRing F] (n : Nat) (c : F) (p : CD F n)
    (hp : re0 n p = 0) : re0 n (add n (smul n c (eins n)) p) = c := by
  rw [a1_re0_add, a1_re0_smul, a1_re0_eins, hp]
  grind

private theorem a1_conj_rein {F : Type} [CommRing F] (n : Nat) (p : CD F n)
    (hp : re0 n p = 0) : conj n p = neg n p := by
  rw [a1_conj_eq, hp]
  cd_linear

/-- Für reine `p, q`: `p q = s + r` und `q p = s − r` mit reinem `r`. -/
private theorem a1_produkt_rein {F : Type} [CommRing F] (n : Nat) (p q : CD F n)
    (hp : re0 n p = 0) (hq : re0 n q = 0) :
    ∃ (s : F) (r : CD F n), re0 n r = 0 ∧ mul n p q = add n (smul n s (eins n)) r
      ∧ mul n q p = sub n (smul n s (eins n)) r := by
  obtain ⟨s, r, hr, he⟩ := a1_zerl n (mul n p q)
  refine ⟨s, r, hr, he, ?_⟩
  have h := a1_conj_mul n p q
  rw [a1_conj_rein n p hp, a1_conj_rein n q hq, neg_mul, mul_neg, neg_neg', he, a1_conj_add,
    a1_conj_rein n r hr, conj_smul, a1_conj_eins] at h
  rw [← h, sub_eq_add_neg']

private theorem a1_eins_mul {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n (eins n) x = x := (eins_mul n x).1

private theorem a1_mul_eins {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    mul n x (eins n) = x := (eins_mul n x).2

private theorem a1_smul_l {F : Type} [CommRing F] (n : Nat) (c : F) (x y : CD F n) :
    mul n (smul n c x) y = smul n c (mul n x y) := (smul_mul c n x y).1

private theorem a1_smul_r {F : Type} [CommRing F] (n : Nat) (c : F) (x y : CD F n) :
    mul n x (smul n c y) = smul n c (mul n x y) := (smul_mul c n x y).2

/-! ## `ψ` auf zerlegten Paaren -/

private theorem a1_psi_zerl {F : Type} [CommRing F] (h w : F) (n : Nat) (a b : F)
    (p q : CD F n) (hp : re0 n p = 0) (hq : re0 n q = 0) :
    psi h w n (add n (smul n a (eins n)) p, add n (smul n b (eins n)) q)
      = (add n (smul n a (eins n)) (add n (smul n (-h) p) (smul n (h * w) q)),
         add n (smul n b (eins n)) (add n (smul n (-(h * w)) p) (smul n (-h) q))) := by
  refine Prod.ext ?_ ?_
  · show add n (sub n (smul n (re0 n (add n (smul n a (eins n)) p)) (eins n)) (smul n h
        (sub n (add n (smul n a (eins n)) p) (smul n (re0 n (add n (smul n a (eins n)) p))
          (eins n))))) (smul n (h * w)
        (sub n (add n (smul n b (eins n)) q) (smul n (re0 n (add n (smul n b (eins n)) q))
          (eins n)))) = _
    rw [a1_re0_zerl n a p hp, a1_re0_zerl n b q hq]
    cd_linear
  · show sub n (sub n (smul n (re0 n (add n (smul n b (eins n)) q)) (eins n)) (smul n (h * w)
        (sub n (add n (smul n a (eins n)) p) (smul n (re0 n (add n (smul n a (eins n)) p))
          (eins n))))) (smul n h
        (sub n (add n (smul n b (eins n)) q) (smul n (re0 n (add n (smul n b (eins n)) q))
          (eins n)))) = _
    rw [a1_re0_zerl n a p hp, a1_re0_zerl n b q hq]
    cd_linear

private theorem a1_re0_komb {F : Type} [CommRing F] (n : Nat) (a b : F) (p q : CD F n)
    (hp : re0 n p = 0) (hq : re0 n q = 0) : re0 n (add n (smul n a p) (smul n b q)) = 0 := by
  rw [a1_re0_add, a1_re0_smul, a1_re0_smul, hp, hq]
  grind

private theorem a1_psi_mul {F : Type} [CommRing F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) (x y : CD F (n+1)) :
    psi h w n (mul (n+1) x y) = mul (n+1) (psi h w n x) (psi h w n y) := by
  obtain ⟨x1, x2⟩ := x
  obtain ⟨y1, y2⟩ := y
  obtain ⟨a, p, hp, rfl⟩ := a1_zerl n x1
  obtain ⟨b, q, hq, rfl⟩ := a1_zerl n x2
  obtain ⟨c, r, hr, rfl⟩ := a1_zerl n y1
  obtain ⟨d, v, hv, rfl⟩ := a1_zerl n y2
  rw [a1_psi_zerl h w n a b p q hp hq, a1_psi_zerl h w n c d r v hr hv]
  obtain ⟨s1, t1, ht1, e1, f1⟩ := a1_produkt_rein n p r hp hr
  obtain ⟨s2, t2, ht2, e2, f2⟩ := a1_produkt_rein n p v hp hv
  obtain ⟨s3, t3, ht3, e3, f3⟩ := a1_produkt_rein n q r hq hr
  obtain ⟨s4, t4, ht4, e4, f4⟩ := a1_produkt_rein n q v hq hv
  have hpr : mul (n+1) (add n (smul n a (eins n)) p, add n (smul n b (eins n)) q)
        (add n (smul n c (eins n)) r, add n (smul n d (eins n)) v)
      = (add n (smul n (a * c + s1 - b * d + s4) (eins n))
          (add n (add n (smul n a r) (smul n c p)) (add n (add n t1 (neg n t4))
            (add n (smul n b v) (smul n (-d) q)))),
         add n (smul n (a * d + s2 + b * c - s3) (eins n))
          (add n (add n (smul n a v) (smul n d p)) (add n (add n (neg n t2) (neg n t3))
            (add n (smul n (-b) r) (smul n c q))))) := by
    refine Prod.ext ?_ ?_
    · show sub n (mul n _ _) (mul n (conj n _) _) = _
      simp only [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n v hv, mul_add_links,
        mul_add_rechts, a1_smul_l, a1_smul_r, a1_eins_mul, a1_mul_eins, neg_mul, e1, f4]
      cd_linear
    · show add n (mul n _ _) (mul n _ (conj n _)) = _
      simp only [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n r hr, mul_add_links,
        mul_add_rechts, a1_smul_l, a1_smul_r, a1_eins_mul, a1_mul_eins, mul_neg, f2, e3]
      cd_linear
  rw [hpr, a1_psi_zerl]
  · refine Prod.ext ?_ ?_
    · show _ = sub n (mul n _ _) (mul n (conj n _) _)
      simp only [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n v hv, a1_conj_rein n r hr,
        mul_add_links, mul_add_rechts, a1_smul_l, a1_smul_r, a1_eins_mul, a1_mul_eins, neg_mul,
        e1, e2, e3, e4, f1, f2, f3, f4]
      cd_linear
    · show _ = add n (mul n _ _) (mul n _ (conj n _))
      simp only [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n v hv, a1_conj_rein n r hr,
        mul_add_links, mul_add_rechts, a1_smul_l, a1_smul_r, a1_eins_mul, a1_mul_eins, mul_neg,
        e1, e2, e3, e4, f1, f2, f3, f4]
      cd_linear
  · simp only [a1_re0_add, a1_re0_smul, a1_re0_neg, hp, hq, hr, hv, ht1, ht4]
    grind
  · simp only [a1_re0_add, a1_re0_smul, a1_re0_neg, hp, hq, hr, hv, ht2, ht3]
    grind

private theorem a1_psi_add {F : Type} [CommRing F] (h w : F) (n : Nat) (x y : CD F (n+1)) :
    psi h w n (add (n+1) x y) = add (n+1) (psi h w n x) (psi h w n y) := by
  refine Prod.ext ?_ ?_
  · show add n (sub n (smul n (re0 n (add n x.1 y.1)) (eins n)) (smul n h (sub n (add n x.1 y.1)
        (smul n (re0 n (add n x.1 y.1)) (eins n))))) (smul n (h * w) (sub n (add n x.2 y.2)
        (smul n (re0 n (add n x.2 y.2)) (eins n))))
      = add n (add n (sub n (smul n (re0 n x.1) (eins n)) (smul n h (sub n x.1
        (smul n (re0 n x.1) (eins n))))) (smul n (h * w) (sub n x.2 (smul n (re0 n x.2) (eins n)))))
        (add n (sub n (smul n (re0 n y.1) (eins n)) (smul n h (sub n y.1
        (smul n (re0 n y.1) (eins n))))) (smul n (h * w) (sub n y.2 (smul n (re0 n y.2) (eins n)))))
    rw [a1_re0_add, a1_re0_add]
    cd_linear
  · show sub n (sub n (smul n (re0 n (add n x.2 y.2)) (eins n)) (smul n (h * w) (sub n
        (add n x.1 y.1) (smul n (re0 n (add n x.1 y.1)) (eins n))))) (smul n h (sub n
        (add n x.2 y.2) (smul n (re0 n (add n x.2 y.2)) (eins n))))
      = add n (sub n (sub n (smul n (re0 n x.2) (eins n)) (smul n (h * w) (sub n x.1
        (smul n (re0 n x.1) (eins n))))) (smul n h (sub n x.2 (smul n (re0 n x.2) (eins n)))))
        (sub n (sub n (smul n (re0 n y.2) (eins n)) (smul n (h * w) (sub n y.1
        (smul n (re0 n y.1) (eins n))))) (smul n h (sub n y.2 (smul n (re0 n y.2) (eins n)))))
    rw [a1_re0_add, a1_re0_add]
    cd_linear

private theorem a1_psi_smul {F : Type} [CommRing F] (h w : F) (n : Nat) (c : F)
    (x : CD F (n+1)) : psi h w n (smul (n+1) c x) = smul (n+1) c (psi h w n x) := by
  refine Prod.ext ?_ ?_
  · show add n (sub n (smul n (re0 n (smul n c x.1)) (eins n)) (smul n h (sub n (smul n c x.1)
        (smul n (re0 n (smul n c x.1)) (eins n))))) (smul n (h * w) (sub n (smul n c x.2)
        (smul n (re0 n (smul n c x.2)) (eins n))))
      = smul n c (add n (sub n (smul n (re0 n x.1) (eins n)) (smul n h (sub n x.1
        (smul n (re0 n x.1) (eins n))))) (smul n (h * w) (sub n x.2 (smul n (re0 n x.2) (eins n)))))
    rw [a1_re0_smul, a1_re0_smul]
    cd_linear
  · show sub n (sub n (smul n (re0 n (smul n c x.2)) (eins n)) (smul n (h * w) (sub n
        (smul n c x.1) (smul n (re0 n (smul n c x.1)) (eins n))))) (smul n h (sub n
        (smul n c x.2) (smul n (re0 n (smul n c x.2)) (eins n))))
      = smul n c (sub n (sub n (smul n (re0 n x.2) (eins n)) (smul n (h * w) (sub n x.1
        (smul n (re0 n x.1) (eins n))))) (smul n h (sub n x.2 (smul n (re0 n x.2) (eins n)))))
    rw [a1_re0_smul, a1_re0_smul]
    cd_linear

private theorem a1_psi_psi {F : Type} [CommRing F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) (a b : F) (p q : CD F n) (hp : re0 n p = 0) (hq : re0 n q = 0) :
    psi h w n (psi h w n (add n (smul n a (eins n)) p, add n (smul n b (eins n)) q))
      = (add n (smul n a (eins n)) (add n (smul n (-h) p) (smul n (-(h * w)) q)),
         add n (smul n b (eins n)) (add n (smul n (h * w) p) (smul n (-h) q))) := by
  rw [a1_psi_zerl h w n a b p q hp hq,
    a1_psi_zerl h w n a b _ _ (a1_re0_komb n _ _ p q hp hq) (a1_re0_komb n _ _ p q hp hq)]
  refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear

private theorem a1_psi_drei {F : Type} [CommRing F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) (x : CD F (n+1)) : psi h w n (psi h w n (psi h w n x)) = x := by
  obtain ⟨x1, x2⟩ := x
  obtain ⟨a, p, hp, rfl⟩ := a1_zerl n x1
  obtain ⟨b, q, hq, rfl⟩ := a1_zerl n x2
  rw [a1_psi_psi h2 hw n a b p q hp hq,
    a1_psi_zerl h w n a b _ _ (a1_re0_komb n _ _ p q hp hq) (a1_re0_komb n _ _ p q hp hq)]
  refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear

private theorem a1_eps_eps {F : Type} [CommRing F] (n : Nat) (x : CD F (n+1)) :
    eps n (eps n x) = x := Prod.ext rfl (neg_neg' n x.2)

private theorem a1_eps_psi_eps {F : Type} [CommRing F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (n : Nat) (x : CD F (n+1)) :
    eps n (psi h w n (eps n x)) = psi h w n (psi h w n x) := by
  obtain ⟨x1, x2⟩ := x
  obtain ⟨a, p, hp, rfl⟩ := a1_zerl n x1
  obtain ⟨b, q, hq, rfl⟩ := a1_zerl n x2
  rw [a1_psi_psi h2 hw n a b p q hp hq]
  have e : eps n (add n (smul n a (eins n)) p, add n (smul n b (eins n)) q)
      = (add n (smul n a (eins n)) p, add n (smul n (-b) (eins n)) (neg n q)) := by
    refine Prod.ext rfl ?_
    show neg n _ = _
    cd_linear
  have hq' : re0 n (neg n q) = 0 := by rw [a1_re0_neg, hq]; grind
  rw [e, a1_psi_zerl h w n a (-b) p (neg n q) hp hq']
  refine Prod.ext ?_ ?_
  · dsimp only [eps]; cd_linear
  · dsimp only [eps]; cd_linear

private theorem a1_psi_conj {F : Type} [CommRing F] (h w : F) (n : Nat) (x : CD F (n+1)) :
    psi h w n (conj (n+1) x) = conj (n+1) (psi h w n x) := by
  obtain ⟨x1, x2⟩ := x
  obtain ⟨a, p, hp, rfl⟩ := a1_zerl n x1
  obtain ⟨b, q, hq, rfl⟩ := a1_zerl n x2
  have e : conj (n+1) (add n (smul n a (eins n)) p, add n (smul n b (eins n)) q)
      = (add n (smul n a (eins n)) (neg n p), add n (smul n (-b) (eins n)) (neg n q)) := by
    refine Prod.ext ?_ ?_
    · show conj n _ = _
      rw [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n p hp]
    · show neg n _ = _
      cd_linear
  have hp' : re0 n (neg n p) = 0 := by rw [a1_re0_neg, hp]; grind
  have hq' : re0 n (neg n q) = 0 := by rw [a1_re0_neg, hq]; grind
  rw [e, a1_psi_zerl h w n a (-b) _ _ hp' hq', a1_psi_zerl h w n a b p q hp hq]
  refine Prod.ext ?_ ?_
  · show _ = conj n _
    rw [a1_conj_add, conj_smul, a1_conj_eins, a1_conj_rein n _ (a1_re0_komb n _ _ p q hp hq)]
    cd_linear
  · show _ = neg n _
    cd_linear

private theorem a1_eps_mul {F : Type} [CommRing F] (n : Nat) (x y : CD F (n+1)) :
    eps n (mul (n+1) x y) = mul (n+1) (eps n x) (eps n y) := by
  refine Prod.ext ?_ ?_
  · show sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2)
      = sub n (mul n x.1 y.1) (mul n (conj n (neg n y.2)) (neg n x.2))
    rw [a1_conj_neg, neg_mul, mul_neg, neg_neg']
  · show neg n (add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))
      = add n (mul n (neg n y.2) x.1) (mul n (neg n x.2) (conj n y.1))
    rw [neg_mul, neg_mul]
    cd_linear

/-- Ein Automorphismus mit Umkehrung aus der Potenz `f (g x) = x = g (f x)`. -/
private theorem a1_aut_von {F : Type} [CommRing F] (n : Nat) (f g : CD F n → CD F n)
    (ha : ∀ x y, f (add n x y) = add n (f x) (f y)) (hs : ∀ c x, f (smul n c x) = smul n c (f x))
    (hm : ∀ x y, f (mul n x y) = mul n (f x) (f y)) (h1 : ∀ x, f (g x) = x)
    (h2 : ∀ x, g (f x) = x) : IstAut n f where
  additiv := ha
  homogen := hs
  multiplikativ := hm
  injektiv x y h := by rw [← h2 x, h, h2]
  surjektiv y := ⟨g y, h1 y⟩

/-- **Lemma v5-r157.4 (b)**: `ε` ist ein Automorphismus von `A_{n+1}`. -/
theorem eps_aut {F : Type} [Field F] (n : Nat) : IstAut (n+1) (eps (F := F) n) := by
  refine a1_aut_von (n+1) (eps n) (eps n) ?_ ?_ (a1_eps_mul n) (a1_eps_eps n) (a1_eps_eps n)
  · intro x y
    refine Prod.ext rfl ?_
    show neg n (add n x.2 y.2) = add n (neg n x.2) (neg n y.2)
    cd_linear
  · intro c x
    refine Prod.ext rfl ?_
    show neg n (smul n c x.2) = smul n c (neg n x.2)
    cd_linear

/-- **Lemma v5-r157.4 (b)**: `ψ` ist ein Automorphismus von `A_{n+1}`. -/
theorem psi_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (n : Nat) :
    IstAut (n+1) (psi h w n) := by
  exact a1_aut_von (n+1) (psi h w n) (fun x => psi h w n (psi h w n x)) (a1_psi_add h w n)
    (a1_psi_smul h w n) (a1_psi_mul h2 hw n) (a1_psi_drei h2 hw n) (a1_psi_drei h2 hw n)

/-- **Lemma v5-r157.4 (b)**: `ε² = 1`, `ψ³ = 1`, `εψε = ψ⁻¹ = ψ²`; `ε` und `ψ` vertauschen mit der
Konjugation. -/
theorem eps_psi_relationen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) (x : CD F (n+1)) :
    eps n (eps n x) = x
      ∧ psi h w n (psi h w n (psi h w n x)) = x
      ∧ eps n (psi h w n (eps n x)) = psi h w n (psi h w n x)
      ∧ eps n (conj (n+1) x) = conj (n+1) (eps n x)
      ∧ psi h w n (conj (n+1) x) = conj (n+1) (psi h w n x) := by
  exact ⟨a1_eps_eps n x, a1_psi_drei h2 hw n x, a1_eps_psi_eps h2 hw n x, rfl,
    a1_psi_conj h w n x⟩

private theorem a1_smul_null {F : Type} [Field F] (n : Nat) (c : F) (x : CD F n) (hc : c ≠ 0)
    (h : smul n c x = null n) : x = null n := by
  have e : x = smul n c⁻¹ (smul n c x) := by cd_linear
  rw [e, h]
  cd_linear

private theorem a1_eins_ne {F : Type} [Field F] (n : Nat) : eins (F := F) n ≠ null n := by
  intro h
  have := congrArg (re0 n) h
  rw [a1_re0_eins, a1_re0_null] at this
  grind

/-- **Lemma v5-r157.4 (b)**: `ε ≠ 1`, und `ψ ≠ 1`, `ψ² ≠ 1` auf `A_{n+1}` für `n ≥ 1`. -/
theorem eps_psi_ordnung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (n : Nat) (hn : 1 ≤ n) :
    (∃ x : CD F (n+1), eps n x ≠ x)
      ∧ (∃ x : CD F (n+1), psi h w n x ≠ x)
      ∧ (∃ x : CD F (n+1), psi h w n (psi h w n x) ≠ x) := by
  have z2 : (2 : F) ≠ 0 := by grind
  have ht : h * w ≠ 0 := by
    intro e
    grind
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hp : re0 (m+1) (uu (F := F) m) = 0 := a1_re0_null m
  have hpn : uu (F := F) m ≠ null (m+1) := fun e => a1_eins_ne m (congrArg Prod.snd e)
  have h0 : re0 (m+1) (null (α := F) (m+1)) = 0 := a1_re0_null (m+1)
  have ex : ((uu (F := F) m, null (m+1)) : CD F (m+1) × CD F (m+1))
      = (add (m+1) (smul (m+1) 0 (eins (m+1))) (uu m),
         add (m+1) (smul (m+1) 0 (eins (m+1))) (null (m+1))) := by
    refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear
  refine ⟨⟨uu (m+1), ?_⟩, ⟨(uu m, null (m+1)), ?_⟩, ⟨(uu m, null (m+1)), ?_⟩⟩
  · intro e
    have e2 : neg (m+1) (eins (F := F) (m+1)) = eins (m+1) := congrArg Prod.snd e
    have := congrArg (re0 (m+1)) e2
    rw [a1_re0_neg, a1_re0_eins] at this
    grind
  · intro e
    rw [ex, a1_psi_zerl h w (m+1) 0 0 _ _ hp h0] at e
    have e2 := congrArg Prod.snd e
    dsimp only at e2
    refine hpn (a1_smul_null (m+1) (h * w) _ ht ?_)
    have e3 : smul (m+1) (h * w) (uu (F := F) m)
        = neg (m+1) (add (m+1) (smul (m+1) 0 (eins (m+1))) (add (m+1)
          (smul (m+1) (-(h * w)) (uu m)) (smul (m+1) (-h) (null (m+1))))) := by cd_linear
    rw [e3, e2]
    cd_linear
  · intro e
    rw [ex, a1_psi_psi h2 hw (m+1) 0 0 _ _ hp h0] at e
    have e2 := congrArg Prod.snd e
    dsimp only at e2
    refine hpn (a1_smul_null (m+1) (h * w) _ ht ?_)
    have e3 : smul (m+1) (h * w) (uu (F := F) m)
        = add (m+1) (smul (m+1) 0 (eins (m+1))) (add (m+1)
          (smul (m+1) (h * w) (uu m)) (smul (m+1) (-h) (null (m+1)))) := by cd_linear
    rw [e3, e2]
    cd_linear

/-! ## Automorphismen: Eins, Realteil, Konjugation -/

private theorem a1_zwei {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) :
    (2 : F) ≠ 0 := by
  have h := hc 2 (by decide)
  have e : ((2 : Nat) : F) = 2 := by
    have := Semiring.ofNat_eq_natCast (α := F) 2
    exact this.symm
  rwa [e] at h

private theorem a1_aut_eins {F : Type} [CommRing F] (n : Nat) (φ : CD F n → CD F n)
    (hφ : IstAut n φ) : φ (eins n) = eins n := by
  obtain ⟨x, hx⟩ := hφ.surjektiv (eins n)
  have h := hφ.multiplikativ (eins n) x
  rw [a1_eins_mul, hx, a1_mul_eins] at h
  exact h.symm

private theorem a1_aut_null {F : Type} [CommRing F] (n : Nat) (φ : CD F n → CD F n)
    (hφ : IstAut n φ) : φ (null n) = null n := by
  have h := hφ.homogen 0 (null n)
  have e : ∀ x : CD F n, smul n (0 : F) x = null n := fun x => by cd_linear
  rwa [e, e] at h

private theorem a1_aut_neg {F : Type} [CommRing F] (n : Nat) (φ : CD F n → CD F n)
    (hφ : IstAut n φ) (x : CD F n) : φ (neg n x) = neg n (φ x) := by
  rw [neg_eq_smul, hφ.homogen, ← neg_eq_smul]

private theorem a1_aut_sub {F : Type} [CommRing F] (n : Nat) (φ : CD F n → CD F n)
    (hφ : IstAut n φ) (x y : CD F n) : φ (sub n x y) = sub n (φ x) (φ y) := by
  rw [sub_eq_add_neg', hφ.additiv, a1_aut_neg n φ hφ, ← sub_eq_add_neg']

private theorem a1_rein_quadrat {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (n : Nat) (p : CD F n)
    (hp : re0 n p = 0) : ∃ s : F, mul n p p = smul n s (eins n) := by
  obtain ⟨s, r, _, e, f⟩ := a1_produkt_rein n p p hp hp
  refine ⟨s, ?_⟩
  have h : r = null n := by
    apply a1_smul_null n 2 r z2
    have : smul n 2 r = sub n (add n (smul n s (eins n)) r) (sub n (smul n s (eins n)) r) := by
      cd_linear
    rw [this, ← e, ← f]
    cd_linear
  rw [e, h]
  cd_linear

/-- Ein Automorphismus bildet reine Elemente auf reine ab. -/
private theorem a1_aut_rein {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (n : Nat)
    (φ : CD F n → CD F n) (hφ : IstAut n φ) (x : CD F n) (hx : re0 n x = 0) :
    re0 n (φ x) = 0 := by
  obtain ⟨s, hs⟩ := a1_rein_quadrat z2 n x hx
  obtain ⟨c, y, hy, e⟩ := a1_zerl n (φ x)
  obtain ⟨t, ht⟩ := a1_rein_quadrat z2 n y hy
  have h := hφ.multiplikativ x x
  rw [hs, hφ.homogen, a1_aut_eins n φ hφ, e] at h
  simp only [mul_add_links, mul_add_rechts, a1_smul_l, a1_smul_r, a1_eins_mul, a1_mul_eins,
    ht] at h
  have h1 := congrArg (re0 n) h
  simp only [a1_re0_add, a1_re0_smul, a1_re0_eins, hy] at h1
  have h3 : smul n (2 * c) y = null n := by
    have : smul n (2 * c) y = sub n (add n (smul n c (add n (smul n c (eins n)) y))
        (add n (smul n c y) (smul n t (eins n)))) (smul n (c * c + t) (eins n)) := by cd_linear
    rw [this, ← h]
    have h4 : s = c * c + t := by grind
    rw [h4]
    cd_linear
  rw [e, a1_re0_zerl n c y hy]
  refine Classical.byContradiction fun hc => ?_
  have hy0 := a1_smul_null n (2 * c) y (by grind) h3
  have : x = smul n c (eins n) := by
    apply hφ.injektiv
    rw [e, hφ.homogen, a1_aut_eins n φ hφ, hy0]
    cd_linear
  rw [this, a1_re0_smul, a1_re0_eins] at hx
  grind

private theorem a1_aut_re0 {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (n : Nat)
    (φ : CD F n → CD F n) (hφ : IstAut n φ) (x : CD F n) : re0 n (φ x) = re0 n x := by
  obtain ⟨c, p, hp, rfl⟩ := a1_zerl n x
  rw [hφ.additiv, hφ.homogen, a1_aut_eins n φ hφ, a1_re0_zerl n c p hp,
    a1_re0_zerl n c _ (a1_aut_rein z2 n φ hφ p hp)]

private theorem a1_aut_conj {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (n : Nat)
    (φ : CD F n → CD F n) (hφ : IstAut n φ) (x : CD F n) : φ (conj n x) = conj n (φ x) := by
  rw [a1_conj_eq, a1_aut_sub n φ hφ, hφ.homogen, a1_aut_eins n φ hφ, a1_conj_eq n (φ x),
    a1_aut_re0 z2 n φ hφ]

/-- **Lemma v5-r159.4**: Automorphismen sind Isometrien, vertauschen mit der Konjugation und
lassen die Eins fest. -/
theorem aut_isometrie {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (φ : CD F n → CD F n) (hφ : IstAut n φ) :
    φ (eins n) = eins n
      ∧ (∀ x : CD F n, φ (conj n x) = conj n (φ x))
      ∧ (∀ x y : CD F n, dot n (φ x) (φ y) = dot n x y) := by
  have z2 := a1_zwei hc
  refine ⟨a1_aut_eins n φ hφ, a1_aut_conj z2 n φ hφ, fun x y => ?_⟩
  rw [a1_dot_re0, a1_dot_re0 n x y, ← a1_aut_conj z2 n φ hφ, ← hφ.multiplikativ,
    a1_aut_re0 z2 n φ hφ]

private theorem a1_hebe_aut {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (n : Nat)
    (g : CD F n → CD F n) (hg : IstAut n g) : IstAut (n+1) (hebe n g) where
  additiv x y := Prod.ext (hg.additiv x.1 y.1) (hg.additiv x.2 y.2)
  homogen c x := Prod.ext (hg.homogen c x.1) (hg.homogen c x.2)
  multiplikativ x y := by
    refine Prod.ext ?_ ?_
    · show g (sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2))
        = sub n (mul n (g x.1) (g y.1)) (mul n (conj n (g y.2)) (g x.2))
      rw [a1_aut_sub n g hg, hg.multiplikativ, hg.multiplikativ, a1_aut_conj z2 n g hg]
    · show g (add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))
        = add n (mul n (g y.2) (g x.1)) (mul n (g x.2) (conj n (g y.1)))
      rw [hg.additiv, hg.multiplikativ, hg.multiplikativ, a1_aut_conj z2 n g hg]
  injektiv x y h :=
    Prod.ext (hg.injektiv _ _ (congrArg Prod.fst h)) (hg.injektiv _ _ (congrArg Prod.snd h))
  surjektiv y := by
    obtain ⟨a, ha⟩ := hg.surjektiv y.1
    obtain ⟨b, hb⟩ := hg.surjektiv y.2
    exact ⟨(a, b), Prod.ext ha hb⟩

/-- **Lemma v5-r157.4 (c)**: die Hebung `g ⊕ g` eines Automorphismus ist ein Automorphismus. -/
theorem hebe_aut {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (g : CD F n → CD F n) (hg : IstAut n g) :
    IstAut (n+1) (hebe n g) := by
  exact a1_hebe_aut (a1_zwei hc) n g hg

private theorem a1_hebe_eps {F : Type} [CommRing F] (n : Nat) (g : CD F n → CD F n)
    (hg : IstAut n g) (x : CD F (n+1)) : hebe n g (eps n x) = eps n (hebe n g x) :=
  Prod.ext rfl (a1_aut_neg n g hg x.2)

private theorem a1_hebe_psi {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (h w : F) (n : Nat)
    (g : CD F n → CD F n) (hg : IstAut n g) (x : CD F (n+1)) :
    hebe n g (psi h w n x) = psi h w n (hebe n g x) := by
  have hr : ∀ y, g (reT n y) = reT n (g y) := fun y => by
    show g (smul n (re0 n y) (eins n)) = smul n (re0 n (g y)) (eins n)
    rw [hg.homogen, a1_aut_eins n g hg, a1_aut_re0 z2 n g hg]
  have hi : ∀ y, g (imT n y) = imT n (g y) := fun y => by
    show g (sub n y (reT n y)) = sub n (g y) (reT n (g y))
    rw [a1_aut_sub n g hg, hr]
  refine Prod.ext ?_ ?_
  · show g (add n (sub n (reT n x.1) (smul n h (imT n x.1))) (smul n (h * w) (imT n x.2)))
      = add n (sub n (reT n (g x.1)) (smul n h (imT n (g x.1)))) (smul n (h * w) (imT n (g x.2)))
    rw [hg.additiv, a1_aut_sub n g hg, hg.homogen, hg.homogen, hr, hi, hi]
  · show g (sub n (sub n (reT n x.2) (smul n (h * w) (imT n x.1))) (smul n h (imT n x.2)))
      = sub n (sub n (reT n (g x.2)) (smul n (h * w) (imT n (g x.1)))) (smul n h (imT n (g x.2)))
    rw [a1_aut_sub n g hg, a1_aut_sub n g hg, hg.homogen, hg.homogen, hr, hi, hi]

/-- **Theoremlet v5-r159.3 (A), zweiter Satz**: die Hebungen vertauschen mit `ε` und `ψ`. -/
theorem hebe_vertauscht {F : Type} [Field F] {h w : F}
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (g : CD F n → CD F n) (hg : IstAut n g) (x : CD F (n+1)) :
    hebe n g (eps n x) = eps n (hebe n g x)
      ∧ hebe n g (psi h w n x) = psi h w n (hebe n g x) := by
  exact ⟨a1_hebe_eps n g hg x, a1_hebe_psi (a1_zwei hc) h w n g hg x⟩

/-! ### Hilfssätze zu Lemma v5-r159.5 bis v5-r159.8 (Kern von Satz (A)) -/
/-! ### Hilfssätze zu `aut_u`, `aut_zerlegung`, `aut_eindeutig` (Vorsilbe `ak_`) -/

section AkRing
variable {F : Type} [CommRing F]

private theorem ak_smul_null (n : Nat) (x : CD F n) : smul n (0 : F) x = null n := by cd_linear

private theorem ak_null_mul (n : Nat) (x : CD F n) : mul n (null n) x = null n := by
  have h := (smul_mul (0 : F) n (null n) x).1
  rwa [ak_smul_null n (null n), ak_smul_null] at h

private theorem ak_mul_null (n : Nat) (x : CD F n) : mul n x (null n) = null n := by
  have h := (smul_mul (0 : F) n x (null n)).2
  rwa [ak_smul_null n (null n), ak_smul_null] at h

private theorem ak_ofFn_null : ∀ (n : Nat) (f : Nat → F), (∀ c, f c = 0) → ofFn n f = null n
  | 0, _, h => h 0
  | n+1, f, h => Prod.ext (ak_ofFn_null n f h) (ak_ofFn_null n _ (fun _ => h _))

private theorem ak_eins_succ (n : Nat) : eins (F := F) (n+1) = (eins n, null n) := by
  refine Prod.ext rfl ?_
  refine ak_ofFn_null n _ (fun c => ?_)
  have h : 2^n + c ≠ 0 := by
    have := Nat.two_pow_pos n
    omega
  simp only [h, ↓reduceIte]

private theorem ak_eins_mul (n : Nat) (x : CD F n) : mul n (eins n) x = x := (eins_mul n x).1
private theorem ak_mul_eins (n : Nat) (x : CD F n) : mul n x (eins n) = x := (eins_mul n x).2

private theorem ak_conj_null (n : Nat) : conj n (null (α := F) n) = null n := by
  have h := conj_smul (α := F) 0 n (null n)
  rwa [ak_smul_null, ak_smul_null] at h

private theorem ak_conj_eins : ∀ (n : Nat), conj n (eins (F := F) n) = eins n
  | 0 => rfl
  | n+1 => by
    rw [ak_eins_succ]
    refine Prod.ext (ak_conj_eins n) ?_
    show neg n (null n) = null (α := F) n
    cd_linear

private theorem ak_conj_add : ∀ (n : Nat) (x y : CD F n),
    conj n (add n x y) = add n (conj n x) (conj n y)
  | 0, _, _ => rfl
  | n+1, x, y => by
    refine Prod.ext (ak_conj_add n x.1 y.1) ?_
    show neg n (add n x.2 y.2) = add n (neg n x.2) (neg n y.2)
    cd_linear

private theorem ak_neg_smul (n : Nat) (x : CD F n) : neg n x = smul n (-1 : F) x := by cd_linear

private theorem ak_sub_add (n : Nat) (x y : CD F n) : sub n x y = add n x (smul n (-1 : F) y) := by
  cd_linear

private theorem ak_conj_neg (n : Nat) (x : CD F n) : conj n (neg n x) = neg n (conj n x) := by
  rw [ak_neg_smul, conj_smul, ← ak_neg_smul]

private theorem ak_conj_sub (n : Nat) (x y : CD F n) :
    conj n (sub n x y) = sub n (conj n x) (conj n y) := by
  rw [ak_sub_add, ak_conj_add, conj_smul, ← ak_sub_add]

private theorem ak_conj_conj : ∀ (n : Nat) (x : CD F n), conj n (conj n x) = x
  | 0, _ => rfl
  | n+1, x => by
    refine Prod.ext (ak_conj_conj n x.1) ?_
    show neg n (neg n x.2) = x.2
    cd_linear

private theorem ak_mul_neg_neg (n : Nat) (x y : CD F n) :
    mul n (neg n x) (neg n y) = mul n x y := by
  rw [neg_mul, mul_neg]; cd_linear

private theorem ak_conj_mul : ∀ (n : Nat) (x y : CD F n),
    conj n (mul n x y) = mul n (conj n y) (conj n x)
  | 0, x, y => CommSemiring.mul_comm (α := F) x y
  | n+1, x, y => by
    obtain ⟨a, b⟩ := x
    obtain ⟨c, d⟩ := y
    refine Prod.ext ?_ ?_
    · show conj n (sub n (mul n a c) (mul n (conj n d) b))
        = sub n (mul n (conj n c) (conj n a)) (mul n (conj n (neg n b)) (neg n d))
      rw [ak_conj_sub, ak_conj_mul n, ak_conj_mul n, ak_conj_conj, ak_conj_neg, ak_mul_neg_neg]
    · show neg n (add n (mul n d a) (mul n b (conj n c)))
        = add n (mul n (neg n b) (conj n c)) (mul n (neg n d) (conj n (conj n a)))
      rw [ak_conj_conj, neg_mul, neg_mul]
      cd_linear

private theorem ak_null_succ (n : Nat) : null (α := F) (n+1) = (null n, null n) := rfl

/-! Reine Elemente -/

private theorem ak_rein_add {n : Nat} {x y : CD F n} (hx : Rein n x) (hy : Rein n y) :
    Rein n (add n x y) := by
  unfold Rein at *
  rw [ak_conj_add, hx, hy]; cd_linear

private theorem ak_rein_smul {n : Nat} {x : CD F n} (c : F) (hx : Rein n x) :
    Rein n (smul n c x) := by
  unfold Rein at *
  rw [conj_smul, hx]; cd_linear

private theorem ak_rein_null (n : Nat) : Rein n (null (α := F) n) := by
  unfold Rein
  rw [ak_conj_null]; cd_linear

private theorem ak_rein_paar {n : Nat} {a : CD F n} (b : CD F n) (ha : Rein n a) :
    Rein (n+1) (paar n a b) := Prod.ext ha rfl

private theorem ak_rein_fst {n : Nat} {x : CD F (n+1)} (hx : Rein (n+1) x) : Rein n x.1 :=
  congrArg Prod.fst hx

/-- `x + x̄ = 2 Re x`. -/
private theorem ak_add_conj : ∀ (n : Nat) (x : CD F n),
    add n x (conj n x) = smul n (2 * re0 n x) (eins n)
  | 0, x => by
    show @HAdd.hAdd F F F _ x x = @HMul.hMul F F F _ (2 * (show F from x)) (1 : F)
    generalize (show F from x) = a
    grind
  | n+1, x => by
    rw [ak_eins_succ]
    refine Prod.ext (ak_add_conj n x.1) ?_
    show add n x.2 (neg n x.2) = smul n _ (null n)
    cd_linear

private theorem ak_rein_im (n : Nat) (x : CD F n) : Rein n (imT n x) := by
  have h := ak_add_conj n x
  unfold Rein imT reT
  rw [ak_conj_sub, conj_smul, ak_conj_eins]
  apply koord_ext; intro i hi
  have h := congrArg (fun z => koord n z i) h
  simp only [koord_add, koord_sub, koord_neg, koord_smul] at h ⊢
  grind

private theorem ak_re_im (n : Nat) (x : CD F n) :
    x = add n (imT n x) (smul n (re0 n x) (eins n)) := by
  unfold imT reT; cd_linear

private theorem ak_re0_conj : ∀ (n : Nat) (x : CD F n), re0 n (conj n x) = re0 n x
  | 0, _ => rfl
  | n+1, x => ak_re0_conj n x.1

private theorem ak_re0_smul : ∀ (n : Nat) (c : F) (x : CD F n), re0 n (smul n c x) = c * re0 n x
  | 0, _, _ => rfl
  | n+1, c, x => ak_re0_smul n c x.1

private theorem ak_re0_neg (n : Nat) (x : CD F n) : re0 n (neg n x) = - re0 n x := by
  rw [ak_neg_smul, ak_re0_smul]; grind

private theorem ak_dot_null : ∀ (n : Nat) (x : CD F n), dot n x (null n) = 0
  | 0, x => Semiring.mul_zero (α := F) x
  | n+1, x => by
    show dot n x.1 (null n) + dot n x.2 (null n) = 0
    rw [ak_dot_null, ak_dot_null]; grind

private theorem ak_dot_eins : ∀ (n : Nat) (x : CD F n), dot n x (eins n) = re0 n x
  | 0, x => Semiring.mul_one (α := F) x
  | n+1, x => by
    rw [ak_eins_succ]
    show dot n x.1 (eins n) + dot n x.2 (null n) = re0 n x.1
    rw [ak_dot_eins, ak_dot_null]; grind

private theorem ak_dot_smul : ∀ (n : Nat) (c : F) (x : CD F n),
    dot n (smul n c x) (smul n c x) = c * c * dot n x x
  | 0, c, x => by
    show c * (show F from x) * (c * (show F from x)) = c * c * ((show F from x) * (show F from x))
    grind
  | n+1, c, x => by
    show dot n (smul n c x.1) (smul n c x.1) + dot n (smul n c x.2) (smul n c x.2)
      = c * c * (dot n x.1 x.1 + dot n x.2 x.2)
    rw [ak_dot_smul, ak_dot_smul]; grind

private theorem ak_re0_eins : ∀ (n : Nat), re0 n (eins (F := F) n) = 1
  | 0 => rfl
  | n+1 => ak_re0_eins n

private theorem ak_dot_uu (n : Nat) (x : CD F (n+1)) : dot (n+1) x (uu n) = re0 n x.2 := by
  show dot n x.1 (null n) + dot n x.2 (eins n) = _
  rw [ak_dot_null, ak_dot_eins]; grind

private theorem ak_rein_uu (n : Nat) : Rein (n+1) (uu (F := F) n) := ak_rein_paar _ (ak_rein_null n)

/-- `x · u` für `x = (c, d)`. -/
private theorem ak_mul_uu (n : Nat) (x : CD F (n+1)) :
    mul (n+1) x (uu n) = (neg n x.2, x.1) := by
  refine Prod.ext ?_ ?_
  · show sub n (mul n x.1 (null n)) (mul n (conj n (eins n)) x.2) = neg n x.2
    rw [ak_conj_eins, ak_eins_mul, ak_mul_null]; cd_linear
  · show add n (mul n (eins n) x.1) (mul n x.2 (conj n (null n))) = x.1
    rw [ak_conj_null, ak_eins_mul, ak_mul_null]; cd_linear

/-- `u · z = (−z̄₂, z̄₁)`. -/
private theorem ak_uu_mul (n : Nat) (x : CD F (n+1)) :
    mul (n+1) (uu n) x = (neg n (conj n x.2), conj n x.1) := by
  refine Prod.ext ?_ ?_
  · show sub n (mul n (null n) x.1) (mul n (conj n x.2) (eins n)) = _
    rw [ak_mul_eins, ak_null_mul]; cd_linear
  · show add n (mul n x.2 (null n)) (mul n (eins n) (conj n x.1)) = _
    rw [ak_eins_mul, ak_mul_null]; cd_linear

/-- `Y (u z) = −u (Y z)` für `Y ∈ P`. -/
private theorem ak_YuZ {n : Nat} {a b : CD F n} (ha : Rein n a) (hb : Rein n b) (z : CD F (n+1)) :
    mul (n+1) (paar n a b) (mul (n+1) (uu n) z)
      = neg (n+1) (mul (n+1) (uu n) (mul (n+1) (paar n a b) z)) := by
  rw [ak_uu_mul, ak_uu_mul]
  obtain ⟨z1, z2⟩ := z
  refine Prod.ext ?_ ?_
  · show sub n (mul n a (neg n (conj n z2))) (mul n (conj n (conj n z1)) b)
      = neg n (neg n (conj n (add n (mul n z2 a) (mul n b (conj n z1)))))
    rw [ak_conj_add, ak_conj_mul, ak_conj_mul, ha, hb, ak_conj_conj, mul_neg, mul_neg, neg_mul]
    cd_linear
  · show add n (mul n (conj n z1) a) (mul n b (conj n (neg n (conj n z2))))
      = neg n (conj n (sub n (mul n a z1) (mul n (conj n z2) b)))
    rw [ak_conj_sub, ak_conj_mul, ak_conj_mul, ha, hb, ak_conj_neg, ak_conj_conj, mul_neg, mul_neg,
      neg_mul]
    cd_linear

private theorem ak_uuZ (n : Nat) (z : CD F (n+1)) :
    mul (n+1) (uu n) (mul (n+1) (uu n) z) = neg (n+1) z := by
  rw [ak_uu_mul, ak_uu_mul]
  refine Prod.ext ?_ ?_
  · show neg n (conj n (conj n z.1)) = neg n z.1
    rw [ak_conj_conj]
  · show conj n (neg n (conj n z.2)) = neg n z.2
    rw [ak_conj_neg, ak_conj_conj]

/-- `(x + βu)z` und Umordnung: `X(Xz) = Y(Yz) − β²z`. -/
private theorem ak_XXz {n : Nat} {a b : CD F n} (ha : Rein n a) (hb : Rein n b) (β : F)
    (z : CD F (n+1)) :
    mul (n+1) (add (n+1) (paar n a b) (smul (n+1) β (uu n)))
        (mul (n+1) (add (n+1) (paar n a b) (smul (n+1) β (uu n))) z)
      = sub (n+1) (mul (n+1) (paar n a b) (mul (n+1) (paar n a b) z)) (smul (n+1) (β*β) z) := by
  rw [mul_add_links, mul_add_links, mul_add_rechts, mul_add_rechts, (smul_mul β _ _ _).1,
    (smul_mul β _ _ _).1, (smul_mul β _ _ _).2, (smul_mul β _ _ _).2, (smul_mul β _ _ _).1, ak_uuZ, ak_YuZ ha hb]
  cd_linear

/-- **Lemma v5-r159.5 (a)**, eine Richtung. -/
private theorem ak_alt_plus_u {n : Nat} {a b : CD F n} (ha : Rein n a) (hb : Rein n b) (β : F)
    (h : AltEl (n+1) (paar n a b)) :
    AltEl (n+1) (add (n+1) (paar n a b) (smul (n+1) β (uu n))) := by
  intro z
  have hq := ak_XXz ha hb β (eins (n+1))
  rw [ak_mul_eins, ak_mul_eins] at hq
  rw [ak_XXz ha hb, hq, ak_sub_add, mul_add_links, h z, (smul_mul _ _ _ _).1,
    (smul_mul _ _ _ _).1, ak_eins_mul]
  cd_linear

private theorem ak_alt_smul {n : Nat} {a : CD F n} (c : F) (h : AltEl n a) :
    AltEl n (smul n c a) := by
  intro y
  simp only [(smul_mul c n _ _).1, (smul_mul c n _ _).2, h y]

private theorem ak_alt_null (n : Nat) : AltEl n (null (α := F) n) := by
  intro y
  rw [ak_null_mul, ak_null_mul, ak_null_mul]

end AkRing

section AkKoerper
variable {F : Type} [Field F]

private theorem ak_zwei (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) : (2 : F) ≠ 0 := by
  have h := hc 2 (by decide)
  rwa [← Semiring.ofNat_eq_natCast] at h

private theorem ak_re0_rein (h2 : (2 : F) ≠ 0) {n : Nat} {x : CD F n} (hx : Rein n x) :
    re0 n x = 0 := by
  have h := congrArg (re0 n) hx
  rw [ak_re0_conj, ak_re0_neg] at h
  grind

private theorem ak_rein_re0 {n : Nat} {x : CD F n} (hx : re0 n x = 0) : Rein n x := by
  have h := ak_add_conj n x
  rw [hx] at h
  unfold Rein
  apply koord_ext; intro i hi
  have h := congrArg (fun z => koord n z i) h
  simp only [koord_add, koord_neg, koord_smul] at h ⊢
  grind

private theorem ak_wedge {n : Nat} {a b : CD F n} (h : LinAbh n a b) (i j : Nat) :
    koord n a i * koord n b j = koord n a j * koord n b i := by
  obtain ⟨c, d, hcd, h⟩ := h
  have hi := congrArg (fun z => koord n z i) h
  have hj := congrArg (fun z => koord n z j) h
  simp only [koord_add, koord_smul, koord_null] at hi hj
  rcases hcd with hc | hd
  · have e1 : c * (koord n a i * koord n b j - koord n a j * koord n b i) = 0 := by grind
    grind
  · have e1 : d * (koord n a i * koord n b j - koord n a j * koord n b i) = 0 := by grind
    grind

private theorem ak_linabh_null_rechts (n : Nat) (a : CD F n) : LinAbh n a (null n) :=
  ⟨0, 1, Or.inr (by grind), by cd_linear⟩

private theorem ak_linabh_null_links (n : Nat) (a : CD F n) : LinAbh n (null n) a :=
  ⟨1, 0, Or.inl (by grind), by cd_linear⟩

private theorem ak_alt_uu (n : Nat) (β : F) : AltEl (n+1) (smul (n+1) β (uu n)) := by
  have h := ak_alt_plus_u (ak_rein_null n) (ak_rein_null n) β (ak_alt_null (F := F) (n+1))
  have e : add (n+1) (paar n (null n) (null n)) (smul (n+1) β (uu n)) = smul (n+1) β (uu n) := by
    show add (n+1) (null (n+1)) _ = _
    cd_linear
  rwa [e] at h

/-- Zerlegung `(a, b) = (a, Im b) + Re b · u`. -/
private theorem ak_zerl_u (n : Nat) (x : CD F (n+1)) :
    x = add (n+1) (paar n x.1 (imT n x.2)) (smul (n+1) (re0 n x.2) (uu n)) := by
  refine Prod.ext ?_ ?_
  · show x.1 = add n x.1 (smul n _ (null n))
    cd_linear
  · exact ak_re_im n x.2

/-- **Lemma v5-r159.5 (c)**, als Induktionsprinzip: was additiv ist und für die reinen
alternativen Elemente gilt, gilt für alle reinen Elemente. -/
private theorem ak_spann (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) : ∀ (S : CD F (k+3) → Prop), (∀ x y, S x → S y → S (add (k+3) x y)) →
      (∀ x, Rein (k+3) x → AltEl (k+3) x → S x) → ∀ x, Rein (k+3) x → S x := by
  induction k with
  | zero => intro S _ halt x hx; exact halt x hx (fun y => (okt_alternativ x y).1)
  | succ k ih =>
    intro S hadd halt x hx
    have h1 : ∀ a, Rein (k+3) a → S (paar (k+3) a (null _)) := by
      refine ih (fun a => S (paar (k+3) a (null _))) ?_ ?_
      · intro a a' ha ha'
        have e : paar (k+3) (add (k+3) a a') (null _)
            = add (k+3+1) (paar (k+3) a (null _)) (paar (k+3) a' (null _)) := by
          refine Prod.ext rfl ?_
          show null (k+3) = add (k+3) (null _) (null _)
          cd_linear
        rw [e]; exact hadd _ _ ha ha'
      · intro a ha haa
        exact halt _ (ak_rein_paar _ ha) (moreno_rueck hc hr (k+3) (by omega) a _ ha
          (ak_rein_null _) haa (ak_alt_null _) (ak_linabh_null_rechts _ _))
    have h2 : ∀ a, Rein (k+3) a → S (paar (k+3) (null _) a) := by
      refine ih (fun a => S (paar (k+3) (null _) a)) ?_ ?_
      · intro a a' ha ha'
        have e : paar (k+3) (null _) (add (k+3) a a')
            = add (k+3+1) (paar (k+3) (null _) a) (paar (k+3) (null _) a') := by
          refine Prod.ext ?_ rfl
          show null (k+3) = add (k+3) (null _) (null _)
          cd_linear
        rw [e]; exact hadd _ _ ha ha'
      · intro a ha haa
        exact halt _ (ak_rein_paar _ (ak_rein_null _)) (moreno_rueck hc hr (k+3) (by omega) _ a
          (ak_rein_null _) ha (ak_alt_null _) haa (ak_linabh_null_links _ _))
    have e : x = add (k+3+1) (add (k+3+1) (paar (k+3) x.1 (null _))
        (paar (k+3) (null _) (imT (k+3) x.2))) (smul (k+3+1) (re0 (k+3) x.2) (uu (k+3))) := by
      refine Prod.ext ?_ ?_
      · show x.1 = add (k+3) (add (k+3) x.1 (null _)) (smul (k+3) _ (null _))
        cd_linear
      · show x.2 = add (k+3) (add (k+3) (null _) (imT (k+3) x.2)) (smul (k+3) _ (eins _))
        have := ak_re_im (k+3) x.2
        rw [show add (k+3) (null _) (imT (k+3) x.2) = imT (k+3) x.2 by cd_linear]
        exact this
    rw [e]
    exact hadd _ _ (hadd _ _ (h1 _ (ak_rein_fst hx)) (h2 _ (ak_rein_im _ _)))
      (halt _ (ak_rein_smul _ (ak_rein_uu _)) (ak_alt_uu _ _))

private theorem ak_alt_ohne_u {n : Nat} {x : CD F (n+1)} (hx : Rein (n+1) x)
    (h : AltEl (n+1) x) : AltEl (n+1) (paar n x.1 (imT n x.2)) := by
  have h' := h
  rw [ak_zerl_u n x] at h'
  intro z
  have hq := ak_XXz (ak_rein_fst hx) (ak_rein_im n x.2) (re0 n x.2) (eins (n+1))
  rw [ak_mul_eins, ak_mul_eins] at hq
  have hz := h' z
  rw [ak_XXz (ak_rein_fst hx) (ak_rein_im n x.2), hq, ak_sub_add, mul_add_links,
    (smul_mul _ _ _ _).1, (smul_mul _ _ _ _).1, ak_eins_mul] at hz
  apply koord_ext; intro i hi
  have hz := congrArg (fun z => koord (n+1) z i) hz
  simp only [koord_add, koord_sub, koord_smul] at hz ⊢
  grind

private theorem ak_eins_ne (n : Nat) : eins (F := F) n ≠ null n := by
  intro h
  have h := congrArg (fun z => dot n (eins n) z) h
  simp only [ak_dot_null, ak_dot_eins, ak_re0_eins] at h
  grind

private theorem ak_uu_ne (n : Nat) : uu (F := F) n ≠ null (n+1) :=
  fun h => ak_eins_ne n (congrArg Prod.snd h)

private theorem ak_ustern (k : Nat) : ∃ r : CD F (k+3), Rein (k+3) r ∧ AltEl (k+3) r
      ∧ r ≠ null (k+3) ∧ ∀ p, Rein (k+3) p → AltEl (k+3) p → AltEl (k+3) (add (k+3) p r) := by
  cases k with
  | zero =>
    exact ⟨uu 2, ak_rein_uu 2, fun y => (okt_alternativ _ y).1, ak_uu_ne 2,
      fun p _ _ y => (okt_alternativ _ y).1⟩
  | succ k =>
    refine ⟨uu (k+3), ak_rein_uu _, ?_, ak_uu_ne _, ?_⟩
    · have h := ak_alt_uu (F := F) (k+3) 1
      rwa [show smul (k+3+1) (1 : F) (uu (k+3)) = uu (k+3) by cd_linear] at h
    · intro p hp hpa
      have h := ak_alt_plus_u (ak_rein_fst hp) (ak_rein_im _ p.2) (re0 (k+3) p.2 + 1)
        (ak_alt_ohne_u hp hpa)
      have e : add (k+3+1) p (uu (k+3)) = add (k+3+1) (paar (k+3) p.1 (imT (k+3) p.2))
          (smul (k+3+1) (re0 (k+3) p.2 + 1) (uu (k+3))) := by
        have e1 := ak_zerl_u (k+3) p
        apply koord_ext; intro i hi
        have e1 := congrArg (fun z => koord (k+3+1) z i) e1
        simp only [koord_add, koord_smul] at e1 ⊢
        grind
      show AltEl (k+3+1) (add (k+3+1) p (uu (k+3)))
      rw [e]; exact h

private theorem ak_koord_uu (n : Nat) : koord (n+1) (uu (F := F) n) (2^n) = 1 := by
  simp only [koord, uu, Nat.testBit_two_pow_self, ↓reduceIte]
  rw [koord_mod, Nat.mod_self]
  exact (koord_basis n 0 0 (Nat.two_pow_pos n)).trans (by simp)

/-- Kein Vektor außer null ist zu allen reinen Elementen parallel. -/
private theorem ak_unabh (k : Nat) (c : CD F (k+2))
    (h : ∀ q, Rein (k+2) q → ∀ i j,
      koord (k+2) q i * koord (k+2) c j = koord (k+2) q j * koord (k+2) c i) :
    c = null (k+2) := by
  have h1 := h (uu (k+1)) (ak_rein_uu _)
  have h2 := h (paar (k+1) (uu k) (null _)) (ak_rein_paar _ (ak_rein_uu _))
  have e1 := ak_koord_uu (F := F) (k+1)
  have e2 : koord (k+2) (paar (k+1) (uu (F := F) k) (null _)) (2^k) = 1 := by
    have hb := Nat.testBit_lt_two_pow (Nat.pow_lt_pow_right (a := 2) (by decide) (Nat.lt_succ_self k))
    simp only [koord, paar, hb, Bool.false_eq_true, ↓reduceIte]
    exact ak_koord_uu k
  have e3 : koord (k+2) (paar (k+1) (uu (F := F) k) (null _)) (2^(k+1)) = 0 := by
    simp only [koord, paar, Nat.testBit_two_pow_self, ↓reduceIte]
    exact koord_null (k+1) _
  have e4 : koord (k+2) c (2^(k+1)) = 0 := by
    have := h2 (2^k) (2^(k+1))
    rw [e2, e3] at this
    grind
  apply koord_ext; intro i hi
  have := h1 (2^(k+1)) i
  rw [e1, e4] at this
  rw [koord_null]
  grind

/-! Automorphismen -/

private theorem ak_aut_comp {n : Nat} {f g : CD F n → CD F n} (hf : IstAut n f)
    (hg : IstAut n g) : IstAut n (fun x => f (g x)) where
  additiv x y := by rw [hg.additiv, hf.additiv]
  homogen c x := by rw [hg.homogen, hf.homogen]
  multiplikativ x y := by rw [hg.multiplikativ, hf.multiplikativ]
  injektiv x y h := hg.injektiv _ _ (hf.injektiv _ _ h)
  surjektiv y := by
    obtain ⟨z, hz⟩ := hf.surjektiv y
    obtain ⟨x, hx⟩ := hg.surjektiv z
    exact ⟨x, by rw [hx, hz]⟩

private theorem ak_aut_neg {n : Nat} {φ : CD F n → CD F n} (hφ : IstAut n φ) (x : CD F n) :
    φ (neg n x) = neg n (φ x) := by
  rw [ak_neg_smul, hφ.homogen, ← ak_neg_smul]

private theorem ak_aut_null {n : Nat} {φ : CD F n → CD F n} (hφ : IstAut n φ) :
    φ (null n) = null n := by
  have h := hφ.homogen 0 (null n)
  rwa [ak_smul_null, ak_smul_null] at h

private theorem ak_aut_alt {n : Nat} {φ : CD F n → CD F n} (hφ : IstAut n φ) (x : CD F n) :
    AltEl n (φ x) ↔ AltEl n x := by
  constructor
  · intro h y
    apply hφ.injektiv
    simp only [hφ.multiplikativ]
    exact h (φ y)
  · intro h y
    obtain ⟨z, rfl⟩ := hφ.surjektiv y
    simp only [← hφ.multiplikativ]
    rw [h z]

private theorem ak_aut_rein (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    {n : Nat} {φ : CD F n → CD F n} (hφ : IstAut n φ) (x : CD F n) :
    Rein n (φ x) ↔ Rein n x := by
  have hk := (aut_isometrie hc hr n φ hφ).2.1 x
  unfold Rein
  constructor
  · intro h
    apply hφ.injektiv
    rw [hk, h, ak_aut_neg hφ]
  · intro h
    rw [← hk, h, ak_aut_neg hφ]

end AkKoerper

/-- Wortgleich mit `aut_u`. -/
private theorem ak_aut_u {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1))
    (hφ : IstAut (n+1) φ) :
    φ (uu n) = uu n ∨ φ (uu n) = neg (n+1) (uu n) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by omega⟩
  -- `φ(u) + y` ist für jedes reine alternative `y` alternativ
  have hN : ∀ y, Rein (k+3+1) y → AltEl (k+3+1) y →
      AltEl (k+3+1) (add (k+3+1) (φ (uu (k+3))) y) := by
    intro y hy hya
    obtain ⟨z, rfl⟩ := hφ.surjektiv y
    rw [← hφ.additiv, ak_aut_alt hφ]
    rw [ak_aut_alt hφ] at hya
    rw [ak_aut_rein hc hr hφ] at hy
    have h := ak_alt_plus_u (ak_rein_fst hy) (ak_rein_im _ z.2) (re0 (k+3) z.2 + 1)
      (ak_alt_ohne_u hy hya)
    have e : add (k+3+1) (uu (k+3)) z = add (k+3+1) (paar (k+3) z.1 (imT (k+3) z.2))
        (smul (k+3+1) (re0 (k+3) z.2 + 1) (uu (k+3))) := by
      have e1 := ak_zerl_u (k+3) z
      apply koord_ext; intro i hi
      have e1 := congrArg (fun z => koord (k+3+1) z i) e1
      simp only [koord_add, koord_smul] at e1 ⊢
      grind
    rw [e]; exact h
  have hx : Rein (k+3+1) (φ (uu (k+3))) := (ak_aut_rein hc hr hφ _).2 (ak_rein_uu _)
  have hdot := (aut_isometrie hc hr _ φ hφ).2.2 (uu (k+3)) (uu (k+3))
  generalize φ (uu (k+3)) = x at hN hx hdot
  -- `Im`-Teile von `x + y` sind linear abhängig
  have hW : ∀ y, Rein (k+3+1) y → AltEl (k+3+1) y → ∀ i j,
      koord (k+3) (add (k+3) x.1 y.1) i * koord (k+3) (imT (k+3) (add (k+3) x.2 y.2)) j
        = koord (k+3) (add (k+3) x.1 y.1) j * koord (k+3) (imT (k+3) (add (k+3) x.2 y.2)) i := by
    intro y hy hya
    have hs := ak_rein_add hx hy
    have h := ak_alt_ohne_u hs (hN y hy hya)
    exact ak_wedge (moreno_hin hc hr (k+3) hn _ _ (ak_rein_fst hs) (ak_rein_im _ _) h).2.2
  have imadd : ∀ a b : CD F (k+3), imT (k+3) (add (k+3) a b)
      = add (k+3) (imT (k+3) a) (imT (k+3) b) := by
    have hre : ∀ (n : Nat) (a b : CD F n), re0 n (add n a b) = re0 n a + re0 n b := by
      intro n
      induction n with
      | zero => intro a b; rfl
      | succ n ih => intro a b; exact ih a.1 b.1
    intro a b; unfold imT reT; rw [hre]; cd_linear
  have h2 := ak_zwei hc
  have imrein : ∀ a : CD F (k+3), Rein (k+3) a → imT (k+3) a = a := by
    intro a ha; unfold imT reT; rw [ak_re0_rein h2 ha]; cd_linear
  have hP : ∀ a b, Rein (k+3) a → Rein (k+3) b → AltEl (k+3+1) (paar (k+3) a b) → ∀ i j,
      (koord (k+3) x.1 i + koord (k+3) a i)
          * (koord (k+3) (imT (k+3) x.2) j + koord (k+3) b j)
        = (koord (k+3) x.1 j + koord (k+3) a j)
          * (koord (k+3) (imT (k+3) x.2) i + koord (k+3) b i) := by
    intro a b ha hb hab i j
    have h := hW (paar (k+3) a b) (ak_rein_paar _ ha) hab i j
    rw [imadd] at h
    have e : imT (k+3) (paar (k+3) a b).2 = b := imrein b hb
    rw [e] at h
    simp only [koord_add] at h
    exact h
  have h0 : ∀ i j, koord (k+3) x.1 i * koord (k+3) (imT (k+3) x.2) j
      = koord (k+3) x.1 j * koord (k+3) (imT (k+3) x.2) i := by
    intro i j
    have h := hP (null _) (null _) (ak_rein_null _) (ak_rein_null _) (ak_alt_null (k+3+1)) i j
    simp only [koord_null] at h
    grind
  have hb : imT (k+3) x.2 = null (k+3) := by
    refine ak_unabh (k+1) _ (ak_spann hc hr k _ ?_ ?_)
    · intro q q' hq hq' i j
      have := hq i j
      have := hq' i j
      simp only [koord_add] at *
      grind
    · intro q hq hqa i j
      have h1 := hP q (null _) hq (ak_rein_null _)
        (moreno_rueck hc hr (k+3) hn q _ hq (ak_rein_null _) hqa (ak_alt_null _)
          (ak_linabh_null_rechts _ _)) i j
      have h0 := h0 i j
      simp only [koord_null] at h1
      grind
  have ha : x.1 = null (k+3) := by
    refine ak_unabh (k+1) _ (ak_spann hc hr k _ ?_ ?_)
    · intro q q' hq hq' i j
      have := hq i j
      have := hq' i j
      simp only [koord_add] at *
      grind
    · intro q hq hqa i j
      have h1 := hP (null _) q (ak_rein_null _) hq
        (moreno_rueck hc hr (k+3) hn _ q (ak_rein_null _) hq (ak_alt_null _) hqa
          (ak_linabh_null_links _ _)) i j
      have h0 := h0 i j
      simp only [koord_null] at h1
      grind
  have hxu : x = smul (k+3+1) (re0 (k+3) x.2) (uu (k+3)) := by
    have e := ak_zerl_u (k+3) x
    rw [ha, hb] at e
    refine e.trans ?_
    show add (k+3+1) (null (k+3+1)) _ = _
    cd_linear
  generalize re0 (k+3) x.2 = β at hxu
  subst hxu
  rw [ak_dot_smul, ak_dot_uu] at hdot
  have h1 : re0 (k+3) (uu (F := F) (k+3)).2 = 1 := ak_re0_eins _
  rw [h1] at hdot
  have h3 : (β - 1) * (β + 1) = 0 := by grind
  have h4 : β = 1 ∨ β = -1 := by grind
  rcases h4 with rfl | rfl
  · left; cd_linear
  · right; cd_linear

section AkPhase
variable {F : Type} [Field F]

private theorem ak_aut_paar_add {n : Nat} {φ : CD F (n+1) → CD F (n+1)} (hφ : IstAut (n+1) φ)
    (p q : CD F n) : φ (paar n (add n p q) (null n))
      = add (n+1) (φ (paar n p (null n))) (φ (paar n q (null n))) := by
  rw [← hφ.additiv]
  congr 1
  refine Prod.ext rfl ?_
  show null n = add n (null n) (null n)
  cd_linear

private theorem ak_paar_mul (n : Nat) (p q : CD F n) :
    mul (n+1) (paar n p (null n)) (paar n q (null n)) = paar n (mul n p q) (null n) := by
  refine Prod.ext ?_ ?_
  · show sub n (mul n p q) (mul n (conj n (null n)) (null n)) = mul n p q
    rw [ak_mul_null]; cd_linear
  · show add n (mul n (null n) p) (mul n (null n) (conj n q)) = null n
    rw [ak_null_mul, ak_null_mul]; cd_linear

private theorem ak_paar_uu (n : Nat) (p : CD F n) :
    mul (n+1) (paar n p (null n)) (uu n) = paar n (null n) p := by
  rw [ak_mul_uu]
  refine Prod.ext ?_ rfl
  show neg n (null n) = null n
  cd_linear

/-- `φ` ist bestimmt durch seine Werte auf `(p, 0)`. -/
private theorem ak_aut_zweite {n : Nat} {φ : CD F (n+1) → CD F (n+1)} (hφ : IstAut (n+1) φ)
    (hu : φ (uu n) = uu n) (p : CD F n) : φ (paar n (null n) p)
      = (neg n (φ (paar n p (null n))).2, (φ (paar n p (null n))).1) := by
  rw [← ak_paar_uu, hφ.multiplikativ, hu, ak_mul_uu]

private theorem ak_normQ (hr : Formalreell F) {a b : F} (hab : a ≠ 0 ∨ b ≠ 0) :
    a * a + b * b ≠ 0 := by
  intro h
  have h1 := hr 1 (a, b) h
  have ha : a = 0 := congrArg Prod.fst h1
  have hb : b = 0 := congrArg Prod.snd h1
  rcases hab with h | h
  · exact h ha
  · exact h hb

/-- `φ(p, 0)` ist rein in beiden Komponenten, wenn `φ(u) = u`. -/
private theorem ak_bild_rein (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    {n : Nat} {φ : CD F (n+1) → CD F (n+1)} (hφ : IstAut (n+1) φ) (hu : φ (uu n) = uu n)
    {p : CD F n} (hp : Rein n p) :
    Rein n (φ (paar n p (null n))).1 ∧ Rein n (φ (paar n p (null n))).2 := by
  refine ⟨ak_rein_fst ((ak_aut_rein hc hr hφ _).2 (ak_rein_paar _ hp)), ak_rein_re0 ?_⟩
  have h := (aut_isometrie hc hr _ φ hφ).2.2 (paar n p (null n)) (uu n)
  rw [hu, ak_dot_uu, ak_dot_uu] at h
  rw [h, ← ak_dot_eins]
  show dot n (null n) (eins n) = 0
  rw [ak_dot_eins, ← ak_smul_null n (eins n), ak_re0_smul]
  grind

private theorem ak_ne_koord {n : Nat} {x : CD F n} (hx : x ≠ null n) : ∃ i, koord n x i ≠ 0 := by
  apply Classical.byContradiction
  intro h
  apply hx
  apply koord_ext
  intro i _
  rw [koord_null]
  exact Classical.byContradiction (fun h' => h ⟨i, h'⟩)

/-- Der skalare Kern von Lemma v5-r159.8: ist `(c, d)` abhängig und `(c + a r, d + b r)` auch,
so ist `b c = a d` oder `c, d` sind Vielfache von `r`. -/
private theorem ak_phase_skalar {n : Nat} {c d r : CD F n} {a b : F}
    (hr0 : r ≠ null n) (hcd : LinAbh n c d)
    (h : ∀ i j, (koord n c i + a * koord n r i) * (koord n d j + b * koord n r j)
      = (koord n c j + a * koord n r j) * (koord n d i + b * koord n r i)) :
    smul n b c = smul n a d ∨ ∃ l m : F, c = smul n l r ∧ d = smul n m r := by
  by_cases hv : smul n b c = smul n a d
  · exact Or.inl hv
  right
  have hw := ak_wedge hcd
  obtain ⟨γ, ε, hge, hdep⟩ := hcd
  have hdep : ∀ i, γ * koord n c i + ε * koord n d i = 0 := by
    intro i
    have := congrArg (fun z => koord n z i) hdep
    simpa only [koord_add, koord_smul, koord_null] using this
  obtain ⟨k, hk⟩ := ak_ne_koord hr0
  -- `v = b c − a d` ist parallel zu `r`
  have hvr : ∀ i j, (b * koord n c i - a * koord n d i) * koord n r j
      = (b * koord n c j - a * koord n d j) * koord n r i := by
    intro i j
    have h1 := h i j
    have h2 := hw i j
    grind
  have hvk : b * koord n c k - a * koord n d k ≠ 0 := by
    intro h0
    apply hv
    apply koord_ext; intro i _
    have h1 := hvr i k
    rw [h0] at h1
    simp only [koord_smul]
    have h2 : (b * koord n c i - a * koord n d i) * koord n r k = 0 := by grind
    grind
  have hD : b * ε + a * γ ≠ 0 := by
    intro h0
    have h1 := hdep k
    have e1 : ε * (b * koord n c k - a * koord n d k) = 0 := by grind
    have e2 : γ * (b * koord n c k - a * koord n d k) = 0 := by grind
    grind
  let s := (b * koord n c k - a * koord n d k) / koord n r k
  have hs : ∀ i, b * koord n c i - a * koord n d i = s * koord n r i := by
    intro i
    have := hvr i k
    show _ = (b * koord n c k - a * koord n d k) / koord n r k * koord n r i
    grind
  refine ⟨ε * s / (b * ε + a * γ), -(γ * s) / (b * ε + a * γ), ?_, ?_⟩
  · apply koord_ext; intro i _
    rw [koord_smul]
    have h1 := hs i
    have h2 := hdep i
    have h3 : (b * ε + a * γ) * koord n c i = ε * s * koord n r i := by grind
    grind
  · apply koord_ext; intro i _
    rw [koord_smul]
    have h1 := hs i
    have h2 := hdep i
    have h3 : (b * ε + a * γ) * koord n d i = -(γ * s) * koord n r i := by grind
    grind

/-- **Lemma v5-r159.8** ohne Normierung: es gibt `(a, b) ≠ 0` mit `b · φ(p,0)₁ = a · φ(p,0)₂`
für alle reinen `p`. -/
private theorem ak_phase (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3+1) → CD F (k+3+1)) (hφ : IstAut (k+3+1) φ)
    (hu : φ (uu (k+3)) = uu (k+3)) :
    ∃ a b : F, (a ≠ 0 ∨ b ≠ 0) ∧ ∀ p, Rein (k+3) p →
      smul (k+3) b (φ (paar (k+3) p (null _))).1 = smul (k+3) a (φ (paar (k+3) p (null _))).2 := by
  obtain ⟨r, hrr, hra, hr0, hrp⟩ := ak_ustern (F := F) k
  -- für alternative reine `p` sind die beiden Komponenten abhängig
  have hdep : ∀ p, Rein (k+3) p → AltEl (k+3) p →
      LinAbh (k+3) (φ (paar (k+3) p (null _))).1 (φ (paar (k+3) p (null _))).2 := by
    intro p hp hpa
    have h1 := moreno_rueck hc hr (k+3) (by omega) p _ hp (ak_rein_null _) hpa (ak_alt_null _)
      (ak_linabh_null_rechts _ _)
    have h2 := (ak_aut_alt hφ _).2 h1
    have h3 := ak_bild_rein hc hr hφ hu hp
    exact (moreno_hin hc hr (k+3) (by omega) _ _ h3.1 h3.2 h2).2.2
  have hE0 : φ (paar (k+3) r (null _)) ≠ null (k+3+1) := by
    intro h
    apply hr0
    rw [← ak_aut_null hφ] at h
    exact congrArg Prod.fst (hφ.injektiv _ _ h)
  -- `φ(r, 0) = (a s, b s)`
  obtain ⟨a, b, s, hab, hs1, hs2⟩ : ∃ (a b : F) (s : CD F (k+3)), (a ≠ 0 ∨ b ≠ 0)
      ∧ (φ (paar (k+3) r (null _))).1 = smul (k+3) a s
      ∧ (φ (paar (k+3) r (null _))).2 = smul (k+3) b s := by
    obtain ⟨α, δ, had, hl⟩ := hdep r hrr hra
    generalize φ (paar (k+3) r (null _)) = E at hl
    have hl : ∀ i, α * koord (k+3) E.1 i + δ * koord (k+3) E.2 i = 0 := by
      intro i
      have := congrArg (fun z => koord (k+3) z i) hl
      simpa only [koord_add, koord_smul, koord_null] using this
    by_cases hd : δ = 0
    · have ha : α ≠ 0 := by
        rcases had with h | h
        · exact h
        · exact absurd hd h
      refine ⟨δ, -α, smul (k+3) (-(α⁻¹)) E.2, Or.inr (by grind), ?_, ?_⟩
      · apply koord_ext; intro i _
        have := hl i
        simp only [koord_smul]; grind
      · apply koord_ext; intro i _
        have := hl i
        simp only [koord_smul]; grind
    · refine ⟨δ, -α, smul (k+3) (δ⁻¹) E.1, Or.inl hd, ?_, ?_⟩
      · apply koord_ext; intro i _
        have := hl i
        simp only [koord_smul]; grind
      · apply koord_ext; intro i _
        have := hl i
        simp only [koord_smul]; grind
  have hs0 : s ≠ null (k+3) := by
    intro h
    apply hE0
    rw [h] at hs1 hs2
    refine Prod.ext (hs1.trans ?_) (hs2.trans ?_)
    · show smul (k+3) a (null _) = null (k+3)
      cd_linear
    · show smul (k+3) b (null _) = null (k+3)
      cd_linear
  have hN := ak_normQ hr hab
  refine ⟨a, b, hab, ak_spann hc hr k _ ?_ ?_⟩
  · intro x y hx hy
    rw [ak_aut_paar_add hφ]
    show smul (k+3) b (add (k+3) _ _) = smul (k+3) a (add (k+3) _ _)
    apply koord_ext; intro i _
    have hx := congrArg (fun z => koord (k+3) z i) hx
    have hy := congrArg (fun z => koord (k+3) z i) hy
    simp only [koord_add, koord_smul] at hx hy ⊢
    grind
  · intro p hp hpa
    have h1 := hdep p hp hpa
    have h2 := ak_wedge (hdep _ (ak_rein_add hp hrr) (hrp p hp hpa))
    have e := ak_aut_paar_add hφ p r
    have e1 : (φ (paar (k+3) (add (k+3) p r) (null _))).1
        = add (k+3) (φ (paar (k+3) p (null _))).1 (smul (k+3) a s) := by
      rw [e, ← hs1]; rfl
    have e2 : (φ (paar (k+3) (add (k+3) p r) (null _))).2
        = add (k+3) (φ (paar (k+3) p (null _))).2 (smul (k+3) b s) := by
      rw [e, ← hs2]; rfl
    rw [e1, e2] at h2
    simp only [koord_add, koord_smul] at h2
    rcases ak_phase_skalar hs0 h1 h2 with h | ⟨l, m, hl, hm⟩
    · exact h
    -- `φ(p, 0) = φ(w₀ r, w₁ r)`, also `w₁ = 0`
    have h3 : φ (paar (k+3) p (null _)) = φ (add (k+3+1)
        (smul (k+3+1) ((l*a + m*b) / (a*a+b*b)) (paar (k+3) r (null _)))
        (smul (k+3+1) ((m*a - l*b) / (a*a+b*b)) (paar (k+3) (null _) r))) := by
      rw [hφ.additiv, hφ.homogen, hφ.homogen, ak_aut_zweite hφ hu]
      refine Prod.ext ?_ ?_
      · show _ = add (k+3) (smul (k+3) _ (φ (paar (k+3) r (null _))).1)
          (smul (k+3) _ (neg (k+3) (φ (paar (k+3) r (null _))).2))
        rw [hl, hs1, hs2]
        apply koord_ext; intro i _
        simp only [koord_add, koord_smul, koord_neg]
        grind
      · show _ = add (k+3) (smul (k+3) _ (φ (paar (k+3) r (null _))).2)
          (smul (k+3) _ (φ (paar (k+3) r (null _))).1)
        rw [hm, hs1, hs2]
        apply koord_ext; intro i _
        simp only [koord_add, koord_smul]
        grind
    have h4 : null (k+3) = add (k+3) (smul (k+3) ((l*a + m*b) / (a*a+b*b)) (null _))
        (smul (k+3) ((m*a - l*b) / (a*a+b*b)) r) := congrArg Prod.snd (hφ.injektiv _ _ h3)
    obtain ⟨j, hj⟩ := ak_ne_koord hr0
    have h5 := congrArg (fun z => koord (k+3) z j) h4
    simp only [koord_add, koord_smul, koord_null] at h5
    have h6 : m * a - l * b = 0 := by grind
    rw [hl, hm]
    apply koord_ext; intro i _
    simp only [koord_smul]
    grind

/-- Die Phase liegt fest: `φ(p,0)₂ = t · φ(p,0)₁` mit `t (3 − t²) = 0`
(Kern von Lemma v5-r159.7). -/
private theorem ak_phase_wert (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3+1) → CD F (k+3+1)) (hφ : IstAut (k+3+1) φ)
    (hu : φ (uu (k+3)) = uu (k+3)) :
    ∃ t : F, t * (3 - t * t) = 0 ∧ ∀ p, Rein (k+3) p →
      (φ (paar (k+3) p (null _))).2 = smul (k+3) t (φ (paar (k+3) p (null _))).1 := by
  obtain ⟨a, b, hab, hph⟩ := ak_phase hc hr k φ hφ hu
  -- `p = (u, 0)`, `q = u`, `p q = m = (0, u)`, `q p = −m`
  let p : CD F (k+3) := paar (k+2) (uu (k+1)) (null _)
  let q : CD F (k+3) := uu (k+2)
  let m : CD F (k+3) := paar (k+2) (null _) (uu (k+1))
  have hp : Rein (k+3) p := ak_rein_paar _ (ak_rein_uu _)
  have hq : Rein (k+3) q := ak_rein_uu _
  have hm : Rein (k+3) m := ak_rein_paar _ (ak_rein_null _)
  have hpq : mul (k+3) p q = m := ak_paar_uu _ _
  have hqp : mul (k+3) q p = neg (k+3) m := by
    refine (ak_uu_mul (k+2) p).trans ?_
    refine Prod.ext ?_ (ak_rein_uu (k+1))
    show neg (k+2) (conj (k+2) (null _)) = neg (k+2) (null _)
    rw [ak_conj_null]
  have hm0 : φ (paar (k+3) m (null _)) ≠ null (k+3+1) := by
    intro h
    rw [← ak_aut_null hφ] at h
    exact ak_uu_ne (k+1) (congrArg Prod.snd (congrArg Prod.fst (hφ.injektiv _ _ h)))
  have h1 : φ (paar (k+3) m (null _))
      = mul (k+3+1) (φ (paar (k+3) p (null _))) (φ (paar (k+3) q (null _))) := by
    rw [← hφ.multiplikativ, ak_paar_mul, hpq]
  have h2 : neg (k+3+1) (φ (paar (k+3) m (null _)))
      = mul (k+3+1) (φ (paar (k+3) q (null _))) (φ (paar (k+3) p (null _))) := by
    rw [← hφ.multiplikativ, ak_paar_mul, hqp, ← ak_aut_neg hφ]
    congr 1
    refine Prod.ext rfl ?_
    show neg (k+3) (null _) = null _
    cd_linear
  have rp := ak_bild_rein hc hr hφ hu hp
  have rq := ak_bild_rein hc hr hφ hu hq
  have pp := hph p hp
  have pq := hph q hq
  have pm := hph m hm
  generalize φ (paar (k+3) p (null _)) = P at *
  generalize φ (paar (k+3) q (null _)) = Q at *
  generalize φ (paar (k+3) m (null _)) = M at *
  -- Komponenten
  have m1 : M.1 = add (k+3) (mul (k+3) P.1 Q.1) (mul (k+3) Q.2 P.2) := by
    rw [h1]
    show sub (k+3) (mul (k+3) P.1 Q.1) (mul (k+3) (conj (k+3) Q.2) P.2) = _
    rw [rq.2, neg_mul]; cd_linear
  have m2 : M.2 = sub (k+3) (mul (k+3) Q.2 P.1) (mul (k+3) P.2 Q.1) := by
    rw [h1]
    show add (k+3) (mul (k+3) Q.2 P.1) (mul (k+3) P.2 (conj (k+3) Q.1)) = _
    rw [rq.1, mul_neg]; cd_linear
  have m3 : neg (k+3) M.1 = add (k+3) (mul (k+3) Q.1 P.1) (mul (k+3) P.2 Q.2) := by
    refine (congrArg Prod.fst h2).trans ?_
    show sub (k+3) (mul (k+3) Q.1 P.1) (mul (k+3) (conj (k+3) P.2) Q.2) = _
    rw [rp.2, neg_mul]; cd_linear
  have ha : a ≠ 0 := by
    intro ha
    have hb : b ≠ 0 := by
      rcases hab with h | h
      · exact absurd ha h
      · exact h
    have hz : ∀ X Y : CD F (k+3), smul (k+3) b X = smul (k+3) a Y → X = null _ := by
      intro X Y h
      apply koord_ext; intro i _
      have h := congrArg (fun z => koord (k+3) z i) h
      simp only [koord_smul, koord_null] at h ⊢
      grind
    have p0 := hz _ _ pp
    have q0 := hz _ _ pq
    have m0 := hz _ _ pm
    rw [p0, q0, ak_mul_null, ak_mul_null] at m2
    apply hm0
    refine Prod.ext m0 (m2.trans ?_)
    show _ = null (k+3)
    cd_linear
  have hz : ∀ X Y : CD F (k+3), smul (k+3) b X = smul (k+3) a Y → Y = smul (k+3) (b/a) X := by
    intro X Y h
    apply koord_ext; intro i _
    have h := congrArg (fun z => koord (k+3) z i) h
    simp only [koord_smul] at h ⊢
    grind
  refine ⟨b/a, ?_, fun x hx => hz _ _ (hph x hx)⟩
  have p0 := hz _ _ pp
  have q0 := hz _ _ pq
  have r0 := hz _ _ pm
  have hN := ak_normQ hr (a := (1 : F)) (b := b/a) (Or.inl (by grind))
  generalize b/a = t at *
  rw [p0, q0, smul_smul_mul] at m1 m3
  rw [p0, q0, (smul_mul t _ _ _).1, (smul_mul t _ _ _).1] at m2
  rw [r0] at m2
  have hM : M.1 ≠ null (k+3) := by
    intro h
    apply hm0
    refine Prod.ext h (r0.trans ?_)
    rw [h]
    show smul (k+3) t (null _) = null _
    cd_linear
  obtain ⟨i, hi⟩ := ak_ne_koord hM
  have m1 := congrArg (fun z => koord (k+3) z i) m1
  have m2 := congrArg (fun z => koord (k+3) z i) m2
  have m3 := congrArg (fun z => koord (k+3) z i) m3
  simp only [koord_add, koord_sub, koord_neg, koord_smul] at m1 m2 m3
  generalize koord (k+3) M.1 i = μ at *
  generalize koord (k+3) (mul (k+3) P.1 Q.1) i = X at *
  generalize koord (k+3) (mul (k+3) Q.1 P.1) i = Y at *
  have s1 : (1*1 + t*t) * (X + Y) = 0 := by grind
  have s2 : Y = -X := by grind
  subst s2
  have s3 : t * (3 - t*t) * X = 0 := by grind
  have s4 : X ≠ 0 := by grind
  grind

end AkPhase

section AkSchluss
variable {F : Type} [Field F]

/-- `ψ(x, y)` für reine `x, y`. -/
private theorem ak_psi_rein (h2 : (2 : F) ≠ 0) (h w : F) {n : Nat} {x y : CD F n}
    (hx : Rein n x) (hy : Rein n y) :
    psi h w n (paar n x y) = paar n (add n (smul n (-h) x) (smul n (h*w) y))
      (add n (smul n (-(h*w)) x) (smul n (-h) y)) := by
  refine Prod.ext ?_ ?_
  · show add n (sub n (reT n x) (smul n h (imT n x))) (smul n (h * w) (imT n y))
      = add n (smul n (-h) x) (smul n (h*w) y)
    unfold imT reT
    rw [ak_re0_rein h2 hx, ak_re0_rein h2 hy]
    cd_linear
  · show sub n (sub n (reT n y) (smul n (h * w) (imT n x))) (smul n h (imT n y))
      = add n (smul n (-(h*w)) x) (smul n (-h) y)
    unfold imT reT
    rw [ak_re0_rein h2 hx, ak_re0_rein h2 hy]
    cd_linear

private theorem ak_psi_uu (h w : F) (n : Nat) : psi h w n (uu n) = uu n := by
  have h0 : re0 n (null (α := F) n) = 0 := by
    rw [← ak_dot_eins, ← ak_smul_null n (eins n), ak_dot_eins, ak_re0_smul]; grind
  refine Prod.ext ?_ ?_
  · show add n (sub n (reT n (null n)) (smul n h (imT n (null n)))) (smul n (h * w) (imT n (eins n)))
      = null n
    unfold imT reT
    rw [h0, ak_re0_eins]
    cd_linear
  · show sub n (sub n (reT n (eins n)) (smul n (h * w) (imT n (null n)))) (smul n h (imT n (eins n)))
      = eins n
    unfold imT reT
    rw [h0, ak_re0_eins]
    cd_linear

private theorem ak_eps_uu (n : Nat) : eps (F := F) n (uu n) = neg (n+1) (uu n) := by
  refine Prod.ext ?_ rfl
  show null n = neg n (null n)
  cd_linear

/-- Ist `φ(u) = u` und `φ(p, 0) = (·, 0)` für alle reinen `p`, so ist `φ = g ⊕ g`. -/
private theorem ak_ist_hebung (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    {n : Nat} {φ : CD F (n+1) → CD F (n+1)} (hφ : IstAut (n+1) φ) (hu : φ (uu n) = uu n)
    (h : ∀ p, Rein n p → (φ (paar n p (null n))).2 = null n) :
    ∃ g : CD F n → CD F n, IstAut n g ∧ ∀ x, φ x = hebe n g x := by
  have h0 : ∀ a, (φ (paar n a (null n))).2 = null n := by
    intro a
    have e : paar n a (null n) = add (n+1) (paar n (imT n a) (null n))
        (smul (n+1) (re0 n a) (eins (n+1))) := by
      rw [ak_eins_succ]
      refine Prod.ext (ak_re_im n a) ?_
      show null n = add n (null n) (smul n _ (null n))
      cd_linear
    rw [e, hφ.additiv, hφ.homogen, (aut_isometrie hc hr _ φ hφ).1, ak_eins_succ]
    show add n (φ _).2 (smul n _ (null n)) = null n
    rw [h _ (ak_rein_im n a)]
    cd_linear
  have h1 : ∀ a, φ (paar n a (null n)) = paar n (φ (paar n a (null n))).1 (null n) :=
    fun a => Prod.ext rfl (h0 a)
  have hfor : ∀ x, φ x = hebe n (fun a => (φ (paar n a (null n))).1) x := by
    intro x
    have e : x = add (n+1) (paar n x.1 (null n)) (paar n (null n) x.2) := by
      refine Prod.ext ?_ ?_
      · show x.1 = add n x.1 (null n)
        cd_linear
      · show x.2 = add n (null n) x.2
        cd_linear
    have e1 : φ x = add (n+1) (φ (paar n x.1 (null n))) (φ (paar n (null n) x.2)) := by
      rw [← hφ.additiv, ← e]
    rw [e1, ak_aut_zweite hφ hu, h0]
    refine Prod.ext ?_ ?_
    · show add n (φ (paar n x.1 (null n))).1 (neg n (null n)) = (φ (paar n x.1 (null n))).1
      cd_linear
    · show add n (φ (paar n x.1 (null n))).2 (φ (paar n x.2 (null n))).1
        = (φ (paar n x.2 (null n))).1
      rw [h0]; cd_linear
  refine ⟨fun a => (φ (paar n a (null n))).1, ?_, hfor⟩
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro x y
    exact congrArg Prod.fst (ak_aut_paar_add hφ x y)
  · intro c x
    have e : paar n (smul n c x) (null n) = smul (n+1) c (paar n x (null n)) := by
      refine Prod.ext rfl ?_
      show null n = smul n c (null n)
      cd_linear
    show (φ (paar n (smul n c x) (null n))).1 = _
    rw [e, hφ.homogen]; rfl
  · intro x y
    show (φ (paar n (mul n x y) (null n))).1 = _
    rw [← ak_paar_mul, hφ.multiplikativ, h1 x, h1 y, ak_paar_mul]; rfl
  · intro x y hxy
    have e : φ (paar n x (null n)) = φ (paar n y (null n)) := by
      rw [h1 x, h1 y]; exact congrArg (fun z => paar n z (null n)) hxy
    exact congrArg Prod.fst (hφ.injektiv _ _ e)
  · intro y
    obtain ⟨x, hx⟩ := hφ.surjektiv (paar n y (null n))
    rw [hfor x] at hx
    exact ⟨x.1, congrArg Prod.fst hx⟩

/-- Existenz im Fall `φ(u) = u`. -/
private theorem ak_zerlegung_u {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3+1) → CD F (k+3+1)) (hφ : IstAut (k+3+1) φ)
    (hu : φ (uu (k+3)) = uu (k+3)) :
    ∃ (c : Fin 3) (g : CD F (k+3) → CD F (k+3)), IstAut (k+3) g
      ∧ ∀ x, φ x = hoch (psi h w (k+3)) c.val (hebe (k+3) g x) := by
  obtain ⟨t, ht, hφt⟩ := ak_phase_wert hc hr k φ hφ hu
  have h20 := ak_zwei hc
  have hψ := psi_aut h2 hw (k+3)
  have hψ3 : ∀ x, psi h w (k+3) (psi h w (k+3) (psi h w (k+3) x)) = x :=
    fun x => (eps_psi_relationen h2 hw (k+3) x).2.1
  have hψu := ak_psi_uu h w (k+3)
  have ht3 : t = 0 ∨ t = w ∨ t = -w := by
    have : t * ((t - w) * (t + w)) = 0 := by grind
    grind
  have hform : ∀ p, Rein (k+3) p → φ (paar (k+3) p (null _))
      = paar (k+3) (φ (paar (k+3) p (null _))).1 (smul (k+3) t (φ (paar (k+3) p (null _))).1) :=
    fun p hp => Prod.ext rfl (hφt p hp)
  have hrein : ∀ p, Rein (k+3) p → Rein (k+3) (φ (paar (k+3) p (null _))).1 :=
    fun p hp => (ak_bild_rein hc hr hφ hu hp).1
  rcases ht3 with rfl | rfl | rfl
  · obtain ⟨g, hg, hgl⟩ := ak_ist_hebung hc hr hφ hu (fun p hp => by
      rw [hφt p hp, ak_smul_null])
    exact ⟨0, g, hg, hgl⟩
  · obtain ⟨g, hg, hgl⟩ := ak_ist_hebung hc hr (ak_aut_comp hψ (ak_aut_comp hψ hφ))
      (by show psi h t (k+3) (psi h t (k+3) (φ (uu (k+3)))) = _
          rw [hu, hψu, hψu]) (fun p hp => by
        have hx := hrein p hp
        show (psi h t (k+3) (psi h t (k+3) (φ (paar (k+3) p (null _))))).2 = _
        rw [hform p hp]
        generalize (φ (paar (k+3) p (null _))).1 = x at hx
        rw [ak_psi_rein h20 h t hx (ak_rein_smul _ hx),
          ak_psi_rein h20 h t (ak_rein_add (ak_rein_smul _ hx) (ak_rein_smul _ (ak_rein_smul _ hx)))
            (ak_rein_add (ak_rein_smul _ hx) (ak_rein_smul _ (ak_rein_smul _ hx)))]
        show add (k+3) _ _ = null (k+3)
        cd_linear)
    refine ⟨1, g, hg, fun x => ?_⟩
    show φ x = psi h t (k+3) (hebe (k+3) g x)
    rw [← hgl x]; exact (hψ3 _).symm
  · obtain ⟨g, hg, hgl⟩ := ak_ist_hebung hc hr (ak_aut_comp hψ hφ)
      (by show psi h w (k+3) (φ (uu (k+3))) = _
          rw [hu, hψu]) (fun p hp => by
        have hx := hrein p hp
        show (psi h w (k+3) (φ (paar (k+3) p (null _)))).2 = _
        rw [hform p hp]
        generalize (φ (paar (k+3) p (null _))).1 = x at hx
        rw [ak_psi_rein h20 h w hx (ak_rein_smul _ hx)]
        show add (k+3) _ _ = null (k+3)
        cd_linear)
    refine ⟨2, g, hg, fun x => ?_⟩
    show φ x = psi h w (k+3) (psi h w (k+3) (hebe (k+3) g x))
    rw [← hgl x]; exact (hψ3 _).symm

end AkSchluss

/-- Wortgleich mit `aut_zerlegung`. -/
private theorem ak_aut_zerlegung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1)) (hφ : IstAut (n+1) φ) :
    ∃ (s : S3D) (g : CD F n → CD F n), IstAut n g
      ∧ ∀ x : CD F (n+1), φ x = s3Wirk h w n s (hebe n g x) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by omega⟩
  rcases ak_aut_u hc hr (k+3) hn φ hφ with hu | hu
  · obtain ⟨c, g, hg, hgl⟩ := ak_zerlegung_u h2 hw hc hr k φ hφ hu
    exact ⟨(false, c), g, hg, hgl⟩
  · have hεε : ∀ x : CD F (k+3+1), eps (k+3) (eps (k+3) x) = x :=
      fun x => (eps_psi_relationen h2 hw (k+3) x).1
    obtain ⟨c, g, hg, hgl⟩ := ak_zerlegung_u h2 hw hc hr k _ (ak_aut_comp (eps_aut (k+3)) hφ)
      (by show eps (k+3) (φ (uu (k+3))) = _
          rw [hu, ← ak_eps_uu, hεε])
    refine ⟨(true, c), g, hg, fun x => ?_⟩
    show φ x = eps (k+3) (hoch (psi h w (k+3)) c.val (hebe (k+3) g x))
    rw [← hgl x]; exact (hεε _).symm

section AkEindeutig
variable {F : Type} [Field F]

/-- `ψ (g ⊕ g) = g' ⊕ g'` ist unmöglich. -/
private theorem ak_kein_psi {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (g g' : CD F (k+1) → CD F (k+1)) (hg : IstAut (k+1) g) (hg' : IstAut (k+1) g')
    (hgl : ∀ x, psi h w (k+1) (hebe (k+1) g x) = hebe (k+1) g' x) : False := by
  have hx : Rein (k+1) (g (uu k)) := (ak_aut_rein hc hr hg _).2 (ak_rein_uu k)
  have e := hgl (paar (k+1) (uu k) (null _))
  have e1 : hebe (k+1) g (paar (k+1) (uu k) (null _)) = paar (k+1) (g (uu k)) (null _) :=
    Prod.ext rfl (ak_aut_null hg)
  rw [e1, ak_psi_rein (ak_zwei hc) h w hx (ak_rein_null _)] at e
  have e2 : add (k+1) (smul (k+1) (-(h*w)) (g (uu k))) (smul (k+1) (-h) (null _)) = null (k+1) :=
    (congrArg Prod.snd e).trans (ak_aut_null hg')
  have h3 : (3 : F) ≠ 0 := by
    have h := hc 3 (by decide)
    rwa [← Semiring.ofNat_eq_natCast] at h
  apply ak_uu_ne (F := F) k
  apply hg.injektiv
  rw [ak_aut_null hg]
  apply koord_ext; intro i _
  have e2 := congrArg (fun z => koord (k+1) z i) e2
  simp only [koord_add, koord_smul, koord_null] at e2 ⊢
  have e3 : (h * w) * koord (k+1) (g (uu k)) i = 0 := by grind
  have e4 : h * w ≠ 0 := by grind
  grind

private theorem ak_hebe_uu (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    {n : Nat} {g : CD F n → CD F n} (hg : IstAut n g) : hebe n g (uu n) = uu n :=
  Prod.ext (ak_aut_null hg) (aut_isometrie hc hr n g hg).1

private theorem ak_hoch_psi_uu (h w : F) (n : Nat) : ∀ c, hoch (psi h w n) c (uu n) = uu n
  | 0 => rfl
  | c+1 => by
    show psi h w n (hoch (psi h w n) c (uu n)) = _
    rw [ak_hoch_psi_uu h w n c, ak_psi_uu]

end AkEindeutig

/-- Wortgleich mit `aut_eindeutig`. -/
private theorem ak_aut_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (s s' : S3D) (g g' : CD F n → CD F n)
    (hg : IstAut n g) (hg' : IstAut n g')
    (hgl : ∀ x : CD F (n+1), s3Wirk h w n s (hebe n g x) = s3Wirk h w n s' (hebe n g' x)) :
    s = s' ∧ ∀ y : CD F n, g y = g' y := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  have hεε : ∀ x : CD F (k+1+1), eps (k+1) (eps (k+1) x) = x :=
    fun x => (eps_psi_relationen h2 hw (k+1) x).1
  have hψ3 : ∀ x, psi h w (k+1) (psi h w (k+1) (psi h w (k+1) x)) = x :=
    fun x => (eps_psi_relationen h2 hw (k+1) x).2.1
  have hne : uu (F := F) (k+1) ≠ neg (k+1+1) (uu (k+1)) := by
    intro h
    have h := congrArg (fun z => koord (k+1+1) z (2^(k+1))) h
    simp only [koord_neg, ak_koord_uu] at h
    have := ak_zwei hc
    grind
  obtain ⟨e, c⟩ := s
  obtain ⟨e', c'⟩ := s'
  have hU := hgl (uu (k+1))
  simp only [s3Wirk, ak_hebe_uu hc hr hg, ak_hebe_uu hc hr hg', ak_hoch_psi_uu] at hU
  have hee : e = e' := by
    cases e <;> cases e'
    · rfl
    · exact absurd (hU.trans (ak_eps_uu _)) hne
    · exact absurd (hU.symm.trans (ak_eps_uu _)) hne
    · rfl
  subst hee
  have hψ : ∀ x, hoch (psi h w (k+1)) c.val (hebe (k+1) g x)
      = hoch (psi h w (k+1)) c'.val (hebe (k+1) g' x) := by
    intro x
    cases e
    · exact hgl x
    · have := congrArg (eps (k+1)) (hgl x)
      exact (hεε _).symm.trans (this.trans (hεε _))
  have gleich : (∀ x, hebe (k+1) g x = hebe (k+1) g' x) → ∀ y, g y = g' y :=
    fun H y => congrArg Prod.fst (H (paar (k+1) y y))
  have ψi : ∀ x y, psi h w (k+1) x = psi h w (k+1) y → x = y :=
    (psi_aut h2 hw (k+1)).injektiv
  have K := ak_kein_psi h2 hw hc hr k g g' hg hg'
  have K' := ak_kein_psi h2 hw hc hr k g' g hg' hg
  match c, c', hψ with
  | 0, 0, H => exact ⟨rfl, gleich H⟩
  | 1, 1, H => exact ⟨rfl, gleich (fun x => ψi _ _ (H x))⟩
  | 2, 2, H => exact ⟨rfl, gleich (fun x => ψi _ _ (ψi _ _ (H x)))⟩
  | 1, 0, H => exact (K H).elim
  | 0, 1, H => exact (K' (fun x => (H x).symm)).elim
  | 2, 1, H => exact (K (fun x => ψi _ _ (H x))).elim
  | 1, 2, H => exact (K' (fun x => (ψi _ _ (H x)).symm)).elim
  | 0, 2, H =>
    exact (K (fun x => (congrArg (psi h w (k+1)) (H x)).trans (hψ3 _))).elim
  | 2, 0, H =>
    exact (K' (fun x => (congrArg (psi h w (k+1)) (H x)).symm.trans (hψ3 _))).elim

/-- **Lemma v5-r159.6**: jeder Automorphismus von `A_{n+1}`, `n ≥ 3`, bildet `u = (0, 1)` auf `u`
oder `−u` ab. -/
theorem aut_u {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1))
    (hφ : IstAut (n+1) φ) :
    φ (uu n) = uu n ∨ φ (uu n) = neg (n+1) (uu n) := by
  exact ak_aut_u hc hr n hn φ hφ

/-- **Theoremlet v5-r159.3 (A), Existenz**: jeder Automorphismus `φ` von `A_{n+1}`, `n ≥ 3`, ist
`ε^e ψ^c (g ⊕ g)` mit einem Automorphismus `g` von `A_n`. -/
theorem aut_zerlegung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1)) (hφ : IstAut (n+1) φ) :
    ∃ (s : S3D) (g : CD F n → CD F n), IstAut n g
      ∧ ∀ x : CD F (n+1), φ x = s3Wirk h w n s (hebe n g x) := by
  exact ak_aut_zerlegung h2 hw hc hr n hn φ hφ

/-- **Theoremlet v5-r159.3 (A), Eindeutigkeit**: die Darstellung `ε^e ψ^c (g ⊕ g)` ist eindeutig. -/
theorem aut_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (s s' : S3D) (g g' : CD F n → CD F n)
    (hg : IstAut n g) (hg' : IstAut n g')
    (hgl : ∀ x : CD F (n+1), s3Wirk h w n s (hebe n g x) = s3Wirk h w n s' (hebe n g' x)) :
    s = s' ∧ ∀ y : CD F n, g y = g' y := by
  exact ak_aut_eindeutig h2 hw hc hr n hn s s' g g' hg hg' hgl

/-! ## Die Gruppe `S₃` abstrakt: `E² = 1`, `P³ = 1`, `E P E = P²` -/

private structure A1Rel {β : Type} (E P : β → β) : Prop where
  ee : ∀ x, E (E x) = x
  ppp : ∀ x, P (P (P x)) = x
  epe : ∀ x, E (P (E x)) = P (P x)

/-- `E^e P^c`. -/
private def a1_w {β : Type} (E P : β → β) (s : S3D) (x : β) : β :=
  hoch E s.1.toNat (hoch P s.2.val x)

private theorem a1_w_mul {β : Type} {E P : β → β} (r : A1Rel E P) (s t : S3D) (x : β) :
    a1_w E P s (a1_w E P t x) = a1_w E P (s3Mul s t) x := by
  have pe : ∀ x, P (E x) = E (P (P x)) := fun x => by rw [← r.epe, r.ee]
  have h0 : ∀ (f : β → β) (x : β), hoch f 0 x = x := fun _ _ => rfl
  have h1 : ∀ (f : β → β) (x : β), hoch f 1 x = f x := fun _ _ => rfl
  have h2 : ∀ (f : β → β) (x : β), hoch f 2 x = f (f x) := fun _ _ => rfl
  obtain ⟨a, i⟩ := s
  obtain ⟨b, j⟩ := t
  have hi : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  have hj : j = 0 ∨ j = 1 ∨ j = 2 := by omega
  rcases hi with rfl | rfl | rfl <;> rcases hj with rfl | rfl | rfl <;> cases a <;> cases b <;>
    simp [a1_w, s3Mul, h0, h1, h2, pe, r.ee, r.ppp]

private theorem a1_hoch_komm {β : Type} (f g : β → β) (h : ∀ x, f (g x) = g (f x)) :
    ∀ (m : Nat) (x : β), f (hoch g m x) = hoch g m (f x)
  | 0, _ => rfl
  | m+1, x => by
    show f (g (hoch g m x)) = g (hoch g m (f x))
    rw [h, a1_hoch_komm f g h m x]

private theorem a1_w_komm {β : Type} {E P : β → β} (f : β → β) (hE : ∀ x, f (E x) = E (f x))
    (hP : ∀ x, f (P x) = P (f x)) (s : S3D) (x : β) : f (a1_w E P s x) = a1_w E P s (f x) := by
  show f (hoch E _ (hoch P _ x)) = hoch E _ (hoch P _ (f x))
  rw [a1_hoch_komm f E hE, a1_hoch_komm f P hP]

private theorem a1_rel {F : Type} [CommRing F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) : A1Rel (eps (F := F) n) (psi h w n) :=
  ⟨a1_eps_eps n, a1_psi_drei h2 hw n, a1_eps_psi_eps h2 hw n⟩

private theorem a1_aut_id {F : Type} [CommRing F] (n : Nat) : IstAut n (fun x : CD F n => x) :=
  ⟨fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl, fun _ _ h => h, fun y => ⟨y, rfl⟩⟩

private theorem a1_aut_comp {F : Type} [CommRing F] (n : Nat) (g g' : CD F n → CD F n)
    (hg : IstAut n g) (hg' : IstAut n g') : IstAut n (fun x => g (g' x)) where
  additiv x y := by rw [hg'.additiv, hg.additiv]
  homogen c x := by rw [hg'.homogen, hg.homogen]
  multiplikativ x y := by rw [hg'.multiplikativ, hg.multiplikativ]
  injektiv x y h := hg'.injektiv _ _ (hg.injektiv _ _ h)
  surjektiv y := by
    obtain ⟨a, rfl⟩ := hg.surjektiv y
    obtain ⟨b, rfl⟩ := hg'.surjektiv a
    exact ⟨b, rfl⟩

private theorem a1_aut_hoch {F : Type} [CommRing F] (n : Nat) (g : CD F n → CD F n)
    (hg : IstAut n g) : ∀ m : Nat, IstAut n (hoch g m)
  | 0 => a1_aut_id n
  | m+1 => a1_aut_comp n g (hoch g m) hg (a1_aut_hoch n g hg m)

private theorem a1_aut_w {F : Type} [CommRing F] (n : Nat) (E P : CD F n → CD F n)
    (hE : IstAut n E) (hP : IstAut n P) (s : S3D) : IstAut n (a1_w E P s) :=
  a1_aut_comp n (hoch E s.1.toNat) (hoch P s.2.val) (a1_aut_hoch n E hE _) (a1_aut_hoch n P hP _)

private theorem a1_hebe_s3 {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (h w : F) (n : Nat)
    (g : CD F n → CD F n) (hg : IstAut n g) (s : S3D) (x : CD F (n+1)) :
    hebe n g (s3Wirk h w n s x) = s3Wirk h w n s (hebe n g x) :=
  a1_w_komm (hebe n g) (a1_hebe_eps n g hg) (a1_hebe_psi z2 h w n g hg) s x

/-- **Theoremlet v5-r159.3 (A), Umkehrung und Produkt**: jedes `ε^e ψ^c (g ⊕ g)` ist ein
Automorphismus, und das Produkt zweier solcher Abbildungen gehört zum Produkt in
`S₃ × Aut(A_n)`; also `Aut(A_{n+1}) ≅ Aut(A_n) × S₃`. -/
theorem aut_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (s s' : S3D) (g g' : CD F n → CD F n) (hg : IstAut n g) (hg' : IstAut n g') :
    IstAut (n+1) (fun x => s3Wirk h w n s (hebe n g x))
      ∧ ∀ x : CD F (n+1), s3Wirk h w n s (hebe n g (s3Wirk h w n s' (hebe n g' x)))
          = s3Wirk h w n (s3Mul s s') (hebe n (fun y => g (g' y)) x) := by
  have z2 := a1_zwei hc
  refine ⟨a1_aut_comp (n+1) (s3Wirk h w n s) (hebe n g)
    (a1_aut_w (n+1) (eps n) (psi h w n) (eps_aut n) (psi_aut h2 hw n) s)
    (a1_hebe_aut z2 n g hg), fun x => ?_⟩
  rw [a1_hebe_s3 z2 h w n g hg]
  exact a1_w_mul (a1_rel h2 hw n) s s' _

/-- `S₃` als Daten: das Produkt ist assoziativ, hat die Eins `(false, 0)`, Inverse, und ist nicht
kommutativ. -/
theorem s3_gruppe :
    (∀ r s t : S3D, s3Mul (s3Mul r s) t = s3Mul r (s3Mul s t))
      ∧ (∀ s : S3D, s3Mul (false, 0) s = s ∧ s3Mul s (false, 0) = s)
      ∧ (∀ s : S3D, ∃ t : S3D, s3Mul s t = (false, 0) ∧ s3Mul t s = (false, 0))
      ∧ (∃ s t : S3D, s3Mul s t ≠ s3Mul t s) := by
  refine ⟨?_, ?_, ?_, ⟨(true, 0), (false, 1), by decide⟩⟩
  · have h : ∀ (a b c : Bool) (i j k : Fin 3),
        s3Mul (s3Mul (a, i) (b, j)) (c, k) = s3Mul (a, i) (s3Mul (b, j) (c, k)) := by decide
    exact fun r s t => h r.1 s.1 t.1 r.2 s.2 t.2
  · have h : ∀ (a : Bool) (i : Fin 3),
        s3Mul (false, 0) (a, i) = (a, i) ∧ s3Mul (a, i) (false, 0) = (a, i) := by decide
    exact fun s => h s.1 s.2
  · have h : ∀ (a : Bool) (i : Fin 3), ∃ b : Bool, ∃ j : Fin 3,
        s3Mul (a, i) (b, j) = (false, 0) ∧ s3Mul (b, j) (a, i) = (false, 0) := by decide
    intro s
    obtain ⟨b, j, e⟩ := h s.1 s.2
    exact ⟨(b, j), e⟩

/-! ## Der Turm: Hebungen von `ε_t`, `ψ_t` und die Zerlegung `Σ_{n+1} = Σ_n × S₃` -/

private theorem a1_epsAuf_succ {F : Type} [CommRing F] (t n : Nat) :
    epsAuf (F := F) t (n+1) = if n + 1 = t then eps n else hebe n (epsAuf t n) := by
  funext x
  simp only [epsAuf]
  split <;> rfl

private theorem a1_psiAuf_succ {F : Type} [CommRing F] (h w : F) (t n : Nat) :
    psiAuf h w t (n+1) = if n + 1 = t then psi h w n else hebe n (psiAuf h w t n) := by
  funext x
  simp only [psiAuf]
  split <;> rfl

private theorem a1_auf_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t : Nat) : ∀ n : Nat, IstAut n (epsAuf (F := F) t n) ∧ IstAut n (psiAuf h w t n)
  | 0 => ⟨a1_aut_id 0, a1_aut_id 0⟩
  | n+1 => by
    have z2 : (2 : F) ≠ 0 := by grind
    obtain ⟨i1, i2⟩ := a1_auf_aut h2 hw t n
    rw [a1_epsAuf_succ, a1_psiAuf_succ]
    by_cases e : n + 1 = t
    · simp only [e, ↓reduceIte]
      exact ⟨eps_aut n, psi_aut h2 hw n⟩
    · simp only [e, ↓reduceIte]
      exact ⟨a1_hebe_aut z2 n _ i1, a1_hebe_aut z2 n _ i2⟩

private theorem a1_auf_rel {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t : Nat) : ∀ n : Nat, A1Rel (epsAuf (F := F) t n) (psiAuf h w t n)
  | 0 => ⟨fun _ => rfl, fun _ => rfl, fun _ => rfl⟩
  | n+1 => by
    have i := a1_auf_rel h2 hw t n
    rw [a1_epsAuf_succ, a1_psiAuf_succ]
    by_cases e : n + 1 = t
    · simp only [e, ↓reduceIte]
      exact a1_rel h2 hw n
    · simp only [e, ↓reduceIte]
      exact ⟨fun x => Prod.ext (i.ee x.1) (i.ee x.2), fun x => Prod.ext (i.ppp x.1) (i.ppp x.2),
        fun x => Prod.ext (i.epe x.1) (i.epe x.2)⟩

/-- Hebungen zu verschiedenen Stufen vertauschen. -/
private theorem a1_auf_komm {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t t' : Nat) (ht : t ≠ t') : ∀ (n : Nat) (x : CD F n),
      epsAuf t n (epsAuf t' n x) = epsAuf t' n (epsAuf t n x)
      ∧ epsAuf t n (psiAuf h w t' n x) = psiAuf h w t' n (epsAuf t n x)
      ∧ psiAuf h w t n (epsAuf t' n x) = epsAuf t' n (psiAuf h w t n x)
      ∧ psiAuf h w t n (psiAuf h w t' n x) = psiAuf h w t' n (psiAuf h w t n x)
  | 0, _ => ⟨rfl, rfl, rfl, rfl⟩
  | n+1, x => by
    have z2 : (2 : F) ≠ 0 := by grind
    have a := a1_auf_aut (F := F) h2 hw t n
    have b := a1_auf_aut (F := F) h2 hw t' n
    simp only [a1_epsAuf_succ, a1_psiAuf_succ]
    by_cases e : n + 1 = t
    · have e' : ¬ n + 1 = t' := fun q => ht (e.symm.trans q)
      simp only [e, ht, ↓reduceIte]
      exact ⟨(a1_hebe_eps n _ b.1 x).symm, (a1_hebe_eps n _ b.2 x).symm,
        (a1_hebe_psi z2 h w n _ b.1 x).symm, (a1_hebe_psi z2 h w n _ b.2 x).symm⟩
    · by_cases e' : n + 1 = t'
      · have e2 : ¬ t' = t := fun q => ht q.symm
        simp only [e', e2, ↓reduceIte]
        exact ⟨a1_hebe_eps n _ a.1 x, a1_hebe_psi z2 h w n _ a.1 x,
          a1_hebe_eps n _ a.2 x, a1_hebe_psi z2 h w n _ a.2 x⟩
      · simp only [e, e', ↓reduceIte]
        obtain ⟨p1, p2, p3, p4⟩ := a1_auf_komm h2 hw t t' ht n x.1
        obtain ⟨q1, q2, q3, q4⟩ := a1_auf_komm h2 hw t t' ht n x.2
        exact ⟨Prod.ext p1 q1, Prod.ext p2 q2, Prod.ext p3 q3, Prod.ext p4 q4⟩

private theorem a1_sig_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) : ∀ (l : SigD) (i : Nat), IstAut n (sigAb h w n i l)
  | [], _ => a1_aut_id n
  | s :: l, i => a1_aut_comp n (a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) s)
      (sigAb h w n (i+1) l)
      (a1_aut_w n _ _ (a1_auf_aut h2 hw (i+4) n).1 (a1_auf_aut h2 hw (i+4) n).2 s)
      (a1_sig_aut h2 hw n l (i+1))

private theorem a1_hoch_hebe {F : Type} (n : Nat) (f : CD F n → CD F n) :
    ∀ (m : Nat) (x : CD F (n+1)), hoch (hebe n f) m x = hebe n (hoch f m) x
  | 0, _ => rfl
  | m+1, x => by
    show hebe n f (hoch (hebe n f) m x) = _
    rw [a1_hoch_hebe n f m x]
    rfl

private theorem a1_sig_hebe {F : Type} [CommRing F] (h w : F) (n : Nat) :
    ∀ (l : SigD) (i : Nat) (x : CD F (n+1)), i + 3 + l.length ≤ n →
      sigAb h w (n+1) i l x = hebe n (sigAb h w n i l) x
  | [], _, _, _ => rfl
  | s :: l, i, x, hi => by
    simp only [List.length_cons] at hi
    have e : ¬ n + 1 = i + 4 := by omega
    show hoch (epsAuf (i+4) (n+1)) s.1.toNat (hoch (psiAuf h w (i+4) (n+1)) s.2.val
      (sigAb h w (n+1) (i+1) l x)) = _
    rw [a1_sig_hebe h w n l (i+1) x (by omega), a1_epsAuf_succ, a1_psiAuf_succ]
    simp only [e, ↓reduceIte]
    rw [a1_hoch_hebe, a1_hoch_hebe]
    rfl

private theorem a1_sig_append {F : Type} [CommRing F] (h w : F) (n : Nat) (s : S3D) :
    ∀ (l : SigD) (i : Nat) (x : CD F n), sigAb h w n i (l ++ [s]) x
      = sigAb h w n i l (a1_w (epsAuf (i + l.length + 4) n) (psiAuf h w (i + l.length + 4) n) s x)
  | [], _, _ => rfl
  | r :: l, i, x => by
    show hoch (epsAuf (i+4) n) r.1.toNat (hoch (psiAuf h w (i+4) n) r.2.val
      (sigAb h w n (i+1) (l ++ [s]) x)) = _
    rw [a1_sig_append h w n s l (i+1) x]
    have e : i + 1 + l.length + 4 = i + (r :: l).length + 4 := by
      simp only [List.length_cons]; omega
    rw [e]
    rfl

/-- Der letzte Eintrag der Liste gehört zur obersten Stufe. -/
private theorem a1_sig_top {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (k : Nat) (l : SigD) (s : S3D) (hl : l.length = k) (x : CD F (k+1+3)) :
    sigWirk h w (k+1+3) (l ++ [s]) x
      = s3Wirk h w (k+3) s (hebe (k+3) (sigWirk h w (k+3) l) x) := by
  have z2 : (2 : F) ≠ 0 := by grind
  show sigAb h w (k+3+1) 0 (l ++ [s]) x = _
  have e : k + 3 + 1 = 0 + l.length + 4 := by omega
  rw [a1_sig_append, a1_sig_hebe h w (k+3) l 0 _ (by omega), a1_epsAuf_succ, a1_psiAuf_succ]
  simp only [e, ↓reduceIte]
  exact a1_hebe_s3 z2 h w (k+3) _ (a1_sig_aut h2 hw (k+3) l 0) s x

private theorem a1_hebeAuf_aut {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (g : CD F 3 → CD F 3)
    (hg : IstAut 3 g) : ∀ k : Nat, IstAut (k+3) (hebeAuf g k)
  | 0 => hg
  | k+1 => a1_hebe_aut z2 (k+3) _ (a1_hebeAuf_aut z2 g hg k)

/-- **Theoremlet v5-r159.3 (B), Existenz**: jeder Automorphismus von `A_{k+3}` ist das Produkt
eines Elements von `Σ_{k+3}` und der Hebung eines Automorphismus der Oktonionen. -/
theorem aut_turm {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3) → CD F (k+3)) (hφ : IstAut (k+3) φ) :
    ∃ (l : SigD) (g : CD F 3 → CD F 3), l.length = k ∧ IstAut 3 g
      ∧ ∀ x : CD F (k+3), φ x = sigWirk h w (k+3) l (hebeAuf g k x) := by
  induction k with
  | zero => exact ⟨[], φ, rfl, hφ, fun _ => rfl⟩
  | succ k ih =>
    obtain ⟨s, g1, hg1, e1⟩ := aut_zerlegung h2 hw hc hr (k+3) (by omega) φ hφ
    obtain ⟨l, g, hl, hg, e2⟩ := ih g1 hg1
    refine ⟨l ++ [s], g, by simp [hl], hg, fun x => ?_⟩
    rw [a1_sig_top h2 hw k l s hl]
    refine (e1 x).trans (congrArg (s3Wirk h w (k+3) s) ?_)
    exact Prod.ext (e2 x.1) (e2 x.2)

private theorem a1_liste_ende (l : SigD) (k : Nat) (hl : l.length = k + 1) :
    ∃ (m : SigD) (s : S3D), l = m ++ [s] ∧ m.length = k := by
  have hn : l ≠ [] := by
    intro e
    rw [e] at hl
    simp at hl
  exact ⟨l.dropLast, l.getLast hn, (List.dropLast_concat_getLast hn).symm, by simp [hl]⟩

/-- **Theoremlet v5-r159.3 (B), Eindeutigkeit**. -/
theorem aut_turm_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l l' : SigD) (g g' : CD F 3 → CD F 3) (hl : l.length = k) (hl' : l'.length = k)
    (hg : IstAut 3 g) (hg' : IstAut 3 g')
    (hgl : ∀ x : CD F (k+3),
      sigWirk h w (k+3) l (hebeAuf g k x) = sigWirk h w (k+3) l' (hebeAuf g' k x)) :
    l = l' ∧ ∀ y : CD F 3, g y = g' y := by
  have z2 := a1_zwei hc
  induction k generalizing l l' with
  | zero =>
    have e : l = [] := List.eq_nil_of_length_eq_zero hl
    have e' : l' = [] := List.eq_nil_of_length_eq_zero hl'
    subst e
    subst e'
    exact ⟨rfl, hgl⟩
  | succ k ih =>
    obtain ⟨m, s, rfl, hm⟩ := a1_liste_ende l k hl
    obtain ⟨m', s', rfl, hm'⟩ := a1_liste_ende l' k hl'
    have h1 := aut_eindeutig h2 hw hc hr (k+3) (by omega) s s'
      (fun x => sigWirk h w (k+3) m (hebeAuf g k x))
      (fun x => sigWirk h w (k+3) m' (hebeAuf g' k x))
      (a1_aut_comp _ _ _ (a1_sig_aut h2 hw (k+3) m 0) (a1_hebeAuf_aut z2 g hg k))
      (a1_aut_comp _ _ _ (a1_sig_aut h2 hw (k+3) m' 0) (a1_hebeAuf_aut z2 g' hg' k))
      (fun x => by
        have := hgl x
        rw [a1_sig_top h2 hw k m s hm, a1_sig_top h2 hw k m' s' hm'] at this
        exact this)
    obtain ⟨hs, hy⟩ := h1
    obtain ⟨e, eg⟩ := ih m m' hm hm' hy
    exact ⟨by rw [e, hs], eg⟩

private theorem a1_sig_hebeAuf {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (g : CD F 3 → CD F 3) (hg : IstAut 3 g) : ∀ (k : Nat) (l : SigD) (_ : l.length = k)
      (x : CD F (k+3)),
      sigWirk h w (k+3) l (hebeAuf g k x) = hebeAuf g k (sigWirk h w (k+3) l x) := by
  have z2 : (2 : F) ≠ 0 := by grind
  intro k
  induction k with
  | zero =>
    intro l hl x
    have e : l = [] := List.eq_nil_of_length_eq_zero hl
    subst e
    rfl
  | succ k ih =>
    intro l hl x
    obtain ⟨m, s, rfl, hm⟩ := a1_liste_ende l k hl
    rw [a1_sig_top h2 hw k m s hm, a1_sig_top h2 hw k m s hm]
    show _ = hebe (k+3) (hebeAuf g k) _
    rw [a1_hebe_s3 z2 h w (k+3) _ (a1_hebeAuf_aut z2 g hg k)]
    exact congrArg (s3Wirk h w (k+3) s) (Prod.ext (ih m hm x.1) (ih m hm x.2))

/-- **Theoremlet v5-r159.3 (B), Umkehrung**: jedes solche Produkt ist ein Automorphismus, und
die Hebung `g^{(k+3)}` vertauscht mit jedem Element von `Σ_{k+3}`. -/
theorem aut_turm_umkehr {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l : SigD) (g : CD F 3 → CD F 3) (hl : l.length = k) (hg : IstAut 3 g) :
    IstAut (k+3) (fun x => sigWirk h w (k+3) l (hebeAuf g k x))
      ∧ ∀ x : CD F (k+3),
          sigWirk h w (k+3) l (hebeAuf g k x) = hebeAuf g k (sigWirk h w (k+3) l x) := by
  exact ⟨a1_aut_comp _ _ _ (a1_sig_aut h2 hw (k+3) l 0) (a1_hebeAuf_aut (a1_zwei hc) g hg k),
    a1_sig_hebeAuf h2 hw g hg k l hl⟩

private theorem a1_w_sig_komm {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n t : Nat) (s : S3D) : ∀ (l : SigD) (i : Nat) (x : CD F n), t < i + 4 →
      sigAb h w n i l (a1_w (epsAuf t n) (psiAuf h w t n) s x)
        = a1_w (epsAuf t n) (psiAuf h w t n) s (sigAb h w n i l x)
  | [], _, _, _ => rfl
  | r :: l, i, x, hi => by
    have k := a1_auf_komm (F := F) h2 hw (i+4) t (by omega) n
    show a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) r (sigAb h w n (i+1) l _)
      = a1_w _ _ s (a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) r (sigAb h w n (i+1) l x))
    rw [a1_w_sig_komm h2 hw n t s l (i+1) x (by omega)]
    refine a1_w_komm (a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) r) ?_ ?_ s _
    · exact fun y => (a1_w_komm (epsAuf t n) (fun z => (k z).1.symm)
        (fun z => (k z).2.2.1.symm) r y).symm
    · exact fun y => (a1_w_komm (psiAuf h w t n) (fun z => (k z).2.1.symm)
        (fun z => (k z).2.2.2.symm) r y).symm

private theorem a1_sig_mul {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) : ∀ (l l' : SigD) (i : Nat) (x : CD F n), l.length = l'.length →
      sigAb h w n i l (sigAb h w n i l' x) = sigAb h w n i (List.zipWith s3Mul l l') x
  | [], [], _, _, _ => rfl
  | [], _ :: _, _, _, e => by simp at e
  | _ :: _, [], _, _, e => by simp at e
  | s :: l, s' :: l', i, x, e => by
    simp only [List.length_cons, Nat.add_right_cancel_iff] at e
    show a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) s (sigAb h w n (i+1) l
        (a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) s' (sigAb h w n (i+1) l' x)))
      = a1_w (epsAuf (i+4) n) (psiAuf h w (i+4) n) (s3Mul s s')
          (sigAb h w n (i+1) (List.zipWith s3Mul l l') x)
    rw [a1_w_sig_komm h2 hw n (i+4) s' l (i+1) _ (by omega), a1_w_mul (a1_auf_rel h2 hw (i+4) n),
      a1_sig_mul h2 hw n l l' (i+1) x e]

/-- **Theoremlet v5-r159.3 (B), Gruppe**: `Σ_{k+3}` ist `S₃^k`: das Produkt zweier Elemente gehört
zum Produkt der Listen Eintrag für Eintrag. -/
theorem sig_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (k : Nat) (l l' : SigD) (hl : l.length = k) (hl' : l'.length = k) (x : CD F (k+3)) :
    sigWirk h w (k+3) l (sigWirk h w (k+3) l' x)
      = sigWirk h w (k+3) (List.zipWith s3Mul l l') x := by
  exact a1_sig_mul h2 hw (k+3) l l' 0 x (hl.trans hl'.symm)

private theorem a1_hebeAuf_tensor {F : Type} [CommRing F] (g : CD F 3 → CD F 3)
    (hg : IstAut 3 g) (p : CD F 3) : ∀ (k : Nat) (u : CD F k),
      hebeAuf g k (tensor k p u) = tensor k (g p) u
  | 0, u => hg.homogen u p
  | k+1, u => Prod.ext (a1_hebeAuf_tensor g hg p k u.1) (a1_hebeAuf_tensor g hg p k u.2)

private theorem a1_hebeAuf_el {F : Type} [Field F] (z2 : (2 : F) ≠ 0) (g : CD F 3 → CD F 3)
    (hg : IstAut 3 g) (k : Nat) (u : CD F k) (a : F) (p : CD F 3) :
    hebeAuf g k (el k u a p) = el k u a (g p) := by
  have h := a1_hebeAuf_aut z2 g hg k
  show hebeAuf g k (add (k+3) (smul (k+3) a (eins (k+3))) (tensor k p u))
    = add (k+3) (smul (k+3) a (eins (k+3))) (tensor k (g p) u)
  rw [h.additiv, h.homogen, a1_aut_eins _ _ h, a1_hebeAuf_tensor g hg]

/-- **Theoremlet v5-r159.3 (C)**: für jeden Automorphismus `φ` von `A_{k+3}` gibt es ein Element
von `Σ_{k+3}`, das jede Kopie `O_u` auf dieselbe Menge abbildet wie `φ`. Die Bahnen der Kopien
unter der vollen Automorphismengruppe sind also die Bahnen unter `Σ_{k+3}` (die Sorten). -/
theorem aut_bahnen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3) → CD F (k+3)) (hφ : IstAut (k+3) φ) :
    ∃ l : SigD, l.length = k ∧ ∀ (u : CD F k) (z : CD F (k+3)),
      (∃ x : CD F (k+3), InO k u x ∧ z = φ x)
        ↔ (∃ x : CD F (k+3), InO k u x ∧ z = sigWirk h w (k+3) l x) := by
  have z2 := a1_zwei hc
  obtain ⟨l, g, hl, hg, e⟩ := aut_turm h2 hw hc hr k φ hφ
  refine ⟨l, hl, fun u z => ⟨?_, ?_⟩⟩
  · rintro ⟨x, ⟨a, p, hp, rfl⟩, rfl⟩
    refine ⟨el k u a (g p), ⟨a, g p, a1_aut_rein z2 3 g hg p hp, rfl⟩, ?_⟩
    rw [e, a1_hebeAuf_el z2 g hg]
  · rintro ⟨x, ⟨a, p, hp, rfl⟩, rfl⟩
    obtain ⟨q, rfl⟩ := hg.surjektiv p
    refine ⟨el k u a q, ⟨a, q, ?_, rfl⟩, ?_⟩
    · exact (a1_aut_re0 z2 3 g hg q).symm.trans hp
    · rw [e, a1_hebeAuf_el z2 g hg]

/-- **Lemma v5-r157.4 (b)**: `ψ₁ = 1`. -/
theorem psi_eins {F : Type} [Field F] {h w : F} (x : CD F (0+1)) : psi h w 0 x = x := by
  have h0 : ∀ (c d : F) (a b : CD F 0), add 0 (sub 0 (reT 0 a) (smul 0 c (imT 0 a)))
      (smul 0 d (imT 0 b)) = a := fun c d a b => by
    show (show F from a) * 1 - c * ((show F from a) - (show F from a) * 1)
      + d * ((show F from b) - (show F from b) * 1) = (show F from a)
    grind
  have h1 : ∀ (c d : F) (a b : CD F 0), sub 0 (sub 0 (reT 0 b) (smul 0 d (imT 0 a)))
      (smul 0 c (imT 0 b)) = b := fun c d a b => by
    show (show F from b) * 1 - d * ((show F from a) - (show F from a) * 1)
      - c * ((show F from b) - (show F from b) * 1) = (show F from b)
    grind
  exact Prod.ext (h0 h (h * w) x.1 x.2) (h1 h (h * w) x.1 x.2)

/-- Die Automorphismen von `A_n` bilden eine Gruppe: Identität, Verkettung, Umkehrabbildung. -/
theorem istAut_gruppe {F : Type} [Field F] (n : Nat) :
    IstAut n (fun x : CD F n => x)
      ∧ (∀ g g' : CD F n → CD F n, IstAut n g → IstAut n g' → IstAut n (fun x => g (g' x)))
      ∧ (∀ g : CD F n → CD F n, IstAut n g → ∃ g' : CD F n → CD F n, IstAut n g'
          ∧ (∀ x, g (g' x) = x) ∧ ∀ x, g' (g x) = x) := by
  refine ⟨a1_aut_id n, a1_aut_comp n, fun g hg => ?_⟩
  have hs : ∀ y, g (Classical.choose (hg.surjektiv y)) = y :=
    fun y => Classical.choose_spec (hg.surjektiv y)
  refine ⟨fun y => Classical.choose (hg.surjektiv y), ⟨?_, ?_, ?_, ?_, ?_⟩, hs,
    fun x => hg.injektiv _ _ (hs (g x))⟩
  · intro x y
    apply hg.injektiv
    rw [hs, hg.additiv, hs, hs]
  · intro c x
    apply hg.injektiv
    rw [hs, hg.homogen, hs]
  · intro x y
    apply hg.injektiv
    rw [hs, hg.multiplikativ, hs, hs]
  · intro x y e
    have e' := congrArg g e
    rwa [hs, hs] at e'
  · exact fun y => ⟨g y, hg.injektiv _ _ (hs (g y))⟩

/-- **Lemma v5-r159.4, letzter Teil**: `x` ist genau dann ein alternatives Element, wenn `φ(x)`
eines ist. -/
theorem aut_alternativ {F : Type} [Field F] (n : Nat) (φ : CD F n → CD F n) (hφ : IstAut n φ)
    (x : CD F n) : AltEl n x ↔ AltEl n (φ x) := by
  constructor
  · intro h z
    obtain ⟨y, rfl⟩ := hφ.surjektiv z
    rw [← hφ.multiplikativ, ← hφ.multiplikativ, ← hφ.multiplikativ, ← hφ.multiplikativ, h y]
  · intro h y
    apply hφ.injektiv
    rw [hφ.multiplikativ, hφ.multiplikativ, hφ.multiplikativ, hφ.multiplikativ, h (φ y)]

private theorem a1_hebeAuf_comp {F : Type} (g g' : CD F 3 → CD F 3) : ∀ (k : Nat)
    (x : CD F (k+3)), hebeAuf g k (hebeAuf g' k x) = hebeAuf (fun y => g (g' y)) k x
  | 0, _ => rfl
  | k+1, x => Prod.ext (a1_hebeAuf_comp g g' k x.1) (a1_hebeAuf_comp g g' k x.2)

/-- **Theoremlet v5-r159.3 (B), Produkt**: das Produkt zweier Automorphismen gehört zum Produkt
in `S₃^k × Aut(𝕆)`; also `Aut(A_{k+3}) ≅ Aut(𝕆) × S₃^k`. -/
theorem aut_turm_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l l' : SigD) (g g' : CD F 3 → CD F 3) (hl : l.length = k) (hl' : l'.length = k)
    (hg : IstAut 3 g) (hg' : IstAut 3 g') (x : CD F (k+3)) :
    sigWirk h w (k+3) l (hebeAuf g k (sigWirk h w (k+3) l' (hebeAuf g' k x)))
      = sigWirk h w (k+3) (List.zipWith s3Mul l l') (hebeAuf (fun y => g (g' y)) k x) := by
  rw [← a1_sig_hebeAuf h2 hw g hg k l' hl', a1_hebeAuf_comp, sig_produkt h2 hw k l l' hl hl']

/-- **Theoremlet v5-r159.3 (C), als Aussage über Bahnen**: zwei Kopien `O_u`, `O_v` liegen genau
dann in einer Bahn der vollen Automorphismengruppe, wenn sie in einer Bahn von `Σ_{k+3}` liegen. -/
theorem aut_sorten {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (u v : CD F k) :
    (∃ φ : CD F (k+3) → CD F (k+3), IstAut (k+3) φ
        ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = φ x)
      ↔ (∃ l : SigD, l.length = k
        ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = sigWirk h w (k+3) l x) := by
  constructor
  · rintro ⟨φ, hφ, h⟩
    obtain ⟨l, hl, e⟩ := aut_bahnen h2 hw hc hr k φ hφ
    exact ⟨l, hl, fun z => (h z).trans (e u z)⟩
  · rintro ⟨l, _, hz⟩
    exact ⟨sigWirk h w (k+3) l, a1_sig_aut h2 hw (k+3) l 0, hz⟩

end QSFormal.Kopienturm
