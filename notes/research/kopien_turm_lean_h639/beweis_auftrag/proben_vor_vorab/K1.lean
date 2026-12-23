import QSFormal.Kopienturm

namespace QSFormal.Kopienturm

def null' {α : Type} [OfNat α 0] : (n : Nat) → CD α n
  | 0 => (0 : α)
  | n+1 => (null' n, null' n)

section Koordinaten
variable {α : Type}

/-- Die Koordinate `i` eines Vektors der Stufe `n` (gemeint für `i < 2^n`). -/
def koord : (n : Nat) → CD α n → Nat → α
  | 0, x, _ => x
  | n+1, x, i => if i < 2^n then koord n x.1 i else koord n x.2 (i - 2^n)

/-- Zwei Vektoren mit gleichen Koordinaten sind gleich. -/
theorem koord_ext : ∀ (n : Nat) (x y : CD α n),
    (∀ i, i < 2^n → koord n x i = koord n y i) → x = y
  | 0, _, _, h => h 0 (by decide)
  | n+1, x, y, h => by
    have h1 : x.1 = y.1 := koord_ext n x.1 y.1 (fun i hi => by
      have := h i (by rw [Nat.pow_succ]; omega)
      simpa only [koord, hi, ite_true] using this)
    have h2 : x.2 = y.2 := koord_ext n x.2 y.2 (fun i hi => by
      have := h (2^n + i) (by rw [Nat.pow_succ]; omega)
      have hn : ¬ (2^n + i < 2^n) := by omega
      simpa only [koord, hn, ite_false, Nat.add_sub_cancel_left] using this)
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
    have : i = 0 := by simpa using hi
    subst this; rfl
  | n+1, f, i, hi => by
    simp only [koord, ofFn]
    split
    · next h => exact koord_ofFn n f i h
    · next h =>
      have h2 : i - 2^n < 2^n := by rw [Nat.pow_succ] at hi; omega
      rw [koord_ofFn n _ _ h2]
      congr 1; omega

theorem koord_basis [OfNat α 0] [OfNat α 1] (n j i : Nat) (hi : i < 2^n) :
    koord n (basis (α := α) n j) i = if i = j then 1 else 0 :=
  koord_ofFn n _ i hi

theorem koord_tensor [Mul α] : ∀ (k : Nat) (x : CD α 3) (u : CD α k) (i : Nat), i < 2^(k+3) →
    koord (k+3) (tensor k x u) i = koord k u (i / 8) * koord 3 x (i % 8)
  | 0, x, u, i, hi => by
    have hi8 : i < 8 := hi
    rw [Nat.mod_eq_of_lt hi8]
    exact koord_smul (α := α) 3 u x i
  | k+1, x, u, i, hi => by
    have h8 : 2^(k+3) = 8 * 2^k := by rw [Nat.pow_add]; omega
    have hi' : i < 2 * (8 * 2^k) := by
      have : 2^(k+1+3) = 2 * 2^(k+3) := by rw [show k+1+3 = (k+3)+1 from rfl, Nat.pow_succ]; omega
      omega
    show (if i < 2^(k+3) then koord (k+3) (tensor k x u.1) i
            else koord (k+3) (tensor k x u.2) (i - 2^(k+3)))
          = (if i / 8 < 2^k then koord k u.1 (i / 8) else koord k u.2 (i / 8 - 2^k))
              * koord 3 x (i % 8)
    by_cases h : i < 2^(k+3)
    · have h2 : i / 8 < 2^k := by omega
      simp only [h, h2, ↓reduceIte]
      exact koord_tensor k x u.1 i h
    · have h2 : ¬ (i / 8 < 2^k) := by omega
      have h3 : i - 2^(k+3) < 2^(k+3) := by omega
      have e1 : (i - 2^(k+3)) / 8 = i / 8 - 2^k := by omega
      have e2 : (i - 2^(k+3)) % 8 = i % 8 := by omega
      simp only [h, h2, ↓reduceIte]
      rw [koord_tensor k x u.2 _ h3, e1, e2]

end Koordinaten

/-- Beweist lineare Identitäten in `CD F n` koordinatenweise: Koordinaten nehmen, die Regeln für
`add`, `sub`, `neg`, `smul` und `null` anwenden, den Rest erledigt `grind`. -/
macro "cd_linear" : tactic =>
  `(tactic| (apply koord_ext; intro i _;
             (try simp only [koord_add, koord_sub, koord_neg, koord_smul, koord_null]); grind))

open Lean Grind in
example {F : Type} [CommRing F] (n : Nat) (a b : CD F n) (s t : F) :
    add n (smul n s a) (sub n (smul n t a) (neg n b)) = add n b (smul n (s + t) a) := by
  cd_linear

open Lean Grind in
example {F : Type} [CommRing F] (n : Nat) (a : CD F n) :
    sub n a a = null' n := by
  cd_linear

def reO' {α : Type} (x : CD α 3) : α := x.1.1.1

section Symbolisch2
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

open Lean Grind in
theorem conj_imag {F : Type} [CommRing F] (p : CD F 3) (hp : reO' p = 0) :
    conj 3 p = neg 3 p := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  simp only [reO'] at hp
  simp only [conj, neg, Prod.mk.injEq]
  grind

end Symbolisch2

open Lean Grind in
theorem gesetzeR_von_ring' {F : Type} [CommRing F] : GesetzeR F where
  mm := by intro u a w b; grind
  madd := by intro c a b; grind
  msub := by intro c a b; grind
  mneg := by intro c a; grind
  mcomm := by intro c d a; grind
  one_m := by intro a; grind
  neg_one_m := by intro a; grind
  m_one := by intro a; grind
  neg_neg := by intro a; grind
  sub_def := by intro a b; grind
  sub_m := by intro a b c; grind
  neg_m := by intro a c; grind
  mass := by intro a b c; grind
  add_m := by intro a b c; grind

section Test
open Lean Grind
attribute [local instance] gesetzeR_von_ring'

example {F : Type} [CommRing F] (c : F) (n : Nat) (x y : CD F n) :
    smul n c (add n x y) = add n (smul n c x) (smul n c y) := smul_add' c n x y

example {F : Type} [CommRing F] (k : Nat) (x : CD F 3) (u v : CD F k) :
    tensor k x (add k u v) = add (k+3) (tensor k x u) (tensor k x v) := by
  cd_linear
end Test

end QSFormal.Kopienturm
