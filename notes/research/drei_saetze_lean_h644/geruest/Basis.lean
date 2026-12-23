import QSFormal.Kopienturm.Typ

/-!
# Drei Sätze über den Cayley–Dickson-Turm: Definitionen (Test H644)

Definitionen für die Zielaussagen zu Morenos Satz (Theoremlet v5-r158.3), zur vollen
Automorphismengruppe (Theoremlet v5-r159.3) und zu den Sorten von Kopien (Theoremlet v5-r157.2).
Die Datei enthält nur Definitionen. Alles steht über einem Körper `F`; die reellen Zahlen werden
durch die Voraussetzungen `Char0 F` und `Formalreell F` ersetzt, `h` steht für `1/2` und `w` für `√3`.
-/

namespace QSFormal.Kopienturm

open Lean Grind

section Definitionen
variable {F : Type}

/-- Die Eins der Stufe `n`. -/
def eins [OfNat F 0] [OfNat F 1] (n : Nat) : CD F n := basis n 0

/-- Der Realteil als Zahl: die Koordinate von `e₀`. -/
def re0 : (n : Nat) → CD F n → F
  | 0, x => x
  | n+1, x => re0 n x.1

/-- Das Paar `(a, b)` als Element der Stufe `n + 1`. -/
def paar (n : Nat) (a b : CD F n) : CD F (n+1) := (a, b)

/-- Das Element `u = (0, 1)` der Stufe `n + 1`. -/
def uu [OfNat F 0] [OfNat F 1] (n : Nat) : CD F (n+1) := (null n, eins n)

/-- `Re x = ⟨x, 1⟩ · 1`. -/
def reT [Mul F] [OfNat F 0] [OfNat F 1] (n : Nat) (x : CD F n) : CD F n :=
  smul n (re0 n x) (eins n)

/-- `Im x = x − Re x`. -/
def imT [Sub F] [Mul F] [OfNat F 0] [OfNat F 1] (n : Nat) (x : CD F n) : CD F n :=
  sub n x (reT n x)

/-- `x` ist rein: `x̄ = −x`. -/
def Rein [Neg F] (n : Nat) (x : CD F n) : Prop := conj n x = neg n x

/-- Der Assoziator `(x, y, z) = (xy)z − x(yz)`. -/
def assoz [Add F] [Sub F] [Neg F] [Mul F] (n : Nat) (x y z : CD F n) : CD F n :=
  sub n (mul n (mul n x y) z) (mul n x (mul n y z))

/-- `a` ist ein alternatives Element: `(aa)y = a(ay)` für alle `y`. -/
def AltEl [Add F] [Sub F] [Neg F] [Mul F] (n : Nat) (a : CD F n) : Prop :=
  ∀ y : CD F n, mul n (mul n a a) y = mul n a (mul n a y)

/-- `a` und `b` sind linear abhängig. -/
def LinAbh [Add F] [Mul F] [OfNat F 0] (n : Nat) (a b : CD F n) : Prop :=
  ∃ c d : F, (c ≠ 0 ∨ d ≠ 0) ∧ add n (smul n c a) (smul n d b) = null n

/-- Ersatz für die Anordnung von `ℝ`: eine Summe von Quadraten ist nur für den Nullvektor null. -/
def Formalreell (F : Type) [Add F] [Mul F] [OfNat F 0] : Prop :=
  ∀ (n : Nat) (x : CD F n), dot n x x = 0 → x = null n

/-- `φ` ist ein Automorphismus der Algebra `A_n` über `F`. -/
structure IstAut [Add F] [Sub F] [Neg F] [Mul F] (n : Nat) (φ : CD F n → CD F n) : Prop where
  additiv : ∀ x y : CD F n, φ (add n x y) = add n (φ x) (φ y)
  homogen : ∀ (c : F) (x : CD F n), φ (smul n c x) = smul n c (φ x)
  multiplikativ : ∀ x y : CD F n, φ (mul n x y) = mul n (φ x) (φ y)
  injektiv : ∀ x y : CD F n, φ x = φ y → x = y
  surjektiv : ∀ y : CD F n, ∃ x : CD F n, φ x = y

/-- Browns `ε` auf `A_{n+1}`: `(a, b) ↦ (a, −b)`. -/
def eps [Neg F] (n : Nat) (x : CD F (n+1)) : CD F (n+1) := (x.1, neg n x.2)

/-- Browns `ψ` auf `A_{n+1}`:
`(a, b) ↦ (Re a − ½ Im a + (√3/2) Im b, Re b − (√3/2) Im a − ½ Im b)`. -/
def psi [Add F] [Sub F] [Mul F] [OfNat F 0] [OfNat F 1] (h w : F) (n : Nat) (x : CD F (n+1)) :
    CD F (n+1) :=
  (add n (sub n (reT n x.1) (smul n h (imT n x.1))) (smul n (h * w) (imT n x.2)),
   sub n (sub n (reT n x.2) (smul n (h * w) (imT n x.1))) (smul n h (imT n x.2)))

/-- Die Hebung `θ ⊕ θ` einer Abbildung von `A_n` auf `A_{n+1}`. -/
def hebe (n : Nat) (θ : CD F n → CD F n) (x : CD F (n+1)) : CD F (n+1) := (θ x.1, θ x.2)

/-- `f` `m`-mal angewandt. -/
def hoch {β : Type} (f : β → β) : Nat → β → β
  | 0, x => x
  | m+1, x => f (hoch f m x)

/-- Ein Element von `S₃` als Daten: `(e, c)` steht für `ε^e ψ^c`. -/
abbrev S3D : Type := Bool × Fin 3

/-- Das Produkt in `S₃`: `(ε^e ψ^c)(ε^e' ψ^c') = ε^(e xor e') ψ^(±c + c')`. -/
def s3Mul (s t : S3D) : S3D :=
  (xor s.1 t.1, if t.1 then (3 - s.2 + t.2 : Fin 3) else s.2 + t.2)

/-- `ε^e ψ^c` auf `A_{n+1}`. -/
def s3Wirk [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] [OfNat F 1] (h w : F) (n : Nat)
    (s : S3D) (x : CD F (n+1)) : CD F (n+1) :=
  hoch (eps n) s.1.toNat (hoch (psi h w n) s.2.val x)

/-- Die Hebung `ε_t^{(n)}` von `ε_t` (auf `A_t`, `t ≥ 1`) auf die Stufe `n ≥ t`. -/
def epsAuf [Neg F] (t : Nat) : (n : Nat) → CD F n → CD F n
  | 0, x => x
  | n+1, x => if n + 1 = t then eps n x else hebe n (epsAuf t n) x

/-- Die Hebung `ψ_t^{(n)}` von `ψ_t` (auf `A_t`, `t ≥ 1`) auf die Stufe `n ≥ t`. -/
def psiAuf [Add F] [Sub F] [Mul F] [OfNat F 0] [OfNat F 1] (h w : F) (t : Nat) :
    (n : Nat) → CD F n → CD F n
  | 0, x => x
  | n+1, x => if n + 1 = t then psi h w n x else hebe n (psiAuf h w t n) x

/-- Die Hebung `g^{(k+3)}` einer Abbildung `g` der Oktonionen auf die Stufe `k + 3`. -/
def hebeAuf (g : CD F 3 → CD F 3) : (k : Nat) → CD F (k+3) → CD F (k+3)
  | 0, x => g x
  | k+1, x => hebe (k+3) (hebeAuf g k) x

/-- Ein Element von `Σ_{k+3}` als Daten: die Liste der `(e_i, c_i)`; der Eintrag `i` gehört zur
Stufe `t = i + 4`. -/
abbrev SigD : Type := List S3D

/-- Die Wirkung von `l ∈ Σ_n` auf `A_n`: das Produkt der `ε_t^e ψ_t^c` über `t = i + 4`,
der erste Eintrag der Liste wirkt zuletzt. -/
def sigAb [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] [OfNat F 1] (h w : F) (n : Nat) :
    Nat → SigD → CD F n → CD F n
  | _, [], x => x
  | i, s :: l, x =>
    hoch (epsAuf (i+4) n) s.1.toNat (hoch (psiAuf h w (i+4) n) s.2.val (sigAb h w n (i+1) l x))

/-- Die Wirkung von `l ∈ Σ_n` auf `A_n`. -/
def sigWirk [Add F] [Sub F] [Neg F] [Mul F] [OfNat F 0] [OfNat F 1] (h w : F) (n : Nat)
    (l : SigD) (x : CD F n) : CD F n := sigAb h w n 0 l x

/-- Alle Listen der Länge `k` über `S₃`: die `6^k` Elemente von `Σ_{k+3}` als Daten. -/
def alleSig : Nat → List SigD
  | 0 => [[]]
  | k+1 => (alleSig k).flatMap (fun l =>
      [(false, 0), (false, 1), (false, 2), (true, 0), (true, 1), (true, 2)].map (fun s => s :: l))

end Definitionen

/-! ## Die Wirkung auf den Tupeln -/

/-- Multiplikation mit `ω̄`. -/
def T4.malOmq : T4 → T4
  | .null => .null | .eins => .omq | .om => .eins | .omq => .om

/-- Multiplikation mit `ω`. -/
def T4.malOm : T4 → T4
  | .null => .null | .eins => .om | .om => .omq | .omq => .eins

/-- Komplexe Konjugation. -/
def T4.quer : T4 → T4
  | .null => .null | .eins => .eins | .om => .omq | .omq => .om

/-- Die Wirkung von `ε_{i+4}` auf den Tupeln der Länge `2^j` (`i ≤ j`):
`i = 0`: `z_σ ↦ conj(z_{−σ})`; `i ≥ 1`: `z_σ ↦ z_{τσ}` mit dem Vorzeichenwechsel der Stelle `i`. -/
def tEps : (j : Nat) → Nat → CD T4 j → CD T4 j
  | 0, _, z => T4.quer z
  | j+1, i, z =>
    if i = j + 1 then (z.2, z.1)
    else if i = 0 then (tEps j 0 z.2, tEps j 0 z.1)
    else (tEps j i z.1, tEps j i z.2)

/-- Die Wirkung von `ψ_{i+4}` auf den Tupeln der Länge `2^j` (`i ≤ j`):
`i = 0`: `z_σ ↦ ω̄ z_σ`; `i ≥ 1`: `z_σ ↦ ω^{−σ_i} z_σ`. -/
def tPsi : (j : Nat) → Nat → CD T4 j → CD T4 j
  | 0, _, z => T4.malOmq z
  | j+1, i, z =>
    if i = j + 1 then (komp T4.malOmq j z.1, komp T4.malOm j z.2)
    else (tPsi j i z.1, tPsi j i z.2)

/-- Die Wirkung von `l ∈ Σ_{j+4}` auf den Tupeln, Einträge ab der Stelle `i`. -/
def tAb (j : Nat) : Nat → SigD → CD T4 j → CD T4 j
  | _, [], z => z
  | i, s :: l, z => hoch (tEps j i) s.1.toNat (hoch (tPsi j i) s.2.val (tAb j (i+1) l z))

/-- Die Wirkung von `l ∈ Σ_{j+4}` auf den Tupeln der Länge `2^j`. -/
def tWirk (j : Nat) (l : SigD) (z : CD T4 j) : CD T4 j := tAb j 0 l z

/-- `CD T4 j` hat entscheidbare Gleichheit. -/
def t4Gleich : (j : Nat) → CD T4 j → CD T4 j → Bool
  | 0, a, b => decide ((a : T4) = b)
  | j+1, a, b => t4Gleich j a.1 b.1 && t4Gleich j a.2 b.2

/-- `z` liegt in der Bahn von `y` unter `Σ_{j+4}`. -/
def inBahn (j : Nat) (y z : CD T4 j) : Bool :=
  (alleSig (j+1)).any (fun l => t4Gleich j (tWirk j l y) z)

/-- Aus einer Liste von Tupeln je Bahn das erste behalten. -/
def vertreter (j : Nat) : Nat → List (CD T4 j) → List (CD T4 j)
  | 0, _ => []
  | _, [] => []
  | m+1, y :: r => y :: vertreter j m (r.filter (fun z => !inBahn j y z))

/-- Die Zahl der Sorten von Kopien auf der Stufe `j + 4`: die Zahl der Bahnen von `Σ_{j+4}` auf
den Tupeln außer dem Nulltupel. -/
def sortenZahl (j : Nat) : Nat :=
  (vertreter j (4 ^ (2 ^ j)) ((alle j).filter (fun z => !t4Gleich j z (nullT j)))).length

end QSFormal.Kopienturm
