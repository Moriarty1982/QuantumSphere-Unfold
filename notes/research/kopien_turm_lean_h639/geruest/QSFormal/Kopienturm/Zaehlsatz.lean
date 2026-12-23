import QSFormal.Kopienturm.Komponenten
import QSFormal.Kopienturm.Tupel
import QSFormal.Kopienturm.Algebra

/-!
# H639, Teile 3, 4 und 5 des Satzes: die Zählung der Kopien (Zählsatz)

Über einem Körper `F` mit `h = 1/2`, `w = √3`, `3 ≠ 0`. Stufe `n = j + 4`, `R = 2^j`.
Die abgeschlossenen Geraden `F v` entsprechen eineindeutig den Idempotenten `u ≠ 0`
von `M_n`, und diese den Tupeln in `{0, 1, ω, ω̄}^R` ohne das Nulltupel.
-/

namespace QSFormal.Kopienturm
open Lean Grind

-- Die kanonische Abbildung `Nat → F` eines Halbrings, für die Schreibweise `((r : Nat) : F)`.
attribute [local instance] Semiring.natCast

/-- Die Lösung ist genau für das Nulltupel der Nullvektor. -/
theorem loesung_null_iff {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hμ : μ ≠ 0)
    (j : Nat) (t : CD T4 j) : loesung h w μ j t = null (j+1) ↔ t = nullT j := by
  sorry

/-- Verschiedene Tupel geben verschiedene Lösungen. -/
theorem loesung_inj {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) (s t : CD T4 j) :
    loesung h w μ j s = loesung h w μ j t → s = t := by
  sorry

/-- **Zählung**: die Liste der Lösungen hat `4^R − 1` Einträge. -/
theorem loesungen_length {F : Type} [Field F] {h w μ : F} (j : Nat) :
    (loesungen h w μ j).length = 4 ^ (2 ^ j) - 1 := by
  sorry

/-- Die Liste der Lösungen enthält keinen Eintrag doppelt. -/
theorem loesungen_nodup {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) : (loesungen h w μ j).Nodup := by
  sorry

/-- **Vollständigkeit**: die Liste enthält genau die `u ≠ 0` mit `M(u, u) = μ u`. -/
theorem mem_loesungen {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) (u : CD F (j+1)) :
    u ∈ loesungen h w μ j ↔ (u ≠ null (j+1) ∧ dirMul (j+1) u u = smul (j+1) μ u) := by
  sorry

/-- Jede abgeschlossene Gerade enthält ein Idempotent der Liste (`μ = 1`). -/
theorem gerade_hat_idempotent {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (hv : v ≠ null (j+1))
    (hM : ∃ μ : F, dirMul (j+1) v v = smul (j+1) μ v) :
    ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u := by
  sorry

/-- Jede Gerade enthält höchstens ein Idempotent der Liste. -/
theorem idempotent_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j : Nat) (u u' : CD F (j+1))
    (hu : u ∈ loesungen h w 1 j) (hu' : u' ∈ loesungen h w 1 j) (c : F)
    (hc : u' = smul (j+1) c u) : u' = u := by
  sorry

/-- **Teile 3 und 4 zusammen**: für `v ≠ 0` ist `O_v` genau dann unter dem wirklichen
Produkt abgeschlossen, wenn `v` ein Vielfaches ≠ 0 eines der `4^R − 1` Idempotente ist. -/
theorem kopien_genau {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (hv : v ≠ null (j+1)) :
    (∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y))
      ↔ ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u := by
  sorry

/-- **Teil 5, `λ² = R/r`**: `R |u|² = r μ²` für die Lösung zum Tupel mit `r` Komponenten ≠ 0. -/
theorem loesung_norm {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) :
    (2 : F) ^ j * dot (j+1) (loesung h w μ j t) (loesung h w μ j t)
      = ((anzahlNN j t : Nat) : F) * (μ * μ) := by
  sorry

/-- Es gibt `3^R` Lösungen mit `r = R`. -/
theorem oktonionische_length {F : Type} [Field F] {h w μ : F} (j : Nat) :
    (oktonionische h w μ j).length = 3 ^ (2 ^ j) := by
  sorry

theorem oktonionische_nodup {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) :
    (oktonionische h w μ j).Nodup := by
  sorry

/-- Die Liste `oktonionische` enthält genau die Lösungen mit `r = R`. -/
theorem mem_oktonionische {F : Type} [Field F] {h w μ : F} (j : Nat) (u : CD F (j+1)) :
    u ∈ oktonionische h w μ j ↔ ∃ t : CD T4 j, anzahlNN j t = 2 ^ j ∧ u = loesung h w μ j t := by
  sorry

/-- **Zählsatz.** Über jedem Körper mit `1/2`, `√3` und `3 ≠ 0`, in jeder Stufe `n = j + 4`
(`R = 2^j`): die Liste der Idempotente hat `4^R − 1` paarweise verschiedene Einträge; für
`v ≠ 0` ist `O_v` genau dann abgeschlossen, wenn `v` ein Vielfaches ≠ 0 eines Eintrags ist;
und zwei Einträge auf derselben Geraden sind gleich. Die abgeschlossenen Geraden entsprechen
also eineindeutig den Einträgen der Liste: es gibt genau `4^R − 1` Kopien. -/
theorem zaehlsatz {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) :
    (loesungen h w 1 j).length = 4 ^ (2 ^ j) - 1
      ∧ (loesungen h w 1 j).Nodup
      ∧ (∀ v : CD F (j+1), v ≠ null (j+1) →
          ((∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y))
            ↔ ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u))
      ∧ (∀ u ∈ loesungen h w 1 j, ∀ u' ∈ loesungen h w 1 j, ∀ c : F,
          u' = smul (j+1) c u → u' = u) := by
  sorry

end QSFormal.Kopienturm
