import QSFormal.Turmsaetze.Automorphismen

/-!
# Sorten von Kopien im Turm (Theoremlet v5-r157.2, Teile 1 und 2 und die Zahlen bis Stufe 6;
Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-- **Teil (1)**: die Hebungen `ε_t^{(n)}` und `ψ_t^{(n)}`, `1 ≤ t ≤ n`, sind Automorphismen
von `A_n`. -/
theorem auf_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) :
    IstAut n (epsAuf (F := F) t n) ∧ IstAut n (psiAuf h w t n) := by
  sorry

/-- **Teil (1)**: die Relationen der Hebungen. -/
theorem auf_relationen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) (x : CD F n) :
    epsAuf t n (epsAuf t n x) = x
      ∧ psiAuf h w t n (psiAuf h w t n (psiAuf h w t n x)) = x
      ∧ epsAuf t n (psiAuf h w t n (epsAuf t n x)) = psiAuf h w t n (psiAuf h w t n x) := by
  sorry

/-- **Teil (1)**: Hebungen zu verschiedenen Stufen vertauschen. -/
theorem auf_vertauschen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t t' n : Nat) (ht : 1 ≤ t) (ht' : 1 ≤ t') (htt : t ≠ t') (htn : t ≤ n) (htn' : t' ≤ n)
    (x : CD F n) :
    epsAuf t n (epsAuf t' n x) = epsAuf t' n (epsAuf t n x)
      ∧ epsAuf t n (psiAuf h w t' n x) = psiAuf h w t' n (epsAuf t n x)
      ∧ psiAuf h w t n (psiAuf h w t' n x) = psiAuf h w t' n (psiAuf h w t n x) := by
  sorry

/-- **Teil (2), Erzeuger `ε`**: `ε_{i+4}^{(j+4)}` bildet die Kopie zum Tupel `t` auf die
Kopie zum Tupel `tEps j i t` ab, Punkt für Punkt. -/
theorem sorte_eps {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j i : Nat) (hi : i ≤ j) (t : CD T4 j) (x : CD F 3) :
    epsAuf (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tEps j i t)) x := by
  sorry

/-- **Teil (2), Erzeuger `ψ`**: `ψ_{i+4}^{(j+4)}` bildet die Kopie zum Tupel `t` auf die
Kopie zum Tupel `tPsi j i t` ab, Punkt für Punkt. -/
theorem sorte_psi {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j i : Nat) (hi : i ≤ j) (t : CD T4 j) (x : CD F 3) :
    psiAuf h w (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tPsi j i t)) x := by
  sorry

/-- **Teil (2)**: jedes Element von `Σ_{j+4}` bildet Kopien auf Kopien ab, und zwar so, wie die
Liste auf den Tupeln wirkt. -/
theorem sorte_wirkung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (l : SigD) (hl : l.length = j + 1) (t : CD T4 j) (x : CD F 3) :
    sigWirk h w (j+1+3) l (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tWirk j l t)) x := by
  sorry

/-- **Teil (2)**: die Wirkung auf den Tupeln ist eine Wirkung der Gruppe `S₃^{j+1}`. -/
theorem tWirk_produkt (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (t : CD T4 j) :
    tWirk j l (tWirk j l' t) = tWirk j (List.zipWith s3Mul l l') t := by
  sorry

/-- **Teil (2)**: die Wirkung auf den Tupeln ist treu. -/
theorem tWirk_treu (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (hgl : ∀ t : CD T4 j, tWirk j l t = tWirk j l' t) : l = l' := by
  sorry

/-- **Teil (2)**: die Daten von `Σ_{k+3}`: die Liste `alleSig k` enthält genau die Listen
der Länge `k`, jede einmal, und hat die Länge `6^k`. -/
theorem alleSig_zahl (k : Nat) :
    (alleSig k).length = 6 ^ k ∧ (alleSig k).Nodup
      ∧ ∀ l : SigD, l ∈ alleSig k ↔ l.length = k := by
  sorry

/-- **Teil (3), erste Hälfte**: die Wirkung erhält die Zahl `r` der Komponenten ≠ 0; keine Sorte mischt `r`. -/
theorem tWirk_r (j : Nat) (l : SigD) (t : CD T4 j) :
    anzahlNN j (tWirk j l t) = anzahlNN j t := by
  sorry

/-- **Teil (4), Zahlen**: 1, 2 und 7 Sorten auf den Stufen 4, 5 und 6. -/
theorem sorten_zahlen : sortenZahl 0 = 1 ∧ sortenZahl 1 = 2 ∧ sortenZahl 2 = 7 := by
  sorry

/-- Die Bahn-Probe stimmt: `inBahn j y z` gilt genau dann, wenn ein Element von `Σ_{j+4}` das
Tupel `y` auf `z` abbildet. -/
theorem inBahn_iff (j : Nat) (y z : CD T4 j) :
    inBahn j y z = true ↔ ∃ l : SigD, l.length = j + 1 ∧ tWirk j l y = z := by
  sorry

/-- **Teil (1)**: die Hebungen vertauschen mit der Konjugation. -/
theorem auf_konj {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) (x : CD F n) :
    epsAuf t n (conj n x) = conj n (epsAuf t n x)
      ∧ psiAuf h w t n (conj n x) = conj n (psiAuf h w t n x) := by
  sorry

/-- **Teil (1)**: die Hebung von `ε_t` ist nicht die Identität, die von `ψ_t` für `t ≥ 2` auch
nicht; mit den Relationen haben sie die Ordnungen 2 und 3. -/
theorem auf_ordnung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) :
    (∃ x : CD F n, epsAuf t n x ≠ x) ∧ (2 ≤ t → ∃ x : CD F n, psiAuf h w t n x ≠ x) := by
  sorry

/-- „In derselben Bahn“ ist eine Äquivalenzrelation auf den Tupeln. -/
theorem inBahn_aequivalenz (j : Nat) :
    (∀ y : CD T4 j, inBahn j y y = true)
      ∧ (∀ y z : CD T4 j, inBahn j y z = true → inBahn j z y = true)
      ∧ (∀ x y z : CD T4 j, inBahn j x y = true → inBahn j y z = true → inBahn j x z = true) := by
  sorry

/-- `sortenZahl j` zählt die Bahnen: es gibt eine Liste dieser Länge mit genau einem Tupel ≠ 0
aus jeder Bahn. -/
theorem sortenZahl_korrekt (j : Nat) :
    ∃ L : List (CD T4 j), L.length = sortenZahl j
      ∧ (∀ y ∈ L, y ≠ nullT j)
      ∧ L.Pairwise (fun y z => inBahn j y z = false)
      ∧ ∀ z : CD T4 j, z ≠ nullT j → ∃ y ∈ L, inBahn j y z = true := by
  sorry

/-- **Teil (2)**: zwei Tupel ≠ 0 liegen genau dann in einer Bahn, wenn ein Element von `Σ_{j+4}`
die eine Kopie auf die andere abbildet (als Mengen). -/
theorem sorte_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j) :
    inBahn j t t' = true ↔ ∃ l : SigD, l.length = j + 1 ∧ ∀ z : CD F (j+1+3),
      InO (j+1) (loesung h w 1 j t') z
        ↔ ∃ x : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x := by
  sorry

/-- **Teil (2)**: `Σ_{j+4}` wirkt treu auf den Kopien (als Mengen). -/
theorem sorte_treu {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (hgl : ∀ t : CD T4 j, t ≠ nullT j → ∀ z : CD F (j+1+3),
      (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x)
        ↔ (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l' x)) : l = l' := by
  sorry

end QSFormal.Kopienturm
