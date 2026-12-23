import QSFormal.Kopienturm

namespace QSFormal.Kopienturm

def null' {α : Type} [OfNat α 0] : (n : Nat) → CD α n
  | 0 => (0 : α)
  | n+1 => (null' n, null' n)

section Koordinaten
variable {α : Type}

/-- Die Koordinate `i` eines Vektors der Stufe `n`. Gemeint für `i < 2^n`; allgemein zählen nur
die untersten `n` Bits von `i`. Stelle `n − 1` wählt die Hälfte, wie in `ofFn` und `basis`. -/
def koord : (n : Nat) → CD α n → Nat → α
  | 0, x, _ => x
  | n+1, x, i => if i.testBit n then koord n x.2 i else koord n x.1 i

/-- Die Koordinate hängt nur von den untersten `n` Bits des Index ab. -/
theorem koord_congr : ∀ (n : Nat) (x : CD α n) (i i' : Nat),
    (∀ m, m < n → i.testBit m = i'.testBit m) → koord n x i = koord n x i'
  | 0, _, _, _, _ => rfl
  | n+1, x, i, i', h => by
    simp only [koord]
    rw [h n (Nat.lt_succ_self n)]
    split
    · exact koord_congr n x.2 i i' (fun m hm => h m (Nat.lt_succ_of_lt hm))
    · exact koord_congr n x.1 i i' (fun m hm => h m (Nat.lt_succ_of_lt hm))

/-- Zwei Vektoren mit gleichen Koordinaten sind gleich. -/
theorem koord_ext : ∀ (n : Nat) (x y : CD α n),
    (∀ i, i < 2^n → koord n x i = koord n y i) → x = y
  | 0, _, _, h => h 0 (by decide)
  | n+1, x, y, h => by
    have h1 : x.1 = y.1 := koord_ext n x.1 y.1 (fun i hi => by
      have := h i (by rw [Nat.pow_succ]; omega)
      simpa only [koord, Nat.testBit_lt_two_pow hi, Bool.false_eq_true, ↓reduceIte] using this)
    have h2 : x.2 = y.2 := koord_ext n x.2 y.2 (fun i hi => by
      have := h (2^n + i) (by rw [Nat.pow_succ]; omega)
      have hb : (2^n + i).testBit n = true := by
        rw [Nat.testBit_two_pow_add_eq, Nat.testBit_lt_two_pow hi]; rfl
      simp only [koord, hb, ↓reduceIte] at this
      rw [koord_congr n x.2 (2^n + i) i (fun m hm => Nat.testBit_two_pow_add_gt hm i),
          koord_congr n y.2 (2^n + i) i (fun m hm => Nat.testBit_two_pow_add_gt hm i)] at this
      exact this)
    exact Prod.ext h1 h2

theorem koord_add [Add α] : ∀ (n : Nat) (x y : CD α n) (i : Nat),
    koord n (add n x y) i = koord n x i + koord n y i
  | 0, _, _, _ => rfl
  | n+1, x, y, i => by
    simp only [koord, add]
    split <;> exact koord_add n _ _ _

theorem koord_sub [Sub α] : ∀ (n : Nat) (x y : CD α n) (i : Nat),
    koord n (sub n x y) i = koord n x i - koord n y i
  | 0, _, _, _ => rfl
  | n+1, x, y, i => by
    simp only [koord, sub]
    split <;> exact koord_sub n _ _ _

theorem koord_neg [Neg α] : ∀ (n : Nat) (x : CD α n) (i : Nat),
    koord n (neg n x) i = -(koord n x i)
  | 0, _, _ => rfl
  | n+1, x, i => by
    simp only [koord, neg]
    split <;> exact koord_neg n _ _

theorem koord_smul [Mul α] : ∀ (n : Nat) (c : α) (x : CD α n) (i : Nat),
    koord n (smul n c x) i = c * koord n x i
  | 0, _, _, _ => rfl
  | n+1, c, x, i => by
    simp only [koord, smul]
    split <;> exact koord_smul n _ _ _

theorem koord_null [OfNat α 0] : ∀ (n : Nat) (i : Nat), koord n (null' (α := α) n) i = 0
  | 0, _ => rfl
  | n+1, i => by
    simp only [koord, null']
    split <;> exact koord_null n _

theorem koord_ofFn : ∀ (n : Nat) (f : Nat → α) (i : Nat), i < 2^n → koord n (ofFn n f) i = f i
  | 0, f, i, hi => by
    have : i = 0 := Nat.lt_one_iff.mp hi
    subst this; rfl
  | n+1, f, i, hi => by
    have hi' : i < 2 * 2^n := by rw [Nat.pow_succ] at hi; omega
    by_cases h : i < 2^n
    · simp only [koord, ofFn, Nat.testBit_lt_two_pow h, Bool.false_eq_true, ↓reduceIte]
      exact koord_ofFn n f i h
    · obtain ⟨r, rfl⟩ : ∃ r, i = 2^n + r := ⟨i - 2^n, by omega⟩
      have hr : r < 2^n := by omega
      have hb : (2^n + r).testBit n = true := by
        rw [Nat.testBit_two_pow_add_eq, Nat.testBit_lt_two_pow hr]; rfl
      simp only [koord, ofFn, hb, ↓reduceIte]
      rw [koord_congr n _ (2^n + r) r (fun m hm => Nat.testBit_two_pow_add_gt hm r)]
      exact koord_ofFn n (fun c => f (2^n + c)) r hr

theorem koord_basis [OfNat α 0] [OfNat α 1] (n j i : Nat) (hi : i < 2^n) :
    koord n (basis (α := α) n j) i = if i = j then 1 else 0 :=
  koord_ofFn n _ i hi

/-- Koordinaten von `x ⊗ u`: Block `i / 8`, darin die Koordinate `i mod 8` von `x`. -/
theorem koord_tensor [Mul α] : ∀ (k : Nat) (x : CD α 3) (u : CD α k) (i : Nat),
    koord (k+3) (tensor k x u) i = koord k u (i / 8) * koord 3 x i
  | 0, x, u, i => koord_smul (α := α) 3 u x i
  | k+1, x, u, i => by
    have hb : (i / 8).testBit k = i.testBit (k+3) := Nat.testBit_div_two_pow (n := 3) i k
    show (if i.testBit (k+3) then koord (k+3) (tensor k x u.2) i
            else koord (k+3) (tensor k x u.1) i)
          = (if (i / 8).testBit k then koord k u.2 (i / 8) else koord k u.1 (i / 8))
              * koord 3 x i
    rw [hb]
    split
    · exact koord_tensor k x u.2 i
    · exact koord_tensor k x u.1 i

end Koordinaten

/-- Beweist lineare Identitäten in `CD F n` koordinatenweise: Koordinaten nehmen, die Regeln für
`add`, `sub`, `neg`, `smul`, `null`, `tensor` und `basis` anwenden, den Rest erledigt `grind`. -/
macro "cd_linear" : tactic =>
  `(tactic| (apply koord_ext; intro i hi;
             (try (set_option linter.unusedSimpArgs false in
                   simp only [koord_add, koord_sub, koord_neg, koord_smul, koord_null,
                     koord_tensor, koord_basis _ _ _ hi]));
             grind))

section Test
open Lean Grind

example {F : Type} [CommRing F] (n : Nat) (a b : CD F n) (s t : F) :
    add n (smul n s a) (sub n (smul n t a) (neg n b)) = add n b (smul n (s + t) a) := by
  cd_linear

example {F : Type} [CommRing F] (n : Nat) (a : CD F n) : sub n a a = null' n := by
  cd_linear

example {F : Type} [CommRing F] (k : Nat) (x : CD F 3) (u v : CD F k) :
    tensor k x (add k u v) = add (k+3) (tensor k x u) (tensor k x v) := by
  cd_linear

example {F : Type} [CommRing F] (k : Nat) (x y : CD F 3) (c : F) (u : CD F k) :
    tensor k (add 3 x (smul 3 c y)) u = add (k+3) (tensor k x u) (smul (k+3) c (tensor k y u)) := by
  cd_linear

example {F : Type} [CommRing F] (n : Nat) (c d : F) :
    add n (smul n c (basis n 0)) (smul n d (basis n 0)) = smul n (c + d) (basis n 0) := by
  cd_linear

-- Koordinaten eines Oktonions an festen Stellen
example {F : Type} (p : CD F 3) : koord 3 p 0 = p.1.1.1 := rfl
example {F : Type} (p : CD F 3) : koord 3 p 1 = p.1.1.2 := rfl
example {F : Type} (p : CD F 3) : koord 3 p 3 = p.1.2.2 := rfl
example {F : Type} (p : CD F 3) : koord 3 p 7 = p.2.2.2 := rfl
example {F : Type} (p : CD F 3) (b : Nat) : koord 3 p (8*b+1) = p.1.1.2 := by
  rw [koord_congr 3 p (8*b+1) 1 (fun m hm => by
    have : (8*b+1) % 2^3 = 1 % 2^3 := by omega
    have h1 := Nat.testBit_mod_two_pow (8*b+1) 3 m
    have h2 := Nat.testBit_mod_two_pow 1 3 m
    simp only [hm, decide_true, Bool.true_and] at h1 h2
    rw [← h1, ← h2, this])]
  rfl
end Test

end QSFormal.Kopienturm
