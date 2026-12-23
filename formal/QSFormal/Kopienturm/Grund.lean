import QSFormal.Kopienturm

/-!
# H639: Die Zählung der Kopien im Cayley–Dickson-Turm für alle Stufen n ≥ 4 — Grundbegriffe

Definitionen, dazu fertige Hilfssätze ohne eigenen Inhalt: die Rechenregeln der komplexen
Zahlen `Cx` (gelten per `rfl`), `gesetzeR_von_ring` (jeder kommutative Ring erfüllt die Gesetze,
die die Induktionen in `QSFormal.Kopienturm` brauchen), die Koordinaten `koord` mit der Taktik
`cd_linear` und `conj_imag`. Die Zielaussagen stehen in
`Struktur`, `Vorzeichen`, `Algebra`, `Chi`, `Komponenten`, `Tupel`, `Zaehlsatz`, `Typ`, `Koerper`
und `Gesamt`.
Festgelegt vorab in `notes/research/kopien_turm_lean_h639/Vorab_H639_Kopien_Turm_Lean.md`.

Bezeichnungen wie in `QSFormal.Kopienturm`: Stufe `n = k + 3`, `m = 2^k` Blöcke; ab hier
zusätzlich `k = j + 1`, also `n = j + 4` und `R = 2^j`. Nur Lean-Kern, kein Mathlib.
-/

namespace QSFormal.Kopienturm

section Grund
variable {α : Type}

/-- Der Nullvektor der Stufe `n`. -/
def null [OfNat α 0] : (n : Nat) → CD α n
  | 0 => (0 : α)
  | n+1 => (null n, null n)

/-- Skalarprodukt `⟨x, y⟩ = Σ x_c y_c`; `dot n x x` ist die Summe der Koordinatenquadrate. -/
def dot [Add α] [Mul α] : (n : Nat) → CD α n → CD α n → α
  | 0, x, y => HMul.hMul (α := α) (β := α) (γ := α) x y
  | n+1, x, y => dot n x.1 y.1 + dot n x.2 y.2

/-- Summe aller Koordinaten. -/
def summe [Add α] : (n : Nat) → CD α n → α
  | 0, x => x
  | n+1, x => summe n x.1 + summe n x.2

/-- Zahl der gesetzten Bits von `a` unter den Stellen `0, …, k − 1`. -/
def bits (k a : Nat) : Nat := (List.range k).countP (fun i => a.testBit i)

/-- Binomialkoeffizient, über die Pascal-Regel erklärt. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, r+1 => binom n r + binom n (r+1)

/-- Komponentenweise Anwendung einer Abbildung. -/
def komp {β γ : Type} (f : β → γ) : (j : Nat) → CD β j → CD γ j
  | 0, z => f z
  | j+1, z => (komp f j z.1, komp f j z.2)

/-- Komponentenweise Anwendung einer zweistelligen Abbildung. -/
def komp2 {β γ δ : Type} (f : β → γ → δ) : (j : Nat) → CD β j → CD γ j → CD δ j
  | 0, z, w => f z w
  | j+1, z, w => (komp2 f j z.1 w.1, komp2 f j z.2 w.2)

/-- Eine Bedingung gilt in jeder Komponente. -/
def Alle {β : Type} (P : β → Prop) : (j : Nat) → CD β j → Prop
  | 0, z => P z
  | j+1, z => Alle P j z.1 ∧ Alle P j z.2

/-- Produkt der multikomplexen Zahlen `ℂ_k = ℂ_{k−1}[i_k]` mit `i_k² = −1`:
`(x + x′ i_k)(y + y′ i_k) = (x y − x′ y′) + (x y′ + x′ y) i_k`. Das Paar `(x, x′)` steht für
`x + x′ i_k`; der Basisvektor `f_a` ist das Produkt der `i_l` über die gesetzten Bits von `a`. -/
def mcMul [Add α] [Sub α] [Mul α] : (k : Nat) → CD α k → CD α k → CD α k
  | 0, x, y => HMul.hMul (α := α) (β := α) (γ := α) x y
  | k+1, x, y =>
    (sub k (mcMul k x.1 y.1) (mcMul k x.2 y.2), add k (mcMul k x.1 y.2) (mcMul k x.2 y.1))

/-- Die Gesamtkonjugation `†`: kehrt das Vorzeichen jeder Einheit `i_1, …, i_k` um. -/
def dagger [Neg α] : (k : Nat) → CD α k → CD α k
  | 0, x => x
  | k+1, x => (dagger k x.1, neg k (dagger k x.2))

/-- Realteil eines Oktonions: die Koordinate von `e₀`. -/
def reO (x : CD α 3) : α := x.1.1.1

/-- Imaginärteil eines Oktonions: die Koordinate von `e₀` durch 0 ersetzt. -/
def imO [OfNat α 0] (x : CD α 3) : CD α 3 :=
  ((((0 : α), x.1.1.2), x.1.2), x.2)

/-- Das reelle Oktonion `c · e₀`. -/
def reellO [OfNat α 0] (c : α) : CD α 3 :=
  (((c, (0 : α)), ((0 : α), (0 : α))), (((0 : α), (0 : α)), ((0 : α), (0 : α))))

/-- Das Element `a · 1 + p ⊗ v` der Stufe `k + 3`. -/
def el [Add α] [Mul α] [OfNat α 0] [OfNat α 1] (k : Nat) (v : CD α k) (a : α) (p : CD α 3) :
    CD α (k+3) :=
  add (k+3) (smul (k+3) a (basis (k+3) 0)) (tensor k p v)

/-- `x` liegt in `O_v = F · 1 ⊕ Im 𝕆 ⊗ v`. -/
def InO [Add α] [Mul α] [OfNat α 0] [OfNat α 1] (k : Nat) (v : CD α k) (x : CD α (k+3)) : Prop :=
  ∃ (a : α) (p : CD α 3), reO p = (0 : α) ∧ x = el k v a p

/-- Die Abbildung `𝕆 → O_u`, `x ↦ Re(x) · 1 + Im(x) ⊗ u`. -/
def einb [Add α] [Mul α] [OfNat α 0] [OfNat α 1] (k : Nat) (u : CD α k) (x : CD α 3) :
    CD α (k+3) :=
  el k u (reO x) (imO x)

end Grund

/-- P1 (a) für jede Stufe: wie `StrukturA`, aber mit `bits k` statt der auf acht Stellen
beschränkten Zählung `popcount`. -/
abbrev StrukturAk (k a b i j : Nat) : Prop :=
  mul (k+3) (ef k i a) (ef k j b)
    = smul (k+3) ((-1 : Int) ^ bits k (a ||| b))
        (tensor k (mul 3 (e 3 i) (e 3 j)) (e k (a ^^^ b)))

/-! ## Komplexe Zahlen über dem Koeffiziententyp -/

/-- Komplexe Zahl `re + i · im`. -/
@[ext] structure Cx (F : Type) where
  re : F
  im : F
  deriving DecidableEq

namespace Cx
variable {F : Type}

instance [Add F] : Add (Cx F) := ⟨fun z w => ⟨z.re + w.re, z.im + w.im⟩⟩
instance [Sub F] : Sub (Cx F) := ⟨fun z w => ⟨z.re - w.re, z.im - w.im⟩⟩
instance [Neg F] : Neg (Cx F) := ⟨fun z => ⟨-z.re, -z.im⟩⟩
/-- Das gewöhnliche Produkt komplexer Zahlen. -/
instance [Add F] [Sub F] [Mul F] : Mul (Cx F) :=
  ⟨fun z w => ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩⟩

/-- Komplexe Konjugation. -/
def quer [Neg F] (z : Cx F) : Cx F := ⟨z.re, -z.im⟩
/-- Multiplikation mit `i`. -/
def malI [Neg F] (z : Cx F) : Cx F := ⟨-z.im, z.re⟩
/-- Multiplikation mit `−i`. -/
def malNegI [Neg F] (z : Cx F) : Cx F := ⟨z.im, -z.re⟩
/-- Multiplikation mit einem Skalar aus `F`. -/
def skal [Mul F] (c : F) (z : Cx F) : Cx F := ⟨c * z.re, c * z.im⟩
/-- Betragsquadrat `|z|²`. -/
def betragQ [Add F] [Mul F] (z : Cx F) : F := z.re * z.re + z.im * z.im
/-- Das verdrehte Produkt der Komponenten: `(z, w) ↦ conj(z w)`. -/
def tw [Add F] [Sub F] [Neg F] [Mul F] (z w : Cx F) : Cx F := quer (z * w)

/-! Rechenregeln, alle per `rfl`. -/
@[simp] theorem add_re [Add F] (z w : Cx F) : (z + w).re = z.re + w.re := rfl
@[simp] theorem add_im [Add F] (z w : Cx F) : (z + w).im = z.im + w.im := rfl
@[simp] theorem sub_re [Sub F] (z w : Cx F) : (z - w).re = z.re - w.re := rfl
@[simp] theorem sub_im [Sub F] (z w : Cx F) : (z - w).im = z.im - w.im := rfl
@[simp] theorem neg_re [Neg F] (z : Cx F) : (-z).re = -z.re := rfl
@[simp] theorem neg_im [Neg F] (z : Cx F) : (-z).im = -z.im := rfl
@[simp] theorem mul_re [Add F] [Sub F] [Mul F] (z w : Cx F) :
    (z * w).re = z.re * w.re - z.im * w.im := rfl
@[simp] theorem mul_im [Add F] [Sub F] [Mul F] (z w : Cx F) :
    (z * w).im = z.re * w.im + z.im * w.re := rfl

end Cx

section Chi
variable {F : Type}

/-- `χ`: alle `R = 2^j` Komponenten `χ_σ` auf einmal, Stufe `n = j + 4`.
Stufe 4: `χ(v₀, v₁) = v₀ + i v₁`. Verdopplung `(v, v′) = v + i_neu v′`: in der ersten Hälfte
geht `i_neu ↦ +i`, also `χ(v) + i χ(v′)`, in der zweiten `i_neu ↦ −i`, also `χ(v) − i χ(v′)`. -/
def chi [Add F] [Sub F] [Neg F] : (j : Nat) → CD F (j+1) → CD (Cx F) j
  | 0, v => (⟨v.1, v.2⟩ : Cx F)
  | j+1, v =>
    (add j (chi j v.1) (komp Cx.malI j (chi j v.2)),
     sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))

/-- Die Umkehrung von `χ`, mit `h = 1/2`:
`χ(v) = (z₊ + z₋)/2`, `χ(v′) = −i (z₊ − z₋)/2`. -/
def chiInv [Add F] [Sub F] [Neg F] [Mul F] (h : F) : (j : Nat) → CD (Cx F) j → CD F (j+1)
  | 0, z => ((z : Cx F).re, (z : Cx F).im)
  | j+1, z =>
    (chiInv h j (komp (Cx.skal h) j (add j z.1 z.2)),
     chiInv h j (komp (Cx.skal h) j (komp Cx.malNegI j (sub j z.1 z.2))))

end Chi

/-! ## Tupel über den vier zugelassenen Werten -/

/-- Die vier zugelassenen Werte einer Komponente: `0, 1, ω, ω̄` (jeweils mal `μ`). -/
inductive T4 where
  | null | eins | om | omq
  deriving DecidableEq

section Tupel
variable {F : Type}

/-- Wert des Zeichens: `μ · t` mit `ω = −1/2 + (√3/2) i`; dabei `h = 1/2` und `w = √3`. -/
def wert [Neg F] [Mul F] [OfNat F 0] (h w μ : F) : T4 → Cx F
  | .null => ⟨0, 0⟩
  | .eins => ⟨μ, 0⟩
  | .om => ⟨-(h * μ), h * w * μ⟩
  | .omq => ⟨-(h * μ), -(h * w * μ)⟩

/-- Die Verknüpfung `(s, t) ↦ conj(s t)` auf den vier Zeichen `0, 1, ω, ω̄`. Auf `1, ω, ω̄`
ist das `ω^a ⋆ ω^b = ω^(−(a+b))`. -/
def stern : T4 → T4 → T4
  | .null, _ => .null
  | _, .null => .null
  | .eins, .eins => .eins
  | .eins, .om => .omq
  | .eins, .omq => .om
  | .om, .eins => .omq
  | .om, .om => .om
  | .om, .omq => .eins
  | .omq, .eins => .om
  | .omq, .om => .eins
  | .omq, .omq => .omq

/-- Gewicht eines Zeichens: 0 für die Null, sonst 1. -/
def gewicht : T4 → Nat
  | .null => 0
  | _ => 1

/-- `r`: die Zahl der Komponenten ≠ 0 eines Tupels. -/
def anzahlNN : (j : Nat) → CD T4 j → Nat
  | 0, t => gewicht t
  | j+1, t => anzahlNN j t.1 + anzahlNN j t.2

/-- Das Nulltupel. -/
def nullT : (j : Nat) → CD T4 j
  | 0 => T4.null
  | j+1 => (nullT j, nullT j)

/-- Alle Tupel der Länge `R = 2^j` über den vier Zeichen. -/
def alle : (j : Nat) → List (CD T4 j)
  | 0 => [T4.null, T4.eins, T4.om, T4.omq]
  | j+1 => (alle j).flatMap (fun a => (alle j).map (fun b => (a, b)))

/-- Alle Tupel ohne Null-Komponente. -/
def alleNN : (j : Nat) → List (CD T4 j)
  | 0 => [T4.eins, T4.om, T4.omq]
  | j+1 => (alleNN j).flatMap (fun a => (alleNN j).map (fun b => (a, b)))

/-- Die Lösung zum Tupel `t`: `χ⁻¹` der Werte. -/
def loesung [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] (h w μ : F) (j : Nat) (t : CD T4 j) :
    CD F (j+1) :=
  chiInv h j (komp (wert h w μ) j t)

/-- Die Liste der Lösungen `u ≠ 0` von `M(u, u) = μ u`: je eine zu jedem Tupel außer dem
Nulltupel. -/
def loesungen [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] (h w μ : F) (j : Nat) :
    List (CD F (j+1)) :=
  ((alle j).erase (nullT j)).map (loesung h w μ j)

/-- Die Lösungen zu den Tupeln ohne Null-Komponente (`r = R`). -/
def oktonionische [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] (h w μ : F) (j : Nat) :
    List (CD F (j+1)) :=
  (alleNN j).map (loesung h w μ j)

end Tupel

open Lean Grind in
/-- Jeder kommutative Ring erfüllt die Gesetze `GesetzeR`, mit denen die Induktionen in
`QSFormal.Kopienturm` (etwa `struktur`, `quadrat`, `tensor_add`, `smul_mul`) geführt sind. -/
theorem gesetzeR_von_ring {F : Type} [CommRing F] : GesetzeR F where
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

section Koordinaten
variable {α : Type}

/-! ## Koordinaten (fertige Hilfssätze, kein eigener Inhalt) -/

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

theorem koord_null [OfNat α 0] : ∀ (n : Nat) (i : Nat), koord n (null (α := α) n) i = 0
  | 0, _ => rfl
  | n+1, i => by
    simp only [koord, null]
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

/-- Die Koordinate hängt nur vom Index modulo `2^n` ab. -/
theorem koord_mod (n : Nat) (x : CD α n) (i : Nat) : koord n x i = koord n x (i % 2^n) :=
  koord_congr n x i (i % 2^n) (fun m hm => by
    rw [Nat.testBit_mod_two_pow]; simp [hm])

/-- Die Stelle `c` im Block `b` liegt in der Stufe `k + 3`. -/
theorem block_lt (k b c : Nat) (hb : b < 2^k) (hc : c < 8) : 8 * b + c < 2^(k+3) := by
  rw [Nat.pow_add]; omega

/-- Koordinaten von `x ⊗ u` an der Stelle `c < 8` im Block `b`. -/
theorem koord_tensor_block [Mul α] (k : Nat) (x : CD α 3) (u : CD α k) (b c : Nat) (hc : c < 8) :
    koord (k+3) (tensor k x u) (8 * b + c) = koord k u b * koord 3 x c := by
  have e1 : (8 * b + c) / 8 = b := by omega
  have e2 : (8 * b + c) % 2^3 = c := by omega
  rw [koord_tensor, e1, koord_mod 3 x, e2]

/-- Gleichheit in der Stufe `k + 3`, Block für Block. -/
theorem koord_ext_block (k : Nat) (x y : CD α (k+3))
    (h : ∀ b, b < 2^k → ∀ c, c < 8 → koord (k+3) x (8 * b + c) = koord (k+3) y (8 * b + c)) :
    x = y :=
  koord_ext (k+3) x y (fun i hi => by
    have hi' : i < 2^k * 8 := by rw [Nat.pow_add] at hi; exact hi
    have e : 8 * (i / 8) + i % 8 = i := by omega
    have := h (i / 8) (by omega) (i % 8) (by omega)
    rwa [e] at this)

end Koordinaten

/-- Beweist lineare Identitäten in `CD F n` koordinatenweise: Koordinaten nehmen, die Regeln für
`add`, `sub`, `neg`, `smul`, `null`, `tensor` und `basis` anwenden, den Rest erledigt `grind`. -/
macro "cd_linear" : tactic =>
  `(tactic| (apply koord_ext; intro i hi;
             (try (set_option linter.unusedSimpArgs false in
                   simp only [koord_add, koord_sub, koord_neg, koord_smul, koord_null,
                     koord_tensor, koord_basis, hi]));
             grind))

section Symbolisch
-- Für symbolische Beweise in fester Stufe muss `CD F 0` als `F` durchschaubar sein.
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

open Lean Grind in
/-- Ein imaginäres Oktonion wird von der Konjugation umgekehrt. -/
theorem conj_imag {F : Type} [CommRing F] (p : CD F 3) (hp : reO p = 0) :
    conj 3 p = neg 3 p := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  simp only [reO] at hp
  simp only [conj, neg, Prod.mk.injEq]
  grind

end Symbolisch

end QSFormal.Kopienturm
