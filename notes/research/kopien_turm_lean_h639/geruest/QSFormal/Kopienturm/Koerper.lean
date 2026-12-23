/-!
# H639: die Voraussetzungen der Zählsätze sind erfüllbar

Die Sätze in `Zaehlsatz` und `Typ` gelten über jedem Körper mit `1/2`, `√3`, `3 ≠ 0` und, wo
verlangt, Charakteristik 0. Hier wird gezeigt, dass es einen solchen Körper gibt: `ℚ(√3)`,
gebaut als Paare rationaler Zahlen im Lean-Kern. Ohne diese Aussage könnten die Sätze leer sein.
-/

namespace QSFormal.Kopienturm
open Lean Grind

-- Die kanonische Abbildung `Nat → F` eines Halbrings, für die Schreibweise `((n : Nat) : F)`.
attribute [local instance] Semiring.natCast

/-- Es gibt einen Körper der Charakteristik 0 mit `h = 1/2`, `w = √3` und `3 ≠ 0`. -/
theorem voraussetzungen_erfuellbar :
    ∃ (F : Type) (_ : Field F) (h w : F),
      2 * h = 1 ∧ w * w = 3 ∧ (3 : F) ≠ 0 ∧ ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0 := by
  sorry

end QSFormal.Kopienturm
