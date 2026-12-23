import QSFormal.Turmsaetze.Sorten

/-!
# Die Voraussetzungen der drei Sätze sind erfüllbar (Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-- Es gibt einen Körper der Charakteristik 0, der formal reell ist und `1/2` und `√3` enthält
(nämlich `ℚ(√3)`). -/
theorem turmsaetze_erfuellbar :
    ∃ (F : Type) (_ : Field F) (h w : F),
      2 * h = 1 ∧ w * w = 3 ∧ (∀ m : Nat, 0 < m → ((m : Nat) : F) ≠ 0) ∧ Formalreell F := by
  sorry

end QSFormal.Kopienturm
