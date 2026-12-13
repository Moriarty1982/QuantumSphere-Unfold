/-!
# Sedenionen (Cayley–Dickson, N=16) über `Int`: Formalisierung der Befunde H583/H586/H587/H588

Formalisiert aus `notes/research/` (Runden v5-r92 bis v5-r96, Stand 12.12.2026). Gleiche
Cayley–Dickson-Rekursion wie `QSFormal.Dixon` (dort Oktonionen als Paar von Quaternionen;
hier Sedenionen als Paar von Oktonionen): `(p,q)(r,s) = (pr − s̄q, sp + q r̄)`.
Basis `e₀..e₇` in `p`, `e₈..e₁₅` in `q`. Alle Aussagen sind endliche Rechnungen über `Int`
und werden mit `decide` entschieden (Gegenprobe zu Python: `k859/k860/k861`, numpy-Cayley-Dickson).

Formalisierte Befunde:
* H588: `eᵢ² = −e₀` für alle `i = 1..15`; der Kern `V = span{e₀,e₈}` ist assoziativ
  (alle 8 Basis-Tripel `(ab)c = a(bc)`); Assoziator außerhalb: `[e₁,e₂,e₄] = 2e₇`,
  `[e₁,e₂,e₈] = 2e₁₁` (Betrag 2, wie in k861).
* H586: `{e₄,e₈,e₁₂}` schließt untereinander wie Quaternionen:
  `e₄e₈ = e₁₂`, `e₈e₄ = −e₁₂`, `e₄e₁₂ = −e₈`, `e₈e₁₂ = e₄`.
* H583: auf `V` ist `J_B = L₈∘C` (C: Vorzeichenwechsel der oberen Hälfte) die `σ_x`:
  `J_B e₀ = e₈`, `J_B e₈ = e₀`. (Die Aussage `G e₁ = −(e₁e₈)/2` aus H583 hängt vom
  Vorzeichenkonvention von `G_dial = −R₈` ab; mit der Konvention dieser Datei gilt
  `(L₈+R₈) e₁ = 0`, siehe `l8r8_e1`.)

Ohne Mathlib: nur Lean-Kern (`decide`).
-/

namespace QSFormal.Sedenion

/-! ## Quaternionen, Oktonionen, Sedenionen über `Int` (wie `QSFormal.Dixon`) -/

structure Q where
  (a b c d : Int)
  deriving DecidableEq, Repr

namespace Q
def mul (p r : Q) : Q :=
  ⟨p.a*r.a - p.b*r.b - p.c*r.c - p.d*r.d, p.a*r.b + p.b*r.a + p.c*r.d - p.d*r.c,
   p.a*r.c - p.b*r.d + p.c*r.a + p.d*r.b, p.a*r.d + p.b*r.c - p.c*r.b + p.d*r.a⟩
def conj (p : Q) : Q := ⟨p.a, -p.b, -p.c, -p.d⟩
def sub (p r : Q) : Q := ⟨p.a - r.a, p.b - r.b, p.c - r.c, p.d - r.d⟩
def add (p r : Q) : Q := ⟨p.a + r.a, p.b + r.b, p.c + r.c, p.d + r.d⟩
def neg (p : Q) : Q := ⟨-p.a, -p.b, -p.c, -p.d⟩
end Q

structure O where
  (p q : Q)
  deriving DecidableEq, Repr

namespace O
def mul (x y : O) : O :=
  ⟨Q.sub (Q.mul x.p y.p) (Q.mul (Q.conj y.q) x.q), Q.add (Q.mul y.q x.p) (Q.mul x.q (Q.conj y.p))⟩
def conj (x : O) : O := ⟨Q.conj x.p, Q.neg x.q⟩
def neg (x : O) : O := ⟨Q.neg x.p, Q.neg x.q⟩
def sub (x y : O) : O := ⟨Q.sub x.p y.p, Q.sub x.q y.q⟩
def add (x y : O) : O := ⟨Q.add x.p y.p, Q.add x.q y.q⟩
def e (i : Nat) : O :=
  ⟨⟨if i = 0 then 1 else 0, if i = 1 then 1 else 0, if i = 2 then 1 else 0, if i = 3 then 1 else 0⟩,
   ⟨if i = 4 then 1 else 0, if i = 5 then 1 else 0, if i = 6 then 1 else 0, if i = 7 then 1 else 0⟩⟩
end O

/-- Sedenion als Paar `(p, q)` von Oktonionen; Basis `e₀..e₇` in `p`, `e₈..e₁₅` in `q`. -/
structure S where
  (p q : O)
  deriving DecidableEq, Repr

namespace S
def mul (x y : S) : S :=
  ⟨O.sub (O.mul x.p y.p) (O.mul (O.conj y.q) x.q), O.add (O.mul y.q x.p) (O.mul x.q (O.conj y.p))⟩
def conj (x : S) : S := ⟨O.conj x.p, O.neg x.q⟩
def sub (x y : S) : S := ⟨O.sub x.p y.p, O.sub x.q y.q⟩
def add (x y : S) : S := ⟨O.add x.p y.p, O.add x.q y.q⟩
def neg (x : S) : S := ⟨O.neg x.p, O.neg x.q⟩
/-- Nullelement der Oktonionen. -/
def O.zero : O := ⟨⟨0,0,0,0⟩,⟨0,0,0,0⟩⟩
/-- Basisvektor `eᵢ`, `i = 0..15`. -/
def e (i : Nat) : S :=
  ⟨if i < 8 then O.e i else O.zero, if i < 8 then O.zero else O.e (i - 8)⟩
/-- `C`: Vorzeichenwechsel der oberen Hälfte (`eᵢ ↦ −eᵢ` für `i ≥ 8`). -/
def c (x : S) : S := ⟨x.p, O.neg x.q⟩
/-- Linksmultiplikation mit `e₈`. -/
def l8 (x : S) : S := S.mul (S.e 8) x
/-- `J_B = L₈ ∘ C` auf `V`. -/
def jb (x : S) : S := S.l8 (S.c x)
/-- Nullelement. -/
def zero : S := ⟨⟨⟨0,0,0,0⟩,⟨0,0,0,0⟩⟩, ⟨⟨0,0,0,0⟩,⟨0,0,0,0⟩⟩⟩
end S

/-! ## H588: Quadrate, Assoziativität des Kerns, Assoziator -/

theorem sq_neg : ∀ i ∈ [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
    S.mul (S.e i) (S.e i) = S.neg (S.e 0) := by decide

theorem v_assoc : ∀ a ∈ [0,8], ∀ b ∈ [0,8], ∀ c ∈ [0,8],
    S.mul (S.mul (S.e a) (S.e b)) (S.e c) = S.mul (S.e a) (S.mul (S.e b) (S.e c)) := by decide

theorem assoc_e4 : S.sub (S.mul (S.mul (S.e 1) (S.e 2)) (S.e 4)) (S.mul (S.e 1) (S.mul (S.e 2) (S.e 4)))
    = S.add (S.e 7) (S.e 7) := by decide

theorem assoc_e8 : S.sub (S.mul (S.mul (S.e 1) (S.e 2)) (S.e 8)) (S.mul (S.e 1) (S.mul (S.e 2) (S.e 8)))
    = S.add (S.e 11) (S.e 11) := by decide

/-! ## H586: `{e₄, e₈, e₁₂}` schließt wie Quaternionen -/

theorem e4e8 : S.mul (S.e 4) (S.e 8) = S.e 12 := by decide
theorem e8e4 : S.mul (S.e 8) (S.e 4) = S.neg (S.e 12) := by decide
theorem e4e12 : S.mul (S.e 4) (S.e 12) = S.neg (S.e 8) := by decide
theorem e8e12 : S.mul (S.e 8) (S.e 12) = S.e 4 := by decide

/-! ## H583: `J_B` auf `V = span{e₀,e₈}` ist `σ_x`; Konventionshinweis zu `G e₁` -/

theorem jb_e0 : S.jb (S.e 0) = S.e 8 := by decide
theorem jb_e8 : S.jb (S.e 8) = S.e 0 := by decide

/-- Mit der Cayley–Dickson-Konvention dieser Datei gilt `(L₈+R₈)e₁ = 0`; unter der
Konvention von H583 (`G_dial = −R₈`, Gegenvorzeichen in der CD-Formel) liest sich derselbe
Sachverhalt als `G e₁ = −(e₁e₈)/2 ≠ 0`. Beide Konventionen stimmen auf `V` überein. -/
theorem l8r8_e1 : S.add (S.l8 (S.e 1)) (S.mul (S.e 1) (S.e 8)) = S.zero := by
  decide

end QSFormal.Sedenion
