import QSFormal.Kopienturm.Struktur

/-!
# H639, Teile 1 und 2 des Satzes: die Vorzeichenformel und P1 für jede Stufe

Über `Int`, auf der Basis. Stufe `n = k + 3`, Blöcke `a, b < 2^k`.
-/

namespace QSFormal.Kopienturm

/-! ### Hilfssätze -/

private theorem ofFn_ext (n : Nat) (f g : Nat → Int) (h : ∀ c, c < 2^n → f c = g c) :
    ofFn n f = ofFn n g := by
  apply koord_ext
  intro i hi
  rw [koord_ofFn n f i hi, koord_ofFn n g i hi]
  exact h i hi

private theorem ofFn_null (n : Nat) : ofFn n (fun _ => (0 : Int)) = null n := by
  apply koord_ext
  intro i hi
  rw [koord_ofFn n _ i hi, koord_null]

private theorem e_tief (k a : Nat) (ha : a < 2^k) : e (k+1) a = (e k a, null k) := by
  show ((ofFn k (fun c => if c = a then (1 : Int) else 0),
        ofFn k (fun c => if 2^k + c = a then (1 : Int) else 0)) : CD Int k × CD Int k)
      = (ofFn k (fun c => if c = a then (1 : Int) else 0), null k)
  refine congrArg (Prod.mk _) ?_
  rw [← ofFn_null]
  apply ofFn_ext
  intro c _
  have h : ¬ (2^k + c = a) := by omega
  simp only [h, ↓reduceIte]

private theorem e_hoch (k a : Nat) (_ha : a < 2^k) : e (k+1) (2^k + a) = (null k, e k a) := by
  show ((ofFn k (fun c => if c = 2^k + a then (1 : Int) else 0),
        ofFn k (fun c => if 2^k + c = 2^k + a then (1 : Int) else 0)) : CD Int k × CD Int k)
      = (null k, ofFn k (fun c => if c = a then (1 : Int) else 0))
  refine Prod.ext ?_ ?_
  · show ofFn k (fun c => if c = 2^k + a then (1 : Int) else 0) = null k
    rw [← ofFn_null]
    apply ofFn_ext
    intro c hc
    have h : ¬ (c = 2^k + a) := by omega
    simp only [h, ↓reduceIte]
  · apply ofFn_ext
    intro c _
    have h : (2^k + c = 2^k + a) = (c = a) := propext (by omega)
    simp only [h]

private theorem stufe_zerlegen (k a : Nat) (ha : a < 2^(k+1)) :
    a < 2^k ∨ ∃ a', a' < 2^k ∧ a = 2^k + a' := by
  rw [Nat.pow_succ] at ha
  by_cases h : a < 2^k
  · exact Or.inl h
  · exact Or.inr ⟨a - 2^k, by omega, by omega⟩

private theorem dirMul_null : ∀ (k : Nat) (x : CD Int k),
    dirMul k (null k) x = null k ∧ dirMul k x (null k) = null k
  | 0, x => ⟨Int.zero_mul _, Int.mul_zero _⟩
  | k+1, x => by
    have h1 := fun y => (dirMul_null k y).1
    have h2 := fun y => (dirMul_null k y).2
    have hs : sub k (null k) (null k) = (null k : CD Int k) := by cd_linear
    have hn : sub k (neg k (null k)) (null k) = (null k : CD Int k) := by cd_linear
    constructor
    · show ((sub k (dirMul k (null k) x.1) (dirMul k x.2 (null k)),
            sub k (neg k (dirMul k x.2 (null k))) (dirMul k (null k) x.1)) : CD Int k × CD Int k)
          = (null k, null k)
      simp only [h1, h2, hs, hn]
    · show ((sub k (dirMul k x.1 (null k)) (dirMul k (null k) x.2),
            sub k (neg k (dirMul k (null k) x.1)) (dirMul k x.2 (null k))) : CD Int k × CD Int k)
          = (null k, null k)
      simp only [h1, h2, hs, hn]

private theorem dirMul_null_links (k : Nat) (y : CD Int k) : dirMul k (null k) y = null k :=
  (dirMul_null k y).1

private theorem dirMul_null_rechts (k : Nat) (x : CD Int k) : dirMul k x (null k) = null k :=
  (dirMul_null k x).2

private theorem bits_succ (k a : Nat) :
    bits (k+1) a = bits k a + (if a.testBit k then 1 else 0) := by
  unfold bits
  rw [List.range_succ, List.countP_append, List.countP_singleton]

private theorem bits_tief (k a : Nat) (ha : a < 2^k) : bits (k+1) a = bits k a := by
  rw [bits_succ, Nat.testBit_lt_two_pow ha]
  rfl

private theorem bits_hoch (k a : Nat) (ha : a < 2^k) : bits (k+1) (2^k + a) = bits k a + 1 := by
  have h1 : (2^k + a).testBit k = true := by
    rw [Nat.testBit_two_pow_add_eq, Nat.testBit_lt_two_pow ha]; rfl
  have h2 : bits k (2^k + a) = bits k a := by
    unfold bits
    apply List.countP_congr
    intro i hi
    rw [Nat.testBit_two_pow_add_gt (List.mem_range.mp hi)]
  rw [bits_succ, h1, h2]
  rfl

private theorem plus_or (k x : Nat) (hx : x < 2^k) : 2^k + x = 2^k ||| x := by
  have h := Nat.two_pow_add_eq_or_of_lt hx 1
  rwa [Nat.mul_one] at h

private theorem plus_xor (k x : Nat) (hx : x < 2^k) : 2^k + x = 2^k ^^^ x := by
  rw [plus_or k x hx]
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.testBit_or, Nat.testBit_xor, Nat.testBit_two_pow]
  by_cases h : k = i
  · subst h
    rw [Nat.testBit_lt_two_pow hx]
    simp
  · simp [h]

private theorem or_th (k a b : Nat) (hb : b < 2^k) (h : a ||| b < 2^k) :
    a ||| (2^k + b) = 2^k + (a ||| b) := by
  rw [plus_or k b hb, plus_or k _ h, ← Nat.or_assoc, Nat.or_comm a, Nat.or_assoc]

private theorem or_ht (k a b : Nat) (ha : a < 2^k) (h : a ||| b < 2^k) :
    (2^k + a) ||| b = 2^k + (a ||| b) := by
  rw [plus_or k a ha, plus_or k _ h, Nat.or_assoc]

private theorem or_hh (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) (h : a ||| b < 2^k) :
    (2^k + a) ||| (2^k + b) = 2^k + (a ||| b) := by
  rw [plus_or k a ha, plus_or k b hb, plus_or k _ h, Nat.or_assoc, ← Nat.or_assoc a,
    Nat.or_comm a, Nat.or_assoc (2^k), ← Nat.or_assoc (2^k), Nat.or_self]

private theorem xor_th (k a b : Nat) (hb : b < 2^k) (h : a ^^^ b < 2^k) :
    a ^^^ (2^k + b) = 2^k + (a ^^^ b) := by
  rw [plus_xor k b hb, plus_xor k _ h, ← Nat.xor_assoc, Nat.xor_comm a, Nat.xor_assoc]

private theorem xor_ht (k a b : Nat) (ha : a < 2^k) (h : a ^^^ b < 2^k) :
    (2^k + a) ^^^ b = 2^k + (a ^^^ b) := by
  rw [plus_xor k a ha, plus_xor k _ h, Nat.xor_assoc]

private theorem xor_hh (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    (2^k + a) ^^^ (2^k + b) = a ^^^ b := by
  rw [plus_xor k a ha, plus_xor k b hb, Nat.xor_comm (2^k) a, Nat.xor_assoc,
    ← Nat.xor_assoc (2^k), Nat.xor_self, Nat.zero_xor]

private theorem dot_null_links : ∀ (k : Nat) (y : CD Int k), dot k (null k) y = 0
  | 0, y => Int.zero_mul _
  | k+1, y => by
    show dot k (null k) y.1 + dot k (null k) y.2 = 0
    rw [dot_null_links k, dot_null_links k]
    rfl

private theorem dot_null_rechts : ∀ (k : Nat) (x : CD Int k), dot k x (null k) = 0
  | 0, x => Int.mul_zero _
  | k+1, x => by
    show dot k x.1 (null k) + dot k x.2 (null k) = 0
    rw [dot_null_rechts k, dot_null_rechts k]
    rfl

private theorem dot_basis (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    dot k (e k a) (e k b) = if a = b then 1 else 0 := by
  induction k generalizing a b with
  | zero =>
    have ha0 : a = 0 := Nat.lt_one_iff.mp ha
    have hb0 : b = 0 := Nat.lt_one_iff.mp hb
    subst ha0 hb0
    decide
  | succ k ih =>
    have hD : ∀ x1 x2 y1 y2 : CD Int k,
        dot (k+1) (x1, x2) (y1, y2) = dot k x1 y1 + dot k x2 y2 := fun _ _ _ _ => rfl
    rcases stufe_zerlegen k a ha with ha | ⟨a', ha', rfl⟩ <;>
      rcases stufe_zerlegen k b hb with hb | ⟨b', hb', rfl⟩
    · rw [e_tief k a ha, e_tief k b hb, hD, dot_null_links, ih a b ha hb, Int.add_zero]
    · rw [e_tief k a ha, e_hoch k b' hb', hD, dot_null_links, dot_null_rechts]
      have h : ¬ (a = 2^k + b') := by omega
      simp only [h, ↓reduceIte]
      rfl
    · rw [e_hoch k a' ha', e_tief k b hb, hD, dot_null_links, dot_null_rechts]
      have h : ¬ (2^k + a' = b) := by omega
      simp only [h, ↓reduceIte]
      rfl
    · rw [e_hoch k a' ha', e_hoch k b' hb', hD, dot_null_links, ih a' b' ha' hb', Int.zero_add]
      have h : (2^k + a' = 2^k + b') = (a' = b') := propext (by omega)
      simp only [h]

/-- **Vorzeichenformel**: `M_n(f_a, f_b) = (−1)^{|a ∨ b|} f_{a ⊕ b}` in jeder Stufe. -/
theorem dirMul_basis_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    dirMul k (e k a) (e k b) = smul k ((-1 : Int) ^ bits k (a ||| b)) (e k (a ^^^ b)) := by
  induction k generalizing a b with
  | zero =>
    have ha0 : a = 0 := Nat.lt_one_iff.mp ha
    have hb0 : b = 0 := Nat.lt_one_iff.mp hb
    subst ha0 hb0
    decide
  | succ k ih =>
    have hM : ∀ x1 x2 y1 y2 : CD Int k, dirMul (k+1) (x1, x2) (y1, y2)
        = (sub k (dirMul k x1 y1) (dirMul k y2 x2),
           sub k (neg k (dirMul k y2 x1)) (dirMul k x2 y1)) := fun _ _ _ _ => rfl
    have hS : ∀ (c : Int) (x1 x2 : CD Int k),
        smul (k+1) c (x1, x2) = (smul k c x1, smul k c x2) := fun _ _ _ => rfl
    rcases stufe_zerlegen k a ha with ha | ⟨a', ha', rfl⟩ <;>
      rcases stufe_zerlegen k b hb with hb | ⟨b', hb', rfl⟩
    · have ho := Nat.or_lt_two_pow ha hb
      have hx := Nat.xor_lt_two_pow ha hb
      rw [e_tief k a ha, e_tief k b hb, e_tief k _ hx, bits_tief k _ ho, hM, hS] 
      simp only [dirMul_null_links, dirMul_null_rechts]
      rw [ih a b ha hb]
      refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear
    · have ho := Nat.or_lt_two_pow ha hb'
      have hx := Nat.xor_lt_two_pow ha hb'
      rw [e_tief k a ha, e_hoch k b' hb', xor_th k a b' hb' hx, or_th k a b' hb' ho,
        e_hoch k _ hx, bits_hoch k _ ho, hM, hS, Int.pow_succ] 
      simp only [dirMul_null_rechts]
      rw [ih b' a hb' ha,
        Nat.or_comm b' a, Nat.xor_comm b' a]
      refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear
    · have ho := Nat.or_lt_two_pow ha' hb
      have hx := Nat.xor_lt_two_pow ha' hb
      rw [e_hoch k a' ha', e_tief k b hb, xor_ht k a' b ha' hx, or_ht k a' b ha' ho,
        e_hoch k _ hx, bits_hoch k _ ho, hM, hS, Int.pow_succ] 
      simp only [dirMul_null_links, dirMul_null_rechts]
      rw [ih a' b ha' hb]
      refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear
    · have ho := Nat.or_lt_two_pow ha' hb'
      have hx := Nat.xor_lt_two_pow ha' hb'
      rw [e_hoch k a' ha', e_hoch k b' hb', xor_hh k a' b' ha' hb', or_hh k a' b' ha' hb' ho,
        e_tief k _ hx, bits_hoch k _ ho, hM, hS, Int.pow_succ] 
      simp only [dirMul_null_rechts]
      rw [ih b' a' hb' ha',
        Nat.or_comm b' a', Nat.xor_comm b' a']
      refine Prod.ext ?_ ?_ <;> dsimp only <;> cd_linear


/-- Für `k ≤ 8` stimmt `bits k` mit der bisherigen Zählung `popcount` überein. -/
theorem bits_eq_popcount (k a : Nat) (hk : k ≤ 8) (ha : a < 2^k) : bits k a = popcount a := by
  have h : ∀ d, bits (k+d) a = bits k a := by
    intro d
    induction d with
    | zero => rfl
    | succ d ih =>
      have hlt : a < 2^(k+d) :=
        Nat.lt_of_lt_of_le ha (Nat.pow_le_pow_right (by decide) (Nat.le_add_right k d))
      rw [← Nat.add_assoc, bits_tief _ _ hlt, ih]
  have h8 : k + (8 - k) = 8 := by omega
  have hp : popcount a = bits 8 a := rfl
  rw [hp, ← h (8 - k), h8]


/-- `e_i ⊗ f_a` ist der Basisvektor `e_{8a+i}` der Stufe `k + 3`. -/
theorem ef_basis_alle (k i a : Nat) (ha : a < 2^k) (hi : i < 8) :
    ef k i a = e (k+3) (8*a+i) := by
  apply koord_ext_block
  intro b hb c hc
  show koord (k+3) (tensor k (basis 3 i) (basis k a)) (8*b+c)
    = koord (k+3) (basis (k+3) (8*a+i)) (8*b+c)
  rw [koord_tensor_block _ _ _ _ _ hc, koord_basis (α := Int) (k+3) _ _ (block_lt k b c hb hc),
    koord_basis (α := Int) k a b hb, koord_basis (α := Int) 3 i c hc]
  have h : (8*b+c = 8*a+i) = (b = a ∧ c = i) := propext (by omega)
  simp only [h]
  by_cases h1 : b = a <;> by_cases h2 : c = i <;> simp [h1, h2]


/-- **P1 (a) für jede Stufe**: das wirkliche Produkt `(e_i ⊗ f_a)(e_j ⊗ f_b)` für `i ≠ j`. -/
theorem p1a_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) :
    ∀ i ∈ imag, ∀ j ∈ imag, i ≠ j → StrukturAk k a b i j := by
  intro i hi j hj hij
  have h := (struktur (e 3 i) (e 3 j) _ (okt_conj i hi) (okt_conj j hj) rfl
    (okt_schief i hi j hj hij) k (e k a) (e k b)).1
  unfold StrukturAk
  show mul (k+3) (tensor k (e 3 i) (e k a)) (tensor k (e 3 j) (e k b)) = _
  rw [h, dirMul_basis_alle k a b ha hb, smul_tensor _ _ k _ (fun a z => mul_smul3 _ a 3 z)]


/-- **P1 (c) für jede Stufe**: `(e₁ ⊗ f_a)(e₁ ⊗ f_b)` liegt im Kern, ist für `a = b` gleich
`−e₀` und sonst schiefsymmetrisch. (P1 (b) ist `p1b` und gilt schon für jede Stufe.) -/
theorem p1c_alle (k a b : Nat) (ha : a < 2^k) (hb : b < 2^k) : StrukturC k a b := by
  apply strukturC_von
  · intro h
    subst h
    have h1 : smul k (1 : Int) (basis k 0) = e k 0 := by
      show _ = basis k 0
      cd_linear
    rw [kern_diag, dot_basis k a a ha ha]
    simp only [↓reduceIte]
    rw [h1, neg_tensor]
    exact congrArg (neg (k+3)) (ef_basis_alle k 0 0 (Nat.two_pow_pos k) (by decide))
  · intro h
    have hp := kern_polar k (e k a) (e k b)
    rw [dot_basis k a b ha hb] at hp
    simp only [h, ↓reduceIte] at hp
    apply koord_ext
    intro i _
    have hi := congrArg (fun x => koord k x i) hp
    simp only [koord_add, koord_smul] at hi
    rw [koord_neg]
    omega


end QSFormal.Kopienturm
