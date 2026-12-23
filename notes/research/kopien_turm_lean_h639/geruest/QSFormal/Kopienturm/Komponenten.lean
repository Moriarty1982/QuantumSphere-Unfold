import QSFormal.Kopienturm.Chi

/-!
# H639, Teile 3 und 6 des Satzes: der Abschluss in den Komponenten, die Produktregel

Über einem Körper `F` mit `h = 1/2` und `w = √3`.
-/

namespace QSFormal.Kopienturm
open Lean Grind

/-- **Teil 3, zweite Äquivalenz**: `M(v, v) = μ v` genau dann, wenn jede Komponente
`χ_σ(v) = a + i b` zulässig ist (`b = 0` und `a ∈ {0, μ}`, oder `2a = −μ` und `4b² = 3μ²`). -/
theorem abschluss_komponenten {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) (μ : F) :
    dirMul (j+1) v v = smul (j+1) μ v
      ↔ Alle (fun z : Cx F => Zulaessig z.re z.im μ) j (chi j v) := by
  sorry

/-- Zulässig heißt: die Komponente ist `μ · t` mit `t ∈ {0, 1, ω, ω̄}`. -/
theorem zulaessig_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (z : Cx F) (μ : F) :
    Zulaessig z.re z.im μ ↔ ∃ t : T4, z = wert h w μ t := by
  sorry

/-- Die vier Werte sind für `μ ≠ 0` und `3 ≠ 0` paarweise verschieden. -/
theorem wert_inj {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (s t : T4) :
    wert h w μ s = wert h w μ t → s = t := by
  sorry

/-- `χ` der Lösung zum Tupel `t` ist das Tupel der Werte. -/
theorem chi_loesung {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (j : Nat)
    (t : CD T4 j) : chi j (loesung h w μ j t) = komp (wert h w μ) j t := by
  sorry

/-- Jede Lösung erfüllt `M(u, u) = μ u`. -/
theorem loesung_gleichung {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (j : Nat) (t : CD T4 j) :
    dirMul (j+1) (loesung h w μ j t) (loesung h w μ j t)
      = smul (j+1) μ (loesung h w μ j t) := by
  sorry

/-- Aus `M(v, v) = 0` folgt `v = 0`. -/
theorem dirMul_selbst_null {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) : dirMul (j+1) v v = null (j+1) → v = null (j+1) := by
  sorry

/-- **Teil 6, Produktregel**: die Idempotente von `M_n` (mit der Null) sind unter `M_n`
abgeschlossen. -/
theorem produktregel {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (u u' : CD F (j+1)) (hu : dirMul (j+1) u u = u) (hu' : dirMul (j+1) u' u' = u') :
    dirMul (j+1) (dirMul (j+1) u u') (dirMul (j+1) u u') = dirMul (j+1) u u' := by
  sorry

/-- **Teil 6, ausgeschrieben**: das Richtungsprodukt zweier Lösungen ist die Lösung zum
komponentenweise verknüpften Tupel, `M(u_s, u_t) = u_{s ⋆ t}` mit `s ⋆ t = conj(s t)`.
Für Stufe 4 (`j = 0`) ist das die ℤ₃-Regel `M(u_a, u_b) = u_{−(a+b)}`. -/
theorem produkt_tupel {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (s t : CD T4 j) :
    dirMul (j+1) (loesung h w 1 j s) (loesung h w 1 j t)
      = loesung h w 1 j (komp2 stern j s t) := by
  sorry

end QSFormal.Kopienturm
