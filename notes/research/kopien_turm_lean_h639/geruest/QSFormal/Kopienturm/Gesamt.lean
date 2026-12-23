import QSFormal.Kopienturm.Vorzeichen
import QSFormal.Kopienturm.Typ
import QSFormal.Kopienturm.Koerper

/-!
# H639: der Hauptsatz ohne Voraussetzungen

Fasst `voraussetzungen_erfuellbar`, `zaehlsatz`, `oktonionische_length` und `alternativ_iff`
zusammen: es gibt einen Körper der Charakteristik 0, über dem die Zählung in jeder Stufe gilt.
Diese Datei bindet zugleich alle Teile der Formalisierung ein.
-/

namespace QSFormal.Kopienturm
open Lean Grind

-- Die kanonische Abbildung `Nat → F` eines Halbrings, für die Schreibweise `((n : Nat) : F)`.
attribute [local instance] Semiring.natCast

/-- **Hauptsatz.** Es gibt einen Körper `F` der Charakteristik 0 mit `h, w ∈ F`, sodass in jeder
Stufe `n = j + 4` (`R = 2^j`) gilt: die Liste der Idempotente hat `4^R − 1` paarweise verschiedene
Einträge; für `v ≠ 0` ist `O_v` genau dann abgeschlossen, wenn `v` ein Vielfaches ≠ 0 eines
Eintrags ist; zwei Einträge auf derselben Geraden sind gleich; `3^R` Einträge gehören zu Tupeln
ohne Null, und genau für diese ist `O_u` alternativ. -/
theorem hauptsatz :
    ∃ (F : Type) (_ : Field F) (h w : F),
      (∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
      ∧ ∀ j : Nat,
          (loesungen h w 1 j).length = 4 ^ (2 ^ j) - 1
          ∧ (loesungen h w 1 j).Nodup
          ∧ (∀ v : CD F (j+1), v ≠ null (j+1) →
              ((∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y →
                  InO (j+1) v (mul (j+1+3) x y))
                ↔ ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u))
          ∧ (∀ u ∈ loesungen h w 1 j, ∀ u' ∈ loesungen h w 1 j, ∀ c : F,
              u' = smul (j+1) c u → u' = u)
          ∧ (oktonionische h w 1 j).length = 3 ^ (2 ^ j)
          ∧ (∀ t : CD T4 j, t ≠ nullT j →
              ((∀ x y : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x →
                  InO (j+1) (loesung h w 1 j t) y →
                  mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
                    ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x))
                ↔ anzahlNN j t = 2 ^ j)) := by
  sorry

end QSFormal.Kopienturm
