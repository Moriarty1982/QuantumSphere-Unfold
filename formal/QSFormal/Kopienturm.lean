/-!
# H638: Die Zählung der Kopien im Cayley–Dickson-Turm, untere Stufen n = 4, 5, 6

Umfang wie vorab festgelegt in
`notes/research/kopien_turm_satz_h638/Vorab_H638_Kopien_Turm_Satz.md`, Abschnitt „Lean“.
Der allgemeine Beweis (Induktion über n) steht nicht hier, sondern in der geschriebenen Fassung.

Verdopplung wie in `QSFormal.Sedenion`: `(a, b)(c, d) = (a c − d̄ b, d a + b c̄)`,
`conj (a, b) = (ā, −b)`; Grundring mit trivialer Konjugation. Die Stufe `CD α n` hat die Basis
`e₀, …, e_{2ⁿ−1}`; für `k < 2^(n−1)` ist `e_k = (e_k, 0)` und `e_{k+2^(n−1)} = (0, e_k)`.

Bezeichnungen: `k = n − 3`, `m = 2^k` Blöcke, `R = m/2`, `N = 2R = m`. Ein Element von
`CD α k` dient als Koeffizientenvektor `(U₀, …, U_{m−1})`; `tensor k x U` ist `x ⊗ U` in der
Stufe `n = k + 3`, also `U_a · x` im Block `a` (Koordinaten `8a … 8a+7`).

Inhalt:
* Strukturformel `struktur`, `quadrat`: per Induktion über `k` direkt aus der Verdopplungsregel.
  Die dichten Produkte der Stufen 5 und 6 wären für den Kern zu teuer; die festgelegten
  Aussagen folgen daraus und aus endlichen Prüfungen in der Richtungsstufe und im Oktonion.
  n = 4 wird zusätzlich vollständig direkt nachgerechnet, n = 5, 6 in Stichproben.
* P1: Strukturformel am wirklichen Produkt über `Int`, n = 4, 5, 6, alle `i, j = 1…7`,
  dazu die Bindung an das Richtungsprodukt `dirMul` (= `M_n`).
* P2: Liste der aus den Tupeln erzeugten Richtungen über `ℤ[√3]`: Länge 3, 15, 255,
  Abschluss im wirklichen Produkt, paarweise nicht proportional, Anzahl je Norm.
* P3: Lemma L4 und Vollständigkeit auf der Ebene der Richtungsalgebra über jedem Körper.
* Zusätze: volle Abschlusstafeln, Zeugen der Nicht-Alternativität.

Nur Lean-Kern, kein Import; die endlichen Aussagen entscheidet der Kern (`decide +kernel`).
-/

namespace QSFormal.Kopienturm

/-! ## Der Turm über einem beliebigen Koeffiziententyp -/

/-- Stufe `n` des Turms: `2ⁿ` Koeffizienten als verschachtelte Paare. -/
def CD (α : Type) : Nat → Type
  | 0 => α
  | n+1 => CD α n × CD α n

section Ops
variable {α : Type}

def add [Add α] : (n : Nat) → CD α n → CD α n → CD α n
  | 0, x, y => HAdd.hAdd (α := α) (β := α) (γ := α) x y
  | n+1, x, y => (add n x.1 y.1, add n x.2 y.2)

def sub [Sub α] : (n : Nat) → CD α n → CD α n → CD α n
  | 0, x, y => HSub.hSub (α := α) (β := α) (γ := α) x y
  | n+1, x, y => (sub n x.1 y.1, sub n x.2 y.2)

def neg [Neg α] : (n : Nat) → CD α n → CD α n
  | 0, x => Neg.neg (α := α) x
  | n+1, x => (neg n x.1, neg n x.2)

/-- Konjugation: `conj (a, b) = (ā, −b)`, im Grundring trivial. -/
def conj [Neg α] : (n : Nat) → CD α n → CD α n
  | 0, x => x
  | n+1, x => (conj n x.1, neg n x.2)

/-- Cayley–Dickson-Produkt: `(a, b)(c, d) = (a c − d̄ b, d a + b c̄)`. -/
def mul [Add α] [Sub α] [Neg α] [Mul α] : (n : Nat) → CD α n → CD α n → CD α n
  | 0, x, y => HMul.hMul (α := α) (β := α) (γ := α) x y
  | n+1, x, y =>
    (sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2),
     add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))

/-- Skalares Vielfaches, koordinatenweise. -/
def smul [Mul α] : (n : Nat) → α → CD α n → CD α n
  | 0, c, x => HMul.hMul (α := α) (β := α) (γ := α) c x
  | n+1, c, x => (smul n c x.1, smul n c x.2)

/-- Vektor mit den Koordinaten `f 0, …, f (2ⁿ − 1)`. -/
def ofFn : (n : Nat) → (Nat → α) → CD α n
  | 0, f => f 0
  | n+1, f => (ofFn n f, ofFn n (fun c => f (2^n + c)))

/-- Koordinatenliste in der Reihenfolge der Basis. -/
def toList : (n : Nat) → CD α n → List α
  | 0, x => [(x : α)]
  | n+1, x => toList n x.1 ++ toList n x.2

/-- Basisvektor `e_i` der Stufe `n` (für `i < 2ⁿ`). -/
def basis [OfNat α 0] [OfNat α 1] (n i : Nat) : CD α n :=
  ofFn n (fun c => if c = i then 1 else 0)

/-- `x ⊗ U` in Stufe `k + 3`: der Block `a` ist `U_a · x`, `x` ein Oktonion. -/
def tensor [Mul α] : (k : Nat) → CD α 3 → CD α k → CD α (k+3)
  | 0, x, u => smul 3 u x
  | k+1, x, u => (tensor k x u.1, tensor k x u.2)

/-- Kernanteil: Koordinate `8a` jedes Blocks `a`. -/
def core : (k : Nat) → CD α (k+3) → CD α k
  | 0, x => x.1.1.1
  | k+1, x => (core k x.1, core k x.2)

/-- Das Richtungsprodukt `M_n`, `n = k + 3`:
`M((v, v′), (w, w′)) = (M(v,w) − M(w′,v′), −M(w′,v) − M(v′,w))`. -/
def dirMul [Add α] [Sub α] [Neg α] [Mul α] : (k : Nat) → CD α k → CD α k → CD α k
  | 0, x, y => HMul.hMul (α := α) (β := α) (γ := α) x y
  | k+1, x, y =>
    (sub k (dirMul k x.1 y.1) (dirMul k y.2 x.2),
     sub k (neg k (dirMul k y.2 x.1)) (dirMul k x.2 y.1))

/-- Das Kernprodukt `K_n`:
`K((v, v′), (w, w′)) = (K(v,w) + K(w′,v′), K(w′,v) − K(v′,w))`. -/
def kern [Add α] [Sub α] [Neg α] [Mul α] : (k : Nat) → CD α k → CD α k → CD α k
  | 0, x, y => HMul.hMul (α := α) (β := α) (γ := α) x y
  | k+1, x, y =>
    (add k (kern k x.1 y.1) (kern k y.2 x.2), sub k (kern k y.2 x.1) (kern k x.2 y.1))

end Ops

/-- Entscheidbare Gleichheit in jeder Stufe. -/
instance decEqCD {α : Type} [DecidableEq α] : (n : Nat) → DecidableEq (CD α n)
  | 0 => inferInstanceAs (DecidableEq α)
  | n+1 =>
    have := decEqCD (α := α) n
    inferInstanceAs (DecidableEq (CD α n × CD α n))

/-- Anzahl der gesetzten Bits (für Zahlen unter 256). -/
def popcount (a : Nat) : Nat := (List.range 8).countP (fun i => a.testBit i)

/-- Ganzzahliger Basisvektor der Stufe `n`. -/
abbrev e (n i : Nat) : CD Int n := basis n i

/-- `e_i ⊗ f_a` in Stufe `k + 3`. -/
abbrev ef (k i a : Nat) : CD Int (k+3) := tensor k (e 3 i) (e k a)

/-- Die Indizes der sieben imaginären Oktonionen-Einheiten. -/
abbrev imag : List Nat := [1, 2, 3, 4, 5, 6, 7]

/-! ## Kontrollen der Konventionen -/

theorem e1_mul_e2 : mul 3 (e 3 1) (e 3 2) = e 3 3 := by decide +kernel

/-- `e_i ⊗ f_a` ist der Basisvektor `e_{8a+i}`, Stufen 4, 5, 6. -/
theorem ef_basis_4 : ∀ a ∈ List.range 2, ∀ i ∈ List.range 8, ef 1 i a = e 4 (8*a+i) := by
  decide +kernel
theorem ef_basis_5 : ∀ a ∈ List.range 4, ∀ i ∈ List.range 8, ef 2 i a = e 5 (8*a+i) := by
  decide +kernel
theorem ef_basis_6 : ∀ a ∈ List.range 8, ∀ i ∈ List.range 8, ef 3 i a = e 6 (8*a+i) := by
  decide +kernel

/-- Rekursion `dirMul` gegen die geschlossene Form `(−1)^|a ∨ b| f_{a ⊕ b}`, Stufen 4, 5, 6. -/
theorem dirMul_basis_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2,
    dirMul 1 (e 1 a) (e 1 b) = smul 1 ((-1 : Int) ^ popcount (a ||| b)) (e 1 (a ^^^ b)) := by
  decide +kernel
theorem dirMul_basis_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4,
    dirMul 2 (e 2 a) (e 2 b) = smul 2 ((-1 : Int) ^ popcount (a ||| b)) (e 2 (a ^^^ b)) := by
  decide +kernel
theorem dirMul_basis_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    dirMul 3 (e 3 a) (e 3 b) = smul 3 ((-1 : Int) ^ popcount (a ||| b)) (e 3 (a ^^^ b)) := by
  decide +kernel

/-! ## Die Strukturformel, für jede Stufe aus der Verdopplung abgeleitet

Die folgenden Sätze sind reine Folgerungen der Verdopplungsregel (Induktion über `k`). Sie
dienen dazu, die festgelegten Stufen n = 4, 5, 6 ohne die großen dichten Produkte zu prüfen. -/

/-- Die wenigen Ringgesetze des Koeffiziententyps, die die Induktion braucht. -/
class Gesetze (α : Type) [Add α] [Sub α] [Neg α] [Mul α] [OfNat α 1] : Prop where
  mm : ∀ u a w b : α, (u * a) * (w * b) = (u * w) * (a * b)
  madd : ∀ c a b : α, c * (a + b) = c * a + c * b
  msub : ∀ c a b : α, c * (a - b) = c * a - c * b
  mneg : ∀ c a : α, c * (-a) = -(c * a)
  mcomm : ∀ c d a : α, c * (d * a) = d * (c * a)
  one_m : ∀ a : α, (1 : α) * a = a
  neg_one_m : ∀ a : α, (-1 : α) * a = -a
  m_one : ∀ a : α, a * 1 = a
  neg_neg : ∀ a : α, -(-a) = a
  sub_def : ∀ a b : α, a - b = a + -b

section Allgemein
set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false
variable {α : Type} [Add α] [Sub α] [Neg α] [Mul α] [OfNat α 0] [OfNat α 1] [Gesetze α]

theorem smul_add' (c : α) : ∀ (n : Nat) (x y : CD α n),
    smul n c (add n x y) = add n (smul n c x) (smul n c y)
  | 0, x, y => Gesetze.madd (α := α) c x y
  | n+1, x, y => Prod.ext (smul_add' c n x.1 y.1) (smul_add' c n x.2 y.2)

theorem smul_sub' (c : α) : ∀ (n : Nat) (x y : CD α n),
    smul n c (sub n x y) = sub n (smul n c x) (smul n c y)
  | 0, x, y => Gesetze.msub (α := α) c x y
  | n+1, x, y => Prod.ext (smul_sub' c n x.1 y.1) (smul_sub' c n x.2 y.2)

theorem smul_neg' (c : α) : ∀ (n : Nat) (x : CD α n), smul n c (neg n x) = neg n (smul n c x)
  | 0, x => Gesetze.mneg (α := α) c x
  | n+1, x => Prod.ext (smul_neg' c n x.1) (smul_neg' c n x.2)

theorem smul_comm' (c d : α) : ∀ (n : Nat) (x : CD α n),
    smul n c (smul n d x) = smul n d (smul n c x)
  | 0, x => Gesetze.mcomm (α := α) c d x
  | n+1, x => Prod.ext (smul_comm' c d n x.1) (smul_comm' c d n x.2)

theorem neg_neg' : ∀ (n : Nat) (x : CD α n), neg n (neg n x) = x
  | 0, x => Gesetze.neg_neg (α := α) x
  | n+1, x => Prod.ext (neg_neg' n x.1) (neg_neg' n x.2)

theorem sub_eq_add_neg' : ∀ (n : Nat) (x y : CD α n), sub n x y = add n x (neg n y)
  | 0, x, y => Gesetze.sub_def (α := α) x y
  | n+1, x, y => Prod.ext (sub_eq_add_neg' n x.1 y.1) (sub_eq_add_neg' n x.2 y.2)

theorem conj_smul (c : α) : ∀ (n : Nat) (x : CD α n), conj n (smul n c x) = smul n c (conj n x)
  | 0, _ => rfl
  | n+1, x => Prod.ext (conj_smul c n x.1) (smul_neg' c n x.2).symm

theorem gesetz_links (c x y : α) : (c * x) * y = c * (x * y) := by
  have h := Gesetze.mm (α := α) c x 1 y
  rwa [Gesetze.one_m, Gesetze.m_one] at h

theorem gesetz_rechts (c x y : α) : x * (c * y) = c * (x * y) := by
  have h := Gesetze.mm (α := α) 1 x c y
  rwa [Gesetze.one_m, Gesetze.one_m] at h

/-- Skalare gehen durch das Produkt (linker Faktor). -/
theorem smul_mul (c : α) : ∀ (n : Nat) (x y : CD α n), mul n (smul n c x) y = smul n c (mul n x y)
    ∧ mul n x (smul n c y) = smul n c (mul n x y) := by
  intro n
  induction n with
  | zero =>
    intro x y
    constructor
    · exact gesetz_links (α := α) c x y
    · exact gesetz_rechts (α := α) c x y
  | succ n ih =>
    intro x y
    constructor
    · refine Prod.ext ?_ ?_
      · show sub n (mul n (smul n c x.1) y.1) (mul n (conj n y.2) (smul n c x.2))
          = smul n c (sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2))
        rw [(ih _ _).1, (ih _ _).2, smul_sub']
      · show add n (mul n y.2 (smul n c x.1)) (mul n (smul n c x.2) (conj n y.1))
          = smul n c (add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))
        rw [(ih _ _).2, (ih _ _).1, smul_add']
    · refine Prod.ext ?_ ?_
      · show sub n (mul n x.1 (smul n c y.1)) (mul n (conj n (smul n c y.2)) x.2)
          = smul n c (sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2))
        rw [(ih _ _).2, conj_smul, (ih _ _).1, smul_sub']
      · show add n (mul n (smul n c y.2) x.1) (mul n x.2 (conj n (smul n c y.1)))
          = smul n c (add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))
        rw [(ih _ _).1, conj_smul, (ih _ _).2, smul_add']

theorem neg_eq_smul : ∀ (n : Nat) (x : CD α n), neg n x = smul n (-1) x
  | 0, x => (Gesetze.neg_one_m (α := α) x).symm
  | n+1, x => Prod.ext (neg_eq_smul n x.1) (neg_eq_smul n x.2)

theorem neg_mul (n : Nat) (x y : CD α n) : mul n (neg n x) y = neg n (mul n x y) := by
  rw [neg_eq_smul n x, (smul_mul _ n _ _).1, ← neg_eq_smul]

theorem mul_neg (n : Nat) (x y : CD α n) : mul n x (neg n y) = neg n (mul n x y) := by
  rw [neg_eq_smul n y, (smul_mul _ n _ _).2, ← neg_eq_smul]

theorem tensor_sub (x : CD α 3) : ∀ (k : Nat) (u v : CD α k),
    (∀ a b : α, ∀ z : CD α 3, smul 3 (a - b) z = sub 3 (smul 3 a z) (smul 3 b z)) →
    tensor k x (sub k u v) = sub (k+3) (tensor k x u) (tensor k x v)
  | 0, u, v, h => h u v x
  | k+1, u, v, h => Prod.ext (tensor_sub x k u.1 v.1 h) (tensor_sub x k u.2 v.2 h)

theorem tensor_neg (x : CD α 3) : ∀ (k : Nat) (u : CD α k),
    (∀ a : α, ∀ z : CD α 3, smul 3 (-a) z = neg 3 (smul 3 a z)) →
    tensor k x (neg k u) = neg (k+3) (tensor k x u)
  | 0, u, h => h u x
  | k+1, u, h => Prod.ext (tensor_neg x k u.1 h) (tensor_neg x k u.2 h)

theorem neg_tensor (x : CD α 3) : ∀ (k : Nat) (u : CD α k),
    tensor k (neg 3 x) u = neg (k+3) (tensor k x u)
  | 0, u => smul_neg' (α := α) u 3 x
  | k+1, u => Prod.ext (neg_tensor x k u.1) (neg_tensor x k u.2)

theorem smul_tensor (c : α) (x : CD α 3) : ∀ (k : Nat) (u : CD α k),
    (∀ a : α, ∀ z : CD α 3, smul 3 (c * a) z = smul 3 c (smul 3 a z)) →
    smul (k+3) c (tensor k x u) = tensor k x (smul k c u)
  | 0, u, h => (h u x).symm
  | k+1, u, h => Prod.ext (smul_tensor c x k u.1 h) (smul_tensor c x k u.2 h)

/-- Für rein imaginäres `x` ist `conj (x ⊗ u) = −(x ⊗ u)` in jeder Stufe. -/
theorem conj_tensor (x : CD α 3) (hx : conj 3 x = neg 3 x) : ∀ (k : Nat) (u : CD α k),
    conj (k+3) (tensor k x u) = neg (k+3) (tensor k x u)
  | 0, u => (conj_smul (α := α) u 3 x).trans
      ((congrArg (smul (α := α) 3 u) hx).trans (smul_neg' (α := α) u 3 x))
  | k+1, u => Prod.ext (conj_tensor x hx k u.1) rfl

end Allgemein

/-- Zusätzliche Gesetze für die Linearität von `x ⊗ u` in `u`. -/
class GesetzeR (α : Type) [Add α] [Sub α] [Neg α] [Mul α] [OfNat α 1] : Prop
    extends Gesetze α where
  sub_m : ∀ a b c : α, (a - b) * c = a * c - b * c
  neg_m : ∀ a c : α, (-a) * c = -(a * c)
  mass : ∀ a b c : α, (a * b) * c = a * (b * c)
  add_m : ∀ a b c : α, (a + b) * c = a * c + b * c

section Allgemein2
set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false
variable {α : Type} [Add α] [Sub α] [Neg α] [Mul α] [OfNat α 0] [OfNat α 1] [GesetzeR α]

theorem sub_smul3 (a b : α) : ∀ (n : Nat) (z : CD α n),
    smul n (a - b) z = sub n (smul n a z) (smul n b z)
  | 0, z => GesetzeR.sub_m (α := α) a b z
  | n+1, z => Prod.ext (sub_smul3 a b n z.1) (sub_smul3 a b n z.2)

theorem neg_smul3 (a : α) : ∀ (n : Nat) (z : CD α n), smul n (-a) z = neg n (smul n a z)
  | 0, z => GesetzeR.neg_m (α := α) a z
  | n+1, z => Prod.ext (neg_smul3 a n z.1) (neg_smul3 a n z.2)

theorem mul_smul3 (a b : α) : ∀ (n : Nat) (z : CD α n), smul n (a * b) z = smul n a (smul n b z)
  | 0, z => GesetzeR.mass (α := α) a b z
  | n+1, z => Prod.ext (mul_smul3 a b n z.1) (mul_smul3 a b n z.2)

theorem add_smul3 (a b : α) : ∀ (n : Nat) (z : CD α n),
    smul n (a + b) z = add n (smul n a z) (smul n b z)
  | 0, z => GesetzeR.add_m (α := α) a b z
  | n+1, z => Prod.ext (add_smul3 a b n z.1) (add_smul3 a b n z.2)

theorem tensor_add (x : CD α 3) : ∀ (k : Nat) (u v : CD α k),
    tensor k x (add k u v) = add (k+3) (tensor k x u) (tensor k x v)
  | 0, u, v => add_smul3 (α := α) u v 3 x
  | k+1, u, v => Prod.ext (tensor_add x k u.1 v.1) (tensor_add x k u.2 v.2)

theorem smul_smul_mul (a b : α) (n : Nat) (s t : CD α n) :
    mul n (smul n a s) (smul n b t) = smul n (a * b) (mul n s t) := by
  rw [(smul_mul _ n _ _).1, (smul_mul _ n _ _).2, ← mul_smul3]

/-- **Strukturformel, verschiedene Einheiten.** Sind `x, y` rein imaginäre Oktonionen mit
`x y = z`, `y x = −z`, so ist in jeder Stufe `(x ⊗ v)(y ⊗ w) = z ⊗ M(v, w)`. -/
theorem struktur (x y z : CD α 3) (hx : conj 3 x = neg 3 x) (hy : conj 3 y = neg 3 y)
    (hxy : mul 3 x y = z) (hyx : mul 3 y x = neg 3 z) :
    ∀ (k : Nat) (v w : CD α k),
      mul (k+3) (tensor k x v) (tensor k y w) = tensor k z (dirMul k v w)
      ∧ mul (k+3) (tensor k y v) (tensor k x w) = tensor k (neg 3 z) (dirMul k v w) := by
  intro k
  induction k with
  | zero =>
    intro v w
    exact ⟨(smul_smul_mul (α := α) v w 3 x y).trans (congrArg _ hxy),
      (smul_smul_mul (α := α) v w 3 y x).trans (congrArg _ hyx)⟩
  | succ k ih =>
    intro v w
    have h1 : ∀ a b : CD α k, mul (k+3) (tensor k x a) (tensor k y b) = tensor k z (dirMul k a b) :=
      fun a b => (ih a b).1
    have h2 : ∀ a b : CD α k,
        mul (k+3) (tensor k y a) (tensor k x b) = tensor k (neg 3 z) (dirMul k a b) :=
      fun a b => (ih a b).2
    have htn : ∀ (t : CD α 3) (u : CD α k), tensor k t (neg k u) = neg (k+3) (tensor k t u) :=
      fun t u => tensor_neg t k u (fun a z => neg_smul3 a 3 z)
    have hta : ∀ (t : CD α 3) (u u' : CD α k),
        tensor k t (add k u u') = add (k+3) (tensor k t u) (tensor k t u') :=
      fun t u u' => tensor_add t k u u'
    constructor
    · refine Prod.ext ?_ ?_
      · show sub (k+3) (mul (k+3) (tensor k x v.1) (tensor k y w.1))
            (mul (k+3) (conj (k+3) (tensor k y w.2)) (tensor k x v.2))
          = tensor k z (sub k (dirMul k v.1 w.1) (dirMul k w.2 v.2))
        simp only [conj_tensor y hy, neg_mul, mul_neg, h1, h2, sub_eq_add_neg', hta, htn,
          neg_tensor, neg_neg']
      · show add (k+3) (mul (k+3) (tensor k y w.2) (tensor k x v.1))
            (mul (k+3) (tensor k x v.2) (conj (k+3) (tensor k y w.1)))
          = tensor k z (sub k (neg k (dirMul k w.2 v.1)) (dirMul k v.2 w.1))
        simp only [conj_tensor y hy, neg_mul, mul_neg, h1, h2, sub_eq_add_neg', hta, htn,
          neg_tensor, neg_neg']
    · refine Prod.ext ?_ ?_
      · show sub (k+3) (mul (k+3) (tensor k y v.1) (tensor k x w.1))
            (mul (k+3) (conj (k+3) (tensor k x w.2)) (tensor k y v.2))
          = tensor k (neg 3 z) (sub k (dirMul k v.1 w.1) (dirMul k w.2 v.2))
        simp only [conj_tensor x hx, neg_mul, mul_neg, h1, h2, sub_eq_add_neg', hta, htn,
          neg_tensor, neg_neg']
      · show add (k+3) (mul (k+3) (tensor k x w.2) (tensor k y v.1))
            (mul (k+3) (tensor k y v.2) (conj (k+3) (tensor k x w.1)))
          = tensor k (neg 3 z) (sub k (neg k (dirMul k w.2 v.1)) (dirMul k v.2 w.1))
        simp only [conj_tensor x hx, neg_mul, mul_neg, h1, h2, sub_eq_add_neg', hta, htn,
          neg_tensor, neg_neg']

/-- **Strukturformel, gleiche Einheit.** Für rein imaginäres `x` mit `x x = −e` ist
`(x ⊗ v)(x ⊗ w) = (−e) ⊗ K(v, w)`. -/
theorem quadrat (x e0 : CD α 3) (hx : conj 3 x = neg 3 x) (hxx : mul 3 x x = neg 3 e0) :
    ∀ (k : Nat) (v w : CD α k),
      mul (k+3) (tensor k x v) (tensor k x w) = tensor k (neg 3 e0) (kern k v w) := by
  intro k
  induction k with
  | zero =>
    intro v w
    exact (smul_smul_mul (α := α) v w 3 x x).trans (congrArg _ hxx)
  | succ k ih =>
    intro v w
    have htn : ∀ (t : CD α 3) (u : CD α k), tensor k t (neg k u) = neg (k+3) (tensor k t u) :=
      fun t u => tensor_neg t k u (fun a z => neg_smul3 a 3 z)
    have hta : ∀ (t : CD α 3) (u u' : CD α k),
        tensor k t (add k u u') = add (k+3) (tensor k t u) (tensor k t u') :=
      fun t u u' => tensor_add t k u u'
    refine Prod.ext ?_ ?_
    · show sub (k+3) (mul (k+3) (tensor k x v.1) (tensor k x w.1))
          (mul (k+3) (conj (k+3) (tensor k x w.2)) (tensor k x v.2))
        = tensor k (neg 3 e0) (add k (kern k v.1 w.1) (kern k w.2 v.2))
      simp only [conj_tensor x hx, neg_mul, mul_neg, ih, sub_eq_add_neg', hta, htn, neg_neg']
    · show add (k+3) (mul (k+3) (tensor k x w.2) (tensor k x v.1))
          (mul (k+3) (tensor k x v.2) (conj (k+3) (tensor k x w.1)))
        = tensor k (neg 3 e0) (sub k (kern k w.2 v.1) (kern k v.2 w.1))
      simp only [conj_tensor x hx, neg_mul, mul_neg, ih, sub_eq_add_neg', hta, htn]

end Allgemein2

instance : GesetzeR Int where
  mm := by intro u a w b; ac_rfl
  madd := Int.mul_add
  msub := Int.mul_sub
  mneg := Int.mul_neg
  mcomm := Int.mul_left_comm
  one_m := Int.one_mul
  neg_one_m := by intro a; omega
  m_one := Int.mul_one
  neg_neg := Int.neg_neg
  sub_def := by intro a b; omega
  sub_m := Int.sub_mul
  neg_m := Int.neg_mul
  mass := Int.mul_assoc
  add_m := Int.add_mul

/-! ## P1: Strukturformel am wirklichen Produkt (über `Int`) -/

/-- P1 (a) für Stufe `k + 3`, Blöcke `a, b`, Einheiten `i, j`. -/
abbrev StrukturA (k a b i j : Nat) : Prop :=
  mul (k+3) (ef k i a) (ef k j b)
    = smul (k+3) ((-1 : Int) ^ popcount (a ||| b))
        (tensor k (mul 3 (e 3 i) (e 3 j)) (e k (a ^^^ b)))

/-- P1 (b): das Quadrat einer imaginären Einheit hängt nicht von der Einheit ab. -/
abbrev StrukturB (k a b i : Nat) : Prop :=
  mul (k+3) (ef k i a) (ef k i b) = mul (k+3) (ef k 1 a) (ef k 1 b)

/-- P1 (c): das Produkt liegt im Kern, ist für `a = b` gleich `−e₀`, sonst schiefsymmetrisch. -/
abbrev StrukturC (k a b : Nat) : Prop :=
  mul (k+3) (ef k 1 a) (ef k 1 b)
      = tensor k (e 3 0) (core k (mul (k+3) (ef k 1 a) (ef k 1 b)))
    ∧ (a = b → mul (k+3) (ef k 1 a) (ef k 1 b) = neg (k+3) (e (k+3) 0))
    ∧ (a ≠ b → mul (k+3) (ef k 1 a) (ef k 1 b)
        = neg (k+3) (mul (k+3) (ef k 1 b) (ef k 1 a)))

/-- Die Oktonionen-Tafel, die in die Strukturformel eingeht: `e_j e_i = −(e_i e_j)`. -/
theorem okt_schief : ∀ i ∈ imag, ∀ j ∈ imag, i ≠ j →
    mul 3 (e 3 j) (e 3 i) = neg 3 (mul 3 (e 3 i) (e 3 j)) := by decide +kernel
theorem okt_conj : ∀ i ∈ imag, conj 3 (e 3 i) = neg 3 (e 3 i) := by decide +kernel
theorem okt_quadrat : ∀ i ∈ imag, mul 3 (e 3 i) (e 3 i) = neg 3 (e 3 0) := by decide +kernel

/-- P1 (a) in jeder Stufe, in der `M_n` auf der Basis die Vorzeichen aus P1 hat. -/
theorem strukturA_von (k a b : Nat)
    (hM : dirMul k (e k a) (e k b) = smul k ((-1 : Int) ^ popcount (a ||| b)) (e k (a ^^^ b))) :
    ∀ i ∈ imag, ∀ j ∈ imag, i ≠ j → StrukturA k a b i j := by
  intro i hi j hj hij
  have h := (struktur (e 3 i) (e 3 j) _ (okt_conj i hi) (okt_conj j hj) rfl
    (okt_schief i hi j hj hij) k (e k a) (e k b)).1
  unfold StrukturA
  show mul (k+3) (tensor k (e 3 i) (e k a)) (tensor k (e 3 j) (e k b)) = _
  rw [h, hM, smul_tensor _ _ k _ (fun a z => mul_smul3 _ a 3 z)]

theorem p1a_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, ∀ i ∈ imag, ∀ j ∈ imag,
    i ≠ j → StrukturA 1 a b i j := fun a ha b hb =>
  strukturA_von 1 a b (dirMul_basis_4 a ha b hb)
theorem p1a_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4, ∀ i ∈ imag, ∀ j ∈ imag,
    i ≠ j → StrukturA 2 a b i j := fun a ha b hb =>
  strukturA_von 2 a b (dirMul_basis_5 a ha b hb)
theorem p1a_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ i ∈ imag, ∀ j ∈ imag,
    i ≠ j → StrukturA 3 a b i j := fun a ha b hb =>
  strukturA_von 3 a b (dirMul_basis_6 a ha b hb)

/-- Das Quadrat in der Form `(−e₀) ⊗ K`, für jede imaginäre Einheit. -/
theorem quadrat_int (k i : Nat) (hi : i ∈ imag) (v w : CD Int k) :
    mul (k+3) (tensor k (e 3 i) v) (tensor k (e 3 i) w) = tensor k (neg 3 (e 3 0)) (kern k v w) :=
  quadrat (e 3 i) (e 3 0) (okt_conj i hi) (okt_quadrat i hi) k v w

theorem p1b (k a b i : Nat) (hi : i ∈ imag) : StrukturB k a b i := by
  unfold StrukturB
  show mul (k+3) (tensor k (e 3 i) (e k a)) (tensor k (e 3 i) (e k b))
    = mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 1) (e k b))
  rw [quadrat_int k i hi, quadrat_int k 1 (by decide)]

theorem p1b_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, ∀ i ∈ imag, StrukturB 1 a b i :=
  fun a _ b _ i hi => p1b 1 a b i hi
theorem p1b_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4, ∀ i ∈ imag, StrukturB 2 a b i :=
  fun a _ b _ i hi => p1b 2 a b i hi
theorem p1b_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, ∀ i ∈ imag, StrukturB 3 a b i :=
  fun a _ b _ i hi => p1b 3 a b i hi

/-- Kernanteil eines Elements `e₀ ⊗ u`. -/
theorem core_tensor : ∀ (k : Nat) (u : CD Int k), core k (tensor k (e 3 0) u) = u
  | 0, u => Int.mul_one u
  | k+1, u => Prod.ext (core_tensor k u.1) (core_tensor k u.2)

/-- P1 (c) aus zwei Aussagen über `K_n` auf der Basis. -/
theorem strukturC_von (k a b : Nat)
    (hdiag : a = b → tensor k (neg 3 (e 3 0)) (kern k (e k a) (e k b)) = neg (k+3) (e (k+3) 0))
    (hskew : a ≠ b → kern k (e k a) (e k b) = neg k (kern k (e k b) (e k a))) :
    StrukturC k a b := by
  have h1 : (1 : Nat) ∈ imag := by decide
  have hn : ∀ u : CD Int k, tensor k (neg 3 (e 3 0)) u = tensor k (e 3 0) (neg k u) := by
    intro u
    rw [neg_tensor, tensor_neg _ k _ (fun a z => neg_smul3 a 3 z)]
  unfold StrukturC
  show mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 1) (e k b))
        = tensor k (e 3 0) (core k (mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 1) (e k b))))
    ∧ (a = b → mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 1) (e k b))
        = neg (k+3) (e (k+3) 0))
    ∧ (a ≠ b → mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 1) (e k b))
        = neg (k+3) (mul (k+3) (tensor k (e 3 1) (e k b)) (tensor k (e 3 1) (e k a))))
  rw [quadrat_int k 1 h1, quadrat_int k 1 h1]
  refine ⟨?_, hdiag, fun h => ?_⟩
  · rw [hn, core_tensor]
  · rw [hskew h, tensor_neg _ k _ (fun a z => neg_smul3 a 3 z)]

/-- `K_n` auf der Basis: `K(f_a, f_a) = f₀`, sonst schiefsymmetrisch. -/
abbrev KernBasis (k a b : Nat) : Prop :=
  (a = b → kern k (e k a) (e k b) = e k 0)
    ∧ (a ≠ b → kern k (e k a) (e k b) = neg k (kern k (e k b) (e k a)))

theorem kern_basis_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2,
    (a = b → kern 1 (e 1 a) (e 1 b) = e 1 0)
    ∧ (a ≠ b → kern 1 (e 1 a) (e 1 b) = neg 1 (kern 1 (e 1 b) (e 1 a))) := by decide +kernel
theorem kern_basis_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4,
    (a = b → kern 2 (e 2 a) (e 2 b) = e 2 0)
    ∧ (a ≠ b → kern 2 (e 2 a) (e 2 b) = neg 2 (kern 2 (e 2 b) (e 2 a))) := by decide +kernel
theorem kern_basis_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    (a = b → kern 3 (e 3 a) (e 3 b) = e 3 0)
    ∧ (a ≠ b → kern 3 (e 3 a) (e 3 b) = neg 3 (kern 3 (e 3 b) (e 3 a))) := by decide +kernel

theorem eins_4 : tensor 1 (neg 3 (e 3 0)) (e 1 0) = neg 4 (e 4 0) := by decide +kernel
theorem eins_5 : tensor 2 (neg 3 (e 3 0)) (e 2 0) = neg 5 (e 5 0) := by decide +kernel
theorem eins_6 : tensor 3 (neg 3 (e 3 0)) (e 3 0) = neg 6 (e 6 0) := by decide +kernel

theorem p1c_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, StrukturC 1 a b := fun a ha b hb =>
  strukturC_von 1 a b (fun h => by rw [(kern_basis_4 a ha b hb).1 h]; exact eins_4)
    (kern_basis_4 a ha b hb).2
theorem p1c_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4, StrukturC 2 a b := fun a ha b hb =>
  strukturC_von 2 a b (fun h => by rw [(kern_basis_5 a ha b hb).1 h]; exact eins_5)
    (kern_basis_5 a ha b hb).2
theorem p1c_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, StrukturC 3 a b := fun a ha b hb =>
  strukturC_von 3 a b (fun h => by rw [(kern_basis_6 a ha b hb).1 h]; exact eins_6)
    (kern_basis_6 a ha b hb).2

/-- Unabhängige Kontrolle ohne die Strukturformel: n = 4, direkte Rechnung aller Produkte. -/
theorem p1a_4_direkt : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, ∀ i ∈ imag, ∀ j ∈ imag,
    i ≠ j → StrukturA 1 a b i j := by decide +kernel
theorem p1c_4_direkt : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, StrukturC 1 a b := by
  decide +kernel

/-- Stichproben ohne die Strukturformel in den Stufen 5 und 6. -/
theorem p1a_5_direkt : StrukturA 2 1 2 2 5 ∧ StrukturA 2 3 3 6 1 := by decide +kernel
theorem p1a_6_direkt : StrukturA 3 3 5 2 5 := by decide +kernel

/-- Bindung des Richtungsprodukts an das wirkliche Produkt:
`(e₁ ⊗ f_a)(e₂ ⊗ f_b) = e₃ ⊗ M_n(f_a, f_b)`. -/
abbrev Bindung (k a b : Nat) : Prop :=
  mul (k+3) (ef k 1 a) (ef k 2 b) = tensor k (e 3 3) (dirMul k (e k a) (e k b))

theorem bindung_alle (k a b : Nat) : Bindung k a b := by
  unfold Bindung
  show mul (k+3) (tensor k (e 3 1) (e k a)) (tensor k (e 3 2) (e k b)) = _
  exact (struktur (e 3 1) (e 3 2) (e 3 3) (okt_conj 1 (by decide)) (okt_conj 2 (by decide))
    e1_mul_e2 (by rw [okt_schief 1 (by decide) 2 (by decide) (by decide), e1_mul_e2]) k _ _).1

theorem p1_dirMul_4 : ∀ a ∈ List.range 2, ∀ b ∈ List.range 2, Bindung 1 a b :=
  fun a _ b _ => bindung_alle 1 a b
theorem p1_dirMul_5 : ∀ a ∈ List.range 4, ∀ b ∈ List.range 4, Bindung 2 a b :=
  fun a _ b _ => bindung_alle 2 a b
theorem p1_dirMul_6 : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, Bindung 3 a b :=
  fun a _ b _ => bindung_alle 3 a b

/-! ## Der Ring `ℤ[√3]` -/

/-- `x + y√3`. -/
structure Z3 where
  (x y : Int)
  deriving DecidableEq

instance : Add Z3 := ⟨fun a b => ⟨a.x + b.x, a.y + b.y⟩⟩
instance : Sub Z3 := ⟨fun a b => ⟨a.x - b.x, a.y - b.y⟩⟩
instance : Neg Z3 := ⟨fun a => ⟨-a.x, -a.y⟩⟩
instance : Mul Z3 := ⟨fun a b => ⟨a.x * b.x + 3 * a.y * b.y, a.x * b.y + a.y * b.x⟩⟩
instance (n : Nat) : OfNat Z3 n := ⟨⟨(n : Int), 0⟩⟩

theorem Z3.ext' (a b : Z3) (h1 : a.x = b.x) (h2 : a.y = b.y) : a = b := by
  cases a; cases b; cases h1; cases h2; rfl

instance : GesetzeR Z3 := by
  refine
    { mm := ?_, madd := ?_, msub := ?_, mneg := ?_, mcomm := ?_, one_m := ?_, neg_one_m := ?_,
      m_one := ?_, neg_neg := ?_, sub_def := ?_, sub_m := ?_, neg_m := ?_, mass := ?_,
      add_m := ?_ }
  all_goals
    intros
    apply Z3.ext' <;>
      simp only [HMul.hMul, Mul.mul, HAdd.hAdd, Add.add, HSub.hSub, Sub.sub, Neg.neg,
        OfNat.ofNat] <;>
      change (_ : Int) = _ <;> grind

/-! ## P2: Die erzeugten Richtungen, Abschluss und Anzahl -/

/-- `X = 2·Re t` für `t = 0, 1, ω, ω̄` (kodiert als 0, 1, 2, 3). -/
def valX : Nat → Z3
  | 1 => ⟨2, 0⟩
  | 2 => ⟨-1, 0⟩
  | 3 => ⟨-1, 0⟩
  | _ => ⟨0, 0⟩

/-- `Y = 2·Im t`. -/
def valY : Nat → Z3
  | 2 => ⟨0, 1⟩
  | 3 => ⟨0, -1⟩
  | _ => ⟨0, 0⟩

/-- `g(|c| mod 4, t)`. -/
def gVal (w t : Nat) : Z3 :=
  match w % 4 with
  | 0 => valX t
  | 1 => valY t
  | 2 => -(valX t)
  | _ => -(valY t)

/-- Koordinate `c` der skalierten Richtung zum Tupel `ts = (t_σ)`. Der Index `s` der Stelle
im Tupel kodiert `σ`: Bit `j−1` von `s` gesetzt heißt `σ_{j+1} = −1`. Daher ist
`s_σ(c) = (−1)^|(c >>> 1) ∧ s|`. -/
def coordU (ts : List Nat) (c : Nat) : Z3 :=
  (List.range ts.length).foldl
    (fun acc s =>
      let v := gVal (popcount c) (ts.getD s 0)
      if popcount ((c >>> 1) &&& s) % 2 = 0 then acc + v else acc - v)
    0

/-- Die skalierte Richtung `U` in Stufe `k + 3`. -/
def richtung (k : Nat) (ts : List Nat) : CD Z3 k := ofFn k (coordU ts)

/-- Alle Tupel der Länge `R` über `T = {0, 1, ω, ω̄}`. -/
def tupel : Nat → List (List Nat)
  | 0 => [[]]
  | R+1 => (tupel R).flatMap (fun l => [0 :: l, 1 :: l, 2 :: l, 3 :: l])

/-- Alle Tupel außer dem Nulltupel. -/
def tupelNN (R : Nat) : List (List Nat) := (tupel R).filter (fun l => l.any (fun t => t != 0))

/-- Die Liste der erzeugten Richtungen, Stufe `k + 3`, `R = 2^(k−1)`. -/
def richtungen (k : Nat) : List (CD Z3 k) := (tupelNN (2^(k-1))).map (richtung k)

theorem anzahl_4 : (richtungen 1).length = 3 := by decide +kernel
theorem anzahl_5 : (richtungen 2).length = 15 := by decide +kernel
theorem anzahl_6 : (richtungen 3).length = 255 := by decide +kernel

/-- Abschluss im wirklichen Produkt: `(e₁ ⊗ U)(e₂ ⊗ U) = N • (e₃ ⊗ U)` mit `N = 2^k`. -/
abbrev Abschluss (k : Nat) (U : CD Z3 k) : Prop :=
  mul (k+3) (tensor k (basis 3 1) U) (tensor k (basis 3 2) U)
    = smul (k+3) (OfNat.ofNat (2^k)) (tensor k (basis 3 3) U)

theorem okt3_tafel : mul 3 (basis 3 1) (basis 3 2) = (basis 3 3 : CD Z3 3)
    ∧ mul 3 (basis 3 2) (basis 3 1) = neg 3 (basis 3 3 : CD Z3 3) := by decide +kernel
theorem okt3_schief : ∀ i ∈ imag, ∀ j ∈ imag, i ≠ j →
    mul 3 (basis 3 j) (basis 3 i) = neg 3 (mul 3 (basis 3 i) (basis 3 j) : CD Z3 3) := by
  decide +kernel
theorem okt3_conj : ∀ i ∈ imag, conj 3 (basis 3 i : CD Z3 3) = neg 3 (basis 3 i) := by
  decide +kernel
theorem okt3_quadrat : ∀ i ∈ imag,
    mul 3 (basis 3 i) (basis 3 i) = neg 3 (basis 3 0 : CD Z3 3) := by decide +kernel

/-- Aus `M_n(U, U) = N • U` folgt die volle Abschlussgleichung für jedes Paar `i ≠ j`. -/
theorem abschluss_paar (k : Nat) (U : CD Z3 k)
    (hU : dirMul k U U = smul k (OfNat.ofNat (2^k)) U) (i j : Nat) (hi : i ∈ imag)
    (hj : j ∈ imag) (hij : i ≠ j) :
    mul (k+3) (tensor k (basis 3 i) U) (tensor k (basis 3 j) U)
      = smul (k+3) (OfNat.ofNat (2^k)) (tensor k (mul 3 (basis 3 i) (basis 3 j)) U) := by
  rw [(struktur _ _ _ (okt3_conj i hi) (okt3_conj j hj) rfl (okt3_schief i hi j hj hij) k U U).1,
    hU, smul_tensor _ _ k _ (fun a z => mul_smul3 _ a 3 z)]

theorem abschluss_von (k : Nat) (U : CD Z3 k)
    (hU : dirMul k U U = smul k (OfNat.ofNat (2^k)) U) : Abschluss k U := by
  unfold Abschluss
  rw [abschluss_paar k U hU 1 2 (by decide) (by decide) (by decide), okt3_tafel.1]

/-- Die Richtungen lösen `M_n(U, U) = N • U`. -/
theorem idempotent_4 : ∀ U ∈ richtungen 1, dirMul 1 U U = smul 1 (OfNat.ofNat (2^1)) U := by
  decide +kernel
theorem idempotent_5 : ∀ U ∈ richtungen 2, dirMul 2 U U = smul 2 (OfNat.ofNat (2^2)) U := by
  decide +kernel
theorem idempotent_6 : ∀ U ∈ richtungen 3, dirMul 3 U U = smul 3 (OfNat.ofNat (2^3)) U := by
  decide +kernel

theorem abschluss_4 : ∀ U ∈ richtungen 1, Abschluss 1 U :=
  fun U h => abschluss_von 1 U (idempotent_4 U h)
theorem abschluss_5 : ∀ U ∈ richtungen 2, Abschluss 2 U :=
  fun U h => abschluss_von 2 U (idempotent_5 U h)
theorem abschluss_6 : ∀ U ∈ richtungen 3, Abschluss 3 U :=
  fun U h => abschluss_von 3 U (idempotent_6 U h)

/-- Stichprobe ohne die Strukturformel: ein dichtes Produkt in Stufe 6. -/
theorem abschluss_6_direkt : Abschluss 3 (richtung 3 [2, 1, 3, 0]) := by decide +kernel

/-- Prüffunktion: es gibt einen 2×2-Minor `U_c V_d ≠ U_d V_c`. -/
def nichtProp (u v : List Z3) : Bool :=
  let l := u.zip v
  l.any (fun p => l.any (fun q => decide (p.1 * q.2 ≠ q.1 * p.2)))

/-- Bedeutung: zwei Vektoren sind nicht proportional. -/
def NichtProportional (k : Nat) (U V : CD Z3 k) : Prop :=
  ∃ p ∈ (toList k U).zip (toList k V), ∃ q ∈ (toList k U).zip (toList k V),
    p.1 * q.2 ≠ q.1 * p.2

def paarweise (l : List (List Z3)) : Bool :=
  match l with
  | [] => true
  | u :: r => r.all (nichtProp u) && paarweise r

theorem paarweise_spec (k : Nat) : ∀ l : List (CD Z3 k),
    paarweise (l.map (toList k)) = true → l.Pairwise (NichtProportional k) := by
  intro l
  induction l with
  | nil => intro _; exact List.Pairwise.nil
  | cons u r ih =>
    intro h
    simp only [List.map_cons, paarweise, Bool.and_eq_true, List.all_eq_true] at h
    refine List.Pairwise.cons ?_ (ih h.2)
    intro v hv
    have := h.1 (toList k v) (List.mem_map_of_mem hv)
    unfold NichtProportional
    simpa only [nichtProp, List.any_eq_true, decide_eq_true_eq] using this

/-- Die 255 Richtungen der Stufe 6 ausgeschrieben. Die Liste ist nur eine Rechenhilfe: der
Satz `werte_6` prüft, dass sie mit den erzeugten Richtungen übereinstimmt. -/
def liste6 : List (List Z3) := [
  [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨2,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨-2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨-2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,0⟩],
  [⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,0⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨5,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨5,0⟩,⟨0,1⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨1,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-5,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,2⟩,⟨4,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,0⟩,⟨4,0⟩,⟨2,0⟩,⟨0,2⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-5,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,0⟩,⟨4,0⟩,⟨2,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,-2⟩,⟨4,0⟩,⟨2,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,2⟩,⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨1,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-5,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,2⟩,⟨4,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,2⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,2⟩],
  [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-4,0⟩,⟨0,2⟩], [⟨-3,0⟩,⟨0,3⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨-3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,3⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨-4,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,3⟩,⟨1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-3⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨-2,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨-5,0⟩,⟨-1,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨4,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨2,0⟩,⟨0,0⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨-4,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,3⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,-3⟩,⟨1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-4,0⟩,⟨0,-2⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-3⟩],
  [⟨-3,0⟩,⟨0,-3⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-1,0⟩,⟨0,-1⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,0⟩],
  [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨5,0⟩,⟨0,1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨5,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-5,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,2⟩,⟨4,0⟩,⟨-2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,0⟩,⟨4,0⟩,⟨-2,0⟩,⟨0,2⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-5,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨2,0⟩,⟨0,0⟩,⟨4,0⟩,⟨-2,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,-2⟩,⟨4,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨5,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨5,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨8,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨5,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨5,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨5,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨5,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨6,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨5,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨5,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨6,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨-3,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-5,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,2⟩,⟨4,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,2⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨5,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨5,0⟩,⟨0,1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨2,0⟩,⟨0,2⟩,⟨0,2⟩,⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-4,0⟩,⟨0,2⟩],
  [⟨2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,2⟩], [⟨-1,0⟩,⟨0,3⟩,⟨0,1⟩,⟨3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,3⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨2,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨-4,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,3⟩,⟨3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-3⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,1⟩,⟨1,0⟩,⟨-3,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-5,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨4,0⟩,⟨0,2⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨4,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨5,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨5,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,2⟩,⟨2,0⟩,⟨-4,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,3⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-3⟩,⟨3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨-4,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,-2⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-3⟩],
  [⟨-1,0⟩,⟨0,-3⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-1,0⟩,⟨0,-1⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,-2⟩],
  [⟨-2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-5,0⟩,⟨1,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨4,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨4,0⟩,⟨0,0⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨-4,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,3⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,1⟩,⟨0,-3⟩,⟨-1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,-2⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-3⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-3⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-1⟩], [⟨1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-5,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨4,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨4,0⟩,⟨0,0⟩], [⟨3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨5,0⟩,⟨0,-1⟩],
  [⟨5,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-1⟩], [⟨2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨6,0⟩,⟨0,0⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨-4,0⟩,⟨0,0⟩,⟨2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,3⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,-3⟩,⟨-3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨2,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-3⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-3⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-1⟩], [⟨-2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,-2⟩,⟨-4,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,3⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,-3⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,-2⟩,⟨-4,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,3⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,-3⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨-3,0⟩,⟨0,3⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,3⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨-4,0⟩,⟨0,4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨-4,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-3⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-3⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-4,0⟩,⟨0,2⟩,⟨0,2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨-2,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨-2,0⟩,⟨0,-2⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-3⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,-3⟩,⟨1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨2,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨2,0⟩,⟨0,-2⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,-2⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-3⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-3⟩,⟨3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-1⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,-3⟩,⟨-1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,-3⟩,⟨-3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-4,0⟩,⟨0,2⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨-4,0⟩,⟨0,0⟩,⟨0,-4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-3⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-3⟩], [⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-4⟩],
  [⟨-4,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,1⟩],
  [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-1,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨-2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨2,0⟩,⟨0,2⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-5,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨2,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨4,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨4,0⟩,⟨0,2⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,2⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,3⟩,⟨1,0⟩,⟨1,0⟩,⟨0,1⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,3⟩], [⟨-2,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨-4,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,3⟩,⟨-1,0⟩,⟨0,1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,-3⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,-1⟩,⟨1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,1⟩,⟨1,0⟩,⟨3,0⟩,⟨0,1⟩],
  [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-5,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,2⟩,⟨2,0⟩,⟨4,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨2,0⟩,⟨4,0⟩,⟨0,2⟩], [⟨3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨5,0⟩,⟨0,1⟩],
  [⟨5,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨6,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨6,0⟩,⟨0,2⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨0,2⟩,⟨2,0⟩,⟨2,0⟩,⟨0,2⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,3⟩,⟨3,0⟩,⟨3,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,3⟩], [⟨0,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨-4,0⟩,⟨0,0⟩,⟨2,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,3⟩,⟨-3,0⟩,⟨0,1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-3⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,-1⟩,⟨3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨-2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,2⟩],
  [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨-2,0⟩,⟨0,2⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,3⟩,⟨1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,1⟩],
  [⟨-3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,3⟩], [⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨2,0⟩,⟨0,0⟩,⟨-4,0⟩,⟨2,0⟩,⟨0,2⟩],
  [⟨2,0⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-1,0⟩,⟨0,1⟩,⟨0,3⟩,⟨3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,3⟩], [⟨-3,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,3⟩],
  [⟨-1,0⟩,⟨0,1⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,3⟩], [⟨-4,0⟩,⟨0,2⟩,⟨0,2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩],
  [⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,4⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,3⟩,⟨-1,0⟩,⟨0,-1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,3⟩,⟨-3,0⟩,⟨0,-1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨-4,0⟩,⟨0,0⟩,⟨0,4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨-4,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-2,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨-2,0⟩,⟨0,2⟩,⟨-4,0⟩,⟨-2,0⟩,⟨0,0⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨1,0⟩,⟨0,3⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,-1⟩],
  [⟨-3,0⟩,⟨0,-3⟩,⟨0,-1⟩,⟨1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨1,0⟩,⟨0,1⟩], [⟨0,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨2,0⟩,⟨0,2⟩,⟨-4,0⟩,⟨2,0⟩,⟨0,0⟩],
  [⟨2,0⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩,⟨-6,0⟩,⟨0,0⟩,⟨0,0⟩], [⟨-1,0⟩,⟨0,-1⟩,⟨0,1⟩,⟨3,0⟩,⟨0,3⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-3⟩,⟨0,-1⟩,⟨3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨3,0⟩,⟨0,1⟩], [⟨-3,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-1,0⟩,⟨0,3⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,1⟩],
  [⟨-1,0⟩,⟨0,-1⟩,⟨0,-1⟩,⟨-3,0⟩,⟨0,3⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,1⟩], [⟨-4,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩],
  [⟨-4,0⟩,⟨0,-2⟩,⟨0,-2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,2⟩], [⟨-3,0⟩,⟨0,-3⟩,⟨0,1⟩,⟨-1,0⟩,⟨0,1⟩,⟨-1,0⟩,⟨-1,0⟩,⟨0,-1⟩],
  [⟨-1,0⟩,⟨0,-3⟩,⟨0,1⟩,⟨-3,0⟩,⟨0,1⟩,⟨-3,0⟩,⟨-3,0⟩,⟨0,-1⟩], [⟨-4,0⟩,⟨0,-2⟩,⟨0,2⟩,⟨0,0⟩,⟨0,2⟩,⟨0,0⟩,⟨0,0⟩,⟨0,-2⟩],
  [⟨-4,0⟩,⟨0,-4⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩,⟨0,0⟩]]

theorem werte_6 : (richtungen 3).map (toList 3) = liste6 := by decide +kernel

theorem verschieden_4 : (richtungen 1).Pairwise (NichtProportional 1) :=
  paarweise_spec 1 _ (by decide +kernel)
theorem verschieden_5 : (richtungen 2).Pairwise (NichtProportional 2) :=
  paarweise_spec 2 _ (by decide +kernel)
theorem verschieden_6 : (richtungen 3).Pairwise (NichtProportional 3) :=
  paarweise_spec 3 _ (by rw [werte_6]; decide +kernel)

/-- `Σ_c U_c²`. -/
def normQ (k : Nat) (U : CD Z3 k) : Z3 := (toList k U).foldl (fun acc x => acc + x * x) 0

/-- Zahl der Richtungen mit `Σ U_c² = q`. -/
def zahlNorm (k q : Nat) : Nat :=
  (richtungen k).countP (fun U => decide (normQ k U = OfNat.ofNat q))

/-- Oktonionische Richtungen: `Σ U_c² = N²`. Stufen 4, 5, 6: 3, 9, 81. -/
theorem oktonionisch_4 : zahlNorm 1 4 = 3 := by decide +kernel
theorem oktonionisch_5 : zahlNorm 2 16 = 9 := by decide +kernel
theorem oktonionisch_6 : zahlNorm 3 64 = 81 := by decide +kernel

/-- Volle Aufteilung nach `Σ U_c² = 4 R r`. -/
theorem aufteilung_5 : zahlNorm 2 8 = 6 ∧ zahlNorm 2 16 = 9 := by decide +kernel
theorem aufteilung_6 : zahlNorm 3 16 = 12 ∧ zahlNorm 3 32 = 54
    ∧ zahlNorm 3 48 = 108 ∧ zahlNorm 3 64 = 81 := by decide +kernel

/-! ## P3: Vollständigkeit auf der Ebene der Richtungsalgebra

Die Komponenten `(a_σ, b_σ)` sind Real- und Imaginärteil von `χ_σ(v)` als ausgeschriebene
Linearformen. -/

section Komponenten
variable {α : Type} [Add α] [Sub α] [Neg α] [Mul α]

/-- n = 4: `a = v₀`. -/
def a4 (v : CD α 1) : α := v.1
/-- n = 4: `b = v₁`. -/
def b4 (v : CD α 1) : α := v.2
/-- n = 5: `a_σ = v₀ − σ v₃`. -/
def a5 (s : α) (v : CD α 2) : α :=
  let v0 : α := v.1.1; let v3 : α := v.2.2
  v0 - s * v3
/-- n = 5: `b_σ = v₁ + σ v₂`. -/
def b5 (s : α) (v : CD α 2) : α :=
  let v1 : α := v.1.2; let v2 : α := v.2.1
  v1 + s * v2
/-- n = 6: `a = v₀ − σ₂ v₃ − σ₃ v₅ − σ₂σ₃ v₆`. -/
def a6 (s t : α) (v : CD α 3) : α :=
  let v0 : α := v.1.1.1; let v3 : α := v.1.2.2; let v5 : α := v.2.1.2; let v6 : α := v.2.2.1
  v0 - s * v3 - t * v5 - s * t * v6
/-- n = 6: `b = v₁ + σ₂ v₂ + σ₃ v₄ − σ₂σ₃ v₇`. -/
def b6 (s t : α) (v : CD α 3) : α :=
  let v1 : α := v.1.1.2; let v2 : α := v.1.2.1; let v4 : α := v.2.1.1; let v7 : α := v.2.2.2
  v1 + s * v2 + t * v4 - s * t * v7

end Komponenten

/-- Kontrolle: für jede erzeugte Richtung ist `χ_σ(U) = N t_σ = R (X_σ + i Y_σ)`
(die Liste ist wirklich `χ⁻¹` der Tupel). -/
theorem chi_richtung_4 : ∀ ts ∈ tupelNN 1,
    a4 (richtung 1 ts) = valX (ts.getD 0 0) ∧ b4 (richtung 1 ts) = valY (ts.getD 0 0) := by
  decide +kernel

theorem chi_richtung_5 : ∀ ts ∈ tupelNN 2, ∀ p ∈ [((1 : Z3), 0), (⟨-1, 0⟩, 1)],
    a5 p.1 (richtung 2 ts) = 2 * valX (ts.getD p.2 0)
      ∧ b5 p.1 (richtung 2 ts) = 2 * valY (ts.getD p.2 0) := by
  decide +kernel

theorem chi_richtung_6 : ∀ ts ∈ tupelNN 4,
    ∀ p ∈ [((1 : Z3), (1 : Z3), 0), (⟨-1, 0⟩, 1, 1), (1, ⟨-1, 0⟩, 2), (⟨-1, 0⟩, ⟨-1, 0⟩, 3)],
    a6 p.1 p.2.1 (richtung 3 ts) = 4 * valX (ts.getD p.2.2 0)
      ∧ b6 p.1 p.2.1 (richtung 3 ts) = 4 * valY (ts.getD p.2.2 0) := by
  decide +kernel

open Lean Grind

/-- **L4** (Lemma in der Komponente): `conj(z²) = μ z` mit `z = a + i b`, ausgeschrieben. -/
theorem L4 {F : Type} [Field F] (a b μ : F)
    (h1 : a * a - b * b = μ * a) (h2 : -(2 * a * b) = μ * b) :
    (b = 0 ∧ (a = 0 ∨ a = μ)) ∨ (2 * a = -μ ∧ 4 * (b * b) = 3 * (μ * μ)) := by
  have h3 : b * (μ + 2 * a) = 0 := by grind
  have h4 : b = 0 ∨ μ + 2 * a = 0 := by grind
  rcases h4 with hb | hm
  · have h5 : a * (a - μ) = 0 := by grind
    have h6 : a = 0 ∨ a - μ = 0 := by grind
    refine Or.inl ⟨hb, ?_⟩
    rcases h6 with h | h
    · exact Or.inl h
    · exact Or.inr (by grind)
  · have hμ : μ = -(2 * a) := by grind
    subst hμ
    refine Or.inr ⟨by grind, by grind⟩

/-- Umkehrung von L4, falls `4 ≠ 0`. -/
theorem L4_umkehr {F : Type} [Field F] (a b μ : F) (h4 : (4 : F) ≠ 0)
    (h : (b = 0 ∧ (a = 0 ∨ a = μ)) ∨ (2 * a = -μ ∧ 4 * (b * b) = 3 * (μ * μ))) :
    a * a - b * b = μ * a ∧ -(2 * a * b) = μ * b := by
  rcases h with ⟨hb, ha | ha⟩ | ⟨ha, hb⟩
  · subst hb ha; constructor <;> grind
  · subst hb ha; constructor <;> grind
  · have hμ : μ = -(2 * a) := by grind
    subst hμ
    have h5 : (4 : F) * (a * a - b * b - -(2 * a) * a) = 0 := by grind
    have h6 : a * a - b * b - -(2 * a) * a = 0 := by
      have : (4 : F) = 0 ∨ a * a - b * b - -(2 * a) * a = 0 := by grind
      rcases this with h | h
      · exact absurd h h4
      · exact h
    constructor <;> grind

/-- Die Komponente `(a, b)` hat eine der zugelassenen Formen:
`b = 0` und `a ∈ {0, μ}`, oder `2a = −μ` und `4b² = 3μ²`. -/
def Zulaessig {F : Type} [Field F] (a b μ : F) : Prop :=
  (b = 0 ∧ (a = 0 ∨ a = μ)) ∨ (2 * a = -μ ∧ 4 * (b * b) = 3 * (μ * μ))

section Symbolisch
-- Für die symbolischen Beweise muss `CD F 0` als `F` durchschaubar sein.
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

/-! ### Schlüsselidentität `χ(M(v,w)) = conj(χ(v) χ(w))`, über jedem kommutativen Ring -/

theorem key4 {F : Type} [CommRing F] (v w : CD F 1) :
    a4 (dirMul 1 v w) = a4 v * a4 w - b4 v * b4 w
      ∧ b4 (dirMul 1 v w) = -(a4 v * b4 w + b4 v * a4 w) := by
  obtain ⟨v0, v1⟩ := v
  obtain ⟨w0, w1⟩ := w
  simp only [a4, b4, dirMul, sub, neg]
  constructor <;> grind

theorem key5 {F : Type} [CommRing F] (s : F) (hs : s * s = 1) (v w : CD F 2) :
    a5 s (dirMul 2 v w) = a5 s v * a5 s w - b5 s v * b5 s w
      ∧ b5 s (dirMul 2 v w) = -(a5 s v * b5 s w + b5 s v * a5 s w) := by
  obtain ⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩ := v
  obtain ⟨⟨w0, w1⟩, ⟨w2, w3⟩⟩ := w
  simp only [a5, b5, dirMul, sub, neg]
  constructor <;> grind

theorem key6 {F : Type} [CommRing F] (s t : F) (hs : s * s = 1) (ht : t * t = 1) (v w : CD F 3) :
    a6 s t (dirMul 3 v w) = a6 s t v * a6 s t w - b6 s t v * b6 s t w
      ∧ b6 s t (dirMul 3 v w) = -(a6 s t v * b6 s t w + b6 s t v * a6 s t w) := by
  obtain ⟨⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩, ⟨⟨v4, v5⟩, ⟨v6, v7⟩⟩⟩ := v
  obtain ⟨⟨⟨w0, w1⟩, ⟨w2, w3⟩⟩, ⟨⟨w4, w5⟩, ⟨w6, w7⟩⟩⟩ := w
  simp only [a6, b6, dirMul, sub, neg]
  constructor <;> grind

/-! ### Die Komponenten sind linear -/

theorem smul4 {F : Type} [CommRing F] (μ : F) (v : CD F 1) :
    a4 (smul 1 μ v) = μ * a4 v ∧ b4 (smul 1 μ v) = μ * b4 v := by
  obtain ⟨v0, v1⟩ := v
  simp [a4, b4, smul]

theorem smul5 {F : Type} [CommRing F] (s μ : F) (v : CD F 2) :
    a5 s (smul 2 μ v) = μ * a5 s v ∧ b5 s (smul 2 μ v) = μ * b5 s v := by
  obtain ⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩ := v
  simp only [a5, b5, smul]
  constructor <;> grind

theorem smul6 {F : Type} [CommRing F] (s t μ : F) (v : CD F 3) :
    a6 s t (smul 3 μ v) = μ * a6 s t v ∧ b6 s t (smul 3 μ v) = μ * b6 s t v := by
  obtain ⟨⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩, ⟨⟨v4, v5⟩, ⟨v6, v7⟩⟩⟩ := v
  simp only [a6, b6, smul]
  constructor <;> grind

end Symbolisch

/-! ### Vollständigkeit: aus `M_n(v,v) = μ v` folgt die Form jeder Komponente -/

/-- Zusammenbau: Schlüsselidentität und Linearität führen auf L4. -/
theorem zulaessig_von {F : Type} [Field F] (a b μ A B : F)
    (hA : A = a * a - b * b) (hB : B = -(a * b + b * a))
    (hA' : A = μ * a) (hB' : B = μ * b) : Zulaessig a b μ :=
  L4 a b μ (by grind) (by grind)

theorem p3_n4 {F : Type} [Field F] (v : CD F 1) (μ : F) (h : dirMul 1 v v = smul 1 μ v) :
    Zulaessig (a4 v) (b4 v) μ :=
  zulaessig_von _ _ μ _ _ (key4 v v).1 (key4 v v).2
    ((congrArg a4 h).trans (smul4 μ v).1) ((congrArg b4 h).trans (smul4 μ v).2)

theorem p3_n5 {F : Type} [Field F] (v : CD F 2) (μ : F) (h : dirMul 2 v v = smul 2 μ v) :
    ∀ s : F, s * s = 1 → Zulaessig (a5 s v) (b5 s v) μ := fun s hs =>
  zulaessig_von _ _ μ _ _ (key5 s hs v v).1 (key5 s hs v v).2
    ((congrArg (a5 s) h).trans (smul5 s μ v).1) ((congrArg (b5 s) h).trans (smul5 s μ v).2)

theorem p3_n6 {F : Type} [Field F] (v : CD F 3) (μ : F) (h : dirMul 3 v v = smul 3 μ v) :
    ∀ s t : F, s * s = 1 → t * t = 1 → Zulaessig (a6 s t v) (b6 s t v) μ := fun s t hs ht =>
  zulaessig_von _ _ μ _ _ (key6 s t hs ht v v).1 (key6 s t hs ht v v).2
    ((congrArg (a6 s t) h).trans (smul6 s t μ v).1)
    ((congrArg (b6 s t) h).trans (smul6 s t μ v).2)

/-! ## Zusätze -/

/-- Volle Abschlusstafel einer Richtung: `(e_i ⊗ U)(e_j ⊗ U) = N • ((e_i e_j) ⊗ U)` für `i ≠ j`
und `(e_i ⊗ U)(e_i ⊗ U) = −(Σ U_c²) · 1`. -/
abbrev Tafel (k : Nat) (U : CD Z3 k) : Prop :=
  ∀ i ∈ imag, ∀ j ∈ imag,
    (i ≠ j → mul (k+3) (tensor k (basis 3 i) U) (tensor k (basis 3 j) U)
        = smul (k+3) (OfNat.ofNat (2^k)) (tensor k (mul 3 (basis 3 i) (basis 3 j)) U))
    ∧ (i = j → mul (k+3) (tensor k (basis 3 i) U) (tensor k (basis 3 j) U)
        = neg (k+3) (smul (k+3) (normQ k U) (basis (k+3) 0)))

theorem tafel_von (k : Nat) (U : CD Z3 k)
    (hU : dirMul k U U = smul k (OfNat.ofNat (2^k)) U)
    (hK : tensor k (neg 3 (basis 3 0)) (kern k U U)
      = neg (k+3) (smul (k+3) (normQ k U) (basis (k+3) 0))) : Tafel k U := by
  intro i hi j hj
  refine ⟨fun hij => abschluss_paar k U hU i j hi hj hij, fun hij => ?_⟩
  subst hij
  rw [quadrat _ _ (okt3_conj i hi) (okt3_quadrat i hi), hK]

/-- `K(U, U) = (Σ U_c²) • f₀`, in der Stufe der Richtungen. -/
theorem kern_quadrat_4 : ∀ U ∈ richtungen 1, kern 1 U U = smul 1 (normQ 1 U) (basis 1 0) := by
  decide +kernel
theorem kern_quadrat_5 : ∀ U ∈ richtungen 2, kern 2 U U = smul 2 (normQ 2 U) (basis 2 0) := by
  decide +kernel
theorem kern_quadrat_6 : ∀ U ∈ richtungen 3, kern 3 U U = smul 3 (normQ 3 U) (basis 3 0) := by
  decide +kernel

theorem eins3_4 : tensor 1 (neg 3 (basis 3 0)) (basis 1 0) = neg 4 (basis 4 0 : CD Z3 4) := by
  decide +kernel
theorem eins3_5 : tensor 2 (neg 3 (basis 3 0)) (basis 2 0) = neg 5 (basis 5 0 : CD Z3 5) := by
  decide +kernel
theorem eins3_6 : tensor 3 (neg 3 (basis 3 0)) (basis 3 0) = neg 6 (basis 6 0 : CD Z3 6) := by
  decide +kernel

theorem kern_norm_von (k : Nat) (U : CD Z3 k) (q : Z3)
    (hK : kern k U U = smul k q (basis k 0))
    (h1 : tensor k (neg 3 (basis 3 0)) (basis k 0 : CD Z3 k) = neg (k+3) (basis (k+3) 0)) :
    tensor k (neg 3 (basis 3 0)) (kern k U U) = neg (k+3) (smul (k+3) q (basis (k+3) 0)) := by
  rw [hK, ← smul_tensor q _ k _ (fun a z => mul_smul3 q a 3 z), h1, smul_neg']

theorem tafel_4 : ∀ U ∈ richtungen 1, Tafel 1 U :=
  fun U h => tafel_von 1 U (idempotent_4 U h) (kern_norm_von 1 U _ (kern_quadrat_4 U h) eins3_4)
theorem tafel_5 : ∀ U ∈ richtungen 2, Tafel 2 U :=
  fun U h => tafel_von 2 U (idempotent_5 U h) (kern_norm_von 2 U _ (kern_quadrat_5 U h) eins3_5)
theorem tafel_6 : ∀ U ∈ richtungen 3, Tafel 3 U :=
  fun U h => tafel_von 3 U (idempotent_6 U h) (kern_norm_von 3 U _ (kern_quadrat_6 U h) eins3_6)

/-- Nicht-Alternativität: für `x = e₁ ⊗ U`, `y = e₂ ⊗ U` ist `(x x) y ≠ x (x y)`. -/
abbrev NichtAlternativ (k : Nat) (U : CD Z3 k) : Prop :=
  let x := tensor k (basis 3 1) U
  let y := tensor k (basis 3 2) U
  mul (k+3) (mul (k+3) x x) y ≠ mul (k+3) x (mul (k+3) x y)

/-- n = 5: alle Richtungen mit `r < R` (also `Σ U_c² = 8`) sind nicht alternativ. -/
theorem nicht_alternativ_5 : ∀ U ∈ richtungen 2, normQ 2 U = 8 → NichtAlternativ 2 U := by
  decide +kernel

/-- n = 6: ein Zeuge mit `r = 1`. -/
theorem nicht_alternativ_6 : NichtAlternativ 3 (richtung 3 [1, 0, 0, 0]) := by
  decide +kernel

end QSFormal.Kopienturm
