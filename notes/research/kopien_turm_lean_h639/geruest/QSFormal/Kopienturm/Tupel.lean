import QSFormal.Kopienturm.Grund

/-!
# H639, Teil 4 des Satzes: die Tupel über `{0, 1, ω, ω̄}` und ihre Zählung

Reine Kombinatorik, ohne Koeffizientenring. `R = 2^j`.
-/

namespace QSFormal.Kopienturm

/-- Es gibt `4^R` Tupel. -/
theorem alle_length (j : Nat) : (alle j).length = 4 ^ (2 ^ j) := by
  sorry

/-- Die Liste enthält jedes Tupel. -/
theorem alle_vollstaendig (j : Nat) (t : CD T4 j) : t ∈ alle j := by
  sorry

/-- Die Liste enthält kein Tupel doppelt. -/
theorem alle_nodup (j : Nat) : (alle j).Nodup := by
  sorry

/-- Es gibt `3^R` Tupel ohne Null-Komponente. -/
theorem alleNN_length (j : Nat) : (alleNN j).length = 3 ^ (2 ^ j) := by
  sorry

theorem alleNN_nodup (j : Nat) : (alleNN j).Nodup := by
  sorry

/-- `alleNN` sind genau die Tupel mit `r = R`. -/
theorem mem_alleNN (j : Nat) (t : CD T4 j) : t ∈ alleNN j ↔ anzahlNN j t = 2 ^ j := by
  sorry

/-- `r ≤ R`. -/
theorem anzahlNN_le (j : Nat) (t : CD T4 j) : anzahlNN j t ≤ 2 ^ j := by
  sorry

/-- `r = 0` genau für das Nulltupel. -/
theorem anzahlNN_null (j : Nat) (t : CD T4 j) : anzahlNN j t = 0 ↔ t = nullT j := by
  sorry

/-- Jedes `r ≤ R` kommt vor. -/
theorem klassen_existenz (j r : Nat) (hr : r ≤ 2 ^ j) : ∃ t : CD T4 j, anzahlNN j t = r := by
  sorry

/-- **Verfeinerung nach `r`**: es gibt `(R über r) · 3^r` Tupel mit genau `r` Komponenten ≠ 0. -/
theorem zaehlung_nach_r (j r : Nat) :
    ((alle j).filter (fun t => anzahlNN j t = r)).length = binom (2 ^ j) r * 3 ^ r := by
  sorry

/-- Die Zahlen `4^R − 1` für die Stufen 4 bis 7. -/
theorem zahlen : 4 ^ (2 ^ 0) - 1 = 3 ∧ 4 ^ (2 ^ 1) - 1 = 15 ∧ 4 ^ (2 ^ 2) - 1 = 255
    ∧ 4 ^ (2 ^ 3) - 1 = 65535 := by
  sorry

/-- Die Zahlen `3^R` für die Stufen 4 bis 7. -/
theorem zahlen_okt : 3 ^ (2 ^ 0) = 3 ∧ 3 ^ (2 ^ 1) = 9 ∧ 3 ^ (2 ^ 2) = 81
    ∧ 3 ^ (2 ^ 3) = 6561 := by
  sorry

/-- Die Aufteilung nach `r` in Stufe 6: `255 = 12 + 54 + 108 + 81`. -/
theorem aufteilung_stufe6 : binom 4 1 * 3 ^ 1 = 12 ∧ binom 4 2 * 3 ^ 2 = 54
    ∧ binom 4 3 * 3 ^ 3 = 108 ∧ binom 4 4 * 3 ^ 4 = 81 := by
  sorry

end QSFormal.Kopienturm
