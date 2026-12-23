import QSFormal.Turmsaetze.Moreno

/-!
# Die volle Automorphismengruppe einer Verdopplung (Theoremlet v5-r159.3, Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-- **Lemma v5-r157.4 (b)**: `ε` ist ein Automorphismus von `A_{n+1}`. -/
theorem eps_aut {F : Type} [Field F] (n : Nat) : IstAut (n+1) (eps (F := F) n) := by
  sorry

/-- **Lemma v5-r157.4 (b)**: `ψ` ist ein Automorphismus von `A_{n+1}`. -/
theorem psi_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (n : Nat) :
    IstAut (n+1) (psi h w n) := by
  sorry

/-- **Lemma v5-r157.4 (b)**: `ε² = 1`, `ψ³ = 1`, `εψε = ψ⁻¹ = ψ²`; `ε` und `ψ` vertauschen mit der
Konjugation. -/
theorem eps_psi_relationen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (n : Nat) (x : CD F (n+1)) :
    eps n (eps n x) = x
      ∧ psi h w n (psi h w n (psi h w n x)) = x
      ∧ eps n (psi h w n (eps n x)) = psi h w n (psi h w n x)
      ∧ eps n (conj (n+1) x) = conj (n+1) (eps n x)
      ∧ psi h w n (conj (n+1) x) = conj (n+1) (psi h w n x) := by
  sorry

/-- **Lemma v5-r157.4 (b)**: `ε ≠ 1`, und `ψ ≠ 1`, `ψ² ≠ 1` auf `A_{n+1}` für `n ≥ 1`. -/
theorem eps_psi_ordnung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (n : Nat) (hn : 1 ≤ n) :
    (∃ x : CD F (n+1), eps n x ≠ x)
      ∧ (∃ x : CD F (n+1), psi h w n x ≠ x)
      ∧ (∃ x : CD F (n+1), psi h w n (psi h w n x) ≠ x) := by
  sorry

/-- **Lemma v5-r159.4**: Automorphismen sind Isometrien, vertauschen mit der Konjugation und
lassen die Eins fest. -/
theorem aut_isometrie {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (φ : CD F n → CD F n) (hφ : IstAut n φ) :
    φ (eins n) = eins n
      ∧ (∀ x : CD F n, φ (conj n x) = conj n (φ x))
      ∧ (∀ x y : CD F n, dot n (φ x) (φ y) = dot n x y) := by
  sorry

/-- **Lemma v5-r157.4 (c)**: die Hebung `g ⊕ g` eines Automorphismus ist ein Automorphismus. -/
theorem hebe_aut {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (g : CD F n → CD F n) (hg : IstAut n g) :
    IstAut (n+1) (hebe n g) := by
  sorry

/-- **Theoremlet v5-r159.3 (A), zweiter Satz**: die Hebungen vertauschen mit `ε` und `ψ`. -/
theorem hebe_vertauscht {F : Type} [Field F] {h w : F}
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (g : CD F n → CD F n) (hg : IstAut n g) (x : CD F (n+1)) :
    hebe n g (eps n x) = eps n (hebe n g x)
      ∧ hebe n g (psi h w n x) = psi h w n (hebe n g x) := by
  sorry

/-- **Lemma v5-r159.6**: jeder Automorphismus von `A_{n+1}`, `n ≥ 3`, bildet `u = (0, 1)` auf `u`
oder `−u` ab. -/
theorem aut_u {F : Type} [Field F] (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0)
    (hr : Formalreell F) (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1))
    (hφ : IstAut (n+1) φ) :
    φ (uu n) = uu n ∨ φ (uu n) = neg (n+1) (uu n) := by
  sorry

/-- **Theoremlet v5-r159.3 (A), Existenz**: jeder Automorphismus `φ` von `A_{n+1}`, `n ≥ 3`, ist
`ε^e ψ^c (g ⊕ g)` mit einem Automorphismus `g` von `A_n`. -/
theorem aut_zerlegung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (φ : CD F (n+1) → CD F (n+1)) (hφ : IstAut (n+1) φ) :
    ∃ (s : S3D) (g : CD F n → CD F n), IstAut n g
      ∧ ∀ x : CD F (n+1), φ x = s3Wirk h w n s (hebe n g x) := by
  sorry

/-- **Theoremlet v5-r159.3 (A), Eindeutigkeit**: die Darstellung `ε^e ψ^c (g ⊕ g)` ist eindeutig. -/
theorem aut_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (hn : 3 ≤ n) (s s' : S3D) (g g' : CD F n → CD F n)
    (hg : IstAut n g) (hg' : IstAut n g')
    (hgl : ∀ x : CD F (n+1), s3Wirk h w n s (hebe n g x) = s3Wirk h w n s' (hebe n g' x)) :
    s = s' ∧ ∀ y : CD F n, g y = g' y := by
  sorry

/-- **Theoremlet v5-r159.3 (A), Umkehrung und Produkt**: jedes `ε^e ψ^c (g ⊕ g)` ist ein
Automorphismus, und das Produkt zweier solcher Abbildungen gehört zum Produkt in
`S₃ × Aut(A_n)`; also `Aut(A_{n+1}) ≅ Aut(A_n) × S₃`. -/
theorem aut_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (n : Nat) (s s' : S3D) (g g' : CD F n → CD F n) (hg : IstAut n g) (hg' : IstAut n g') :
    IstAut (n+1) (fun x => s3Wirk h w n s (hebe n g x))
      ∧ ∀ x : CD F (n+1), s3Wirk h w n s (hebe n g (s3Wirk h w n s' (hebe n g' x)))
          = s3Wirk h w n (s3Mul s s') (hebe n (fun y => g (g' y)) x) := by
  sorry

/-- `S₃` als Daten: das Produkt ist assoziativ, hat die Eins `(false, 0)`, Inverse, und ist nicht
kommutativ. -/
theorem s3_gruppe :
    (∀ r s t : S3D, s3Mul (s3Mul r s) t = s3Mul r (s3Mul s t))
      ∧ (∀ s : S3D, s3Mul (false, 0) s = s ∧ s3Mul s (false, 0) = s)
      ∧ (∀ s : S3D, ∃ t : S3D, s3Mul s t = (false, 0) ∧ s3Mul t s = (false, 0))
      ∧ (∃ s t : S3D, s3Mul s t ≠ s3Mul t s) := by
  sorry

/-- **Theoremlet v5-r159.3 (B), Existenz**: jeder Automorphismus von `A_{k+3}` ist das Produkt
eines Elements von `Σ_{k+3}` und der Hebung eines Automorphismus der Oktonionen. -/
theorem aut_turm {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3) → CD F (k+3)) (hφ : IstAut (k+3) φ) :
    ∃ (l : SigD) (g : CD F 3 → CD F 3), l.length = k ∧ IstAut 3 g
      ∧ ∀ x : CD F (k+3), φ x = sigWirk h w (k+3) l (hebeAuf g k x) := by
  sorry

/-- **Theoremlet v5-r159.3 (B), Eindeutigkeit**. -/
theorem aut_turm_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l l' : SigD) (g g' : CD F 3 → CD F 3) (hl : l.length = k) (hl' : l'.length = k)
    (hg : IstAut 3 g) (hg' : IstAut 3 g')
    (hgl : ∀ x : CD F (k+3),
      sigWirk h w (k+3) l (hebeAuf g k x) = sigWirk h w (k+3) l' (hebeAuf g' k x)) :
    l = l' ∧ ∀ y : CD F 3, g y = g' y := by
  sorry

/-- **Theoremlet v5-r159.3 (B), Umkehrung**: jedes solche Produkt ist ein Automorphismus, und
die Hebung `g^{(k+3)}` vertauscht mit jedem Element von `Σ_{k+3}`. -/
theorem aut_turm_umkehr {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l : SigD) (g : CD F 3 → CD F 3) (hl : l.length = k) (hg : IstAut 3 g) :
    IstAut (k+3) (fun x => sigWirk h w (k+3) l (hebeAuf g k x))
      ∧ ∀ x : CD F (k+3),
          sigWirk h w (k+3) l (hebeAuf g k x) = hebeAuf g k (sigWirk h w (k+3) l x) := by
  sorry

/-- **Theoremlet v5-r159.3 (B), Gruppe**: `Σ_{k+3}` ist `S₃^k`: das Produkt zweier Elemente gehört
zum Produkt der Listen Eintrag für Eintrag. -/
theorem sig_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (k : Nat) (l l' : SigD) (hl : l.length = k) (hl' : l'.length = k) (x : CD F (k+3)) :
    sigWirk h w (k+3) l (sigWirk h w (k+3) l' x)
      = sigWirk h w (k+3) (List.zipWith s3Mul l l') x := by
  sorry

/-- **Theoremlet v5-r159.3 (C)**: für jeden Automorphismus `φ` von `A_{k+3}` gibt es ein Element
von `Σ_{k+3}`, das jede Kopie `O_u` auf dieselbe Menge abbildet wie `φ`. Die Bahnen der Kopien
unter der vollen Automorphismengruppe sind also die Bahnen unter `Σ_{k+3}` (die Sorten). -/
theorem aut_bahnen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (φ : CD F (k+3) → CD F (k+3)) (hφ : IstAut (k+3) φ) :
    ∃ l : SigD, l.length = k ∧ ∀ (u : CD F k) (z : CD F (k+3)),
      (∃ x : CD F (k+3), InO k u x ∧ z = φ x)
        ↔ (∃ x : CD F (k+3), InO k u x ∧ z = sigWirk h w (k+3) l x) := by
  sorry

/-- **Lemma v5-r157.4 (b)**: `ψ₁ = 1`. -/
theorem psi_eins {F : Type} [Field F] {h w : F} (x : CD F (0+1)) : psi h w 0 x = x := by
  sorry

/-- Die Automorphismen von `A_n` bilden eine Gruppe: Identität, Verkettung, Umkehrabbildung. -/
theorem istAut_gruppe {F : Type} [Field F] (n : Nat) :
    IstAut n (fun x : CD F n => x)
      ∧ (∀ g g' : CD F n → CD F n, IstAut n g → IstAut n g' → IstAut n (fun x => g (g' x)))
      ∧ (∀ g : CD F n → CD F n, IstAut n g → ∃ g' : CD F n → CD F n, IstAut n g'
          ∧ (∀ x, g (g' x) = x) ∧ ∀ x, g' (g x) = x) := by
  sorry

/-- **Lemma v5-r159.4, letzter Teil**: `x` ist genau dann ein alternatives Element, wenn `φ(x)`
eines ist. -/
theorem aut_alternativ {F : Type} [Field F] (n : Nat) (φ : CD F n → CD F n) (hφ : IstAut n φ)
    (x : CD F n) : AltEl n x ↔ AltEl n (φ x) := by
  sorry

/-- **Theoremlet v5-r159.3 (B), Produkt**: das Produkt zweier Automorphismen gehört zum Produkt
in `S₃^k × Aut(𝕆)`; also `Aut(A_{k+3}) ≅ Aut(𝕆) × S₃^k`. -/
theorem aut_turm_produkt {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (l l' : SigD) (g g' : CD F 3 → CD F 3) (hl : l.length = k) (hl' : l'.length = k)
    (hg : IstAut 3 g) (hg' : IstAut 3 g') (x : CD F (k+3)) :
    sigWirk h w (k+3) l (hebeAuf g k (sigWirk h w (k+3) l' (hebeAuf g' k x)))
      = sigWirk h w (k+3) (List.zipWith s3Mul l l') (hebeAuf (fun y => g (g' y)) k x) := by
  sorry

/-- **Theoremlet v5-r159.3 (C), als Aussage über Bahnen**: zwei Kopien `O_u`, `O_v` liegen genau
dann in einer Bahn der vollen Automorphismengruppe, wenn sie in einer Bahn von `Σ_{k+3}` liegen. -/
theorem aut_sorten {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hc : ∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) (hr : Formalreell F)
    (k : Nat) (u v : CD F k) :
    (∃ φ : CD F (k+3) → CD F (k+3), IstAut (k+3) φ
        ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = φ x)
      ↔ (∃ l : SigD, l.length = k
        ∧ ∀ z, InO k v z ↔ ∃ x, InO k u x ∧ z = sigWirk h w (k+3) l x) := by
  sorry

end QSFormal.Kopienturm
