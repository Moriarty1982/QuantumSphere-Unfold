import QSFormal.Kopienturm.Grund

/-!
# H639, Teil 4 des Satzes: die Tupel über `{0, 1, ω, ω̄}` und ihre Zählung

Reine Kombinatorik, ohne Koeffizientenring. `R = 2^j`.
-/

namespace QSFormal.Kopienturm

/-! ### Hilfssätze -/

private theorem paare_length {α β : Type} (l : List α) (l' : List β) :
    (l.flatMap (fun a => l'.map (fun b => (a, b)))).length = l.length * l'.length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.flatMap_cons, List.length_append, List.length_map, ih, List.length_cons,
      Nat.succ_mul, Nat.add_comm]

private theorem paare_nodup {α β : Type} {l : List α} {l' : List β} (h : l.Nodup)
    (h' : l'.Nodup) : (l.flatMap (fun a => l'.map (fun b => (a, b)))).Nodup := by
  unfold List.Nodup at *
  rw [List.pairwise_flatMap]
  constructor
  · intro a _
    rw [List.pairwise_map]
    exact h'.imp (fun hne he => hne (Prod.mk.inj he).2)
  · refine h.imp (fun {a1 a2} hne x hx y hy he => ?_)
    obtain ⟨b1, _, rfl⟩ := List.mem_map.mp hx
    obtain ⟨b2, _, rfl⟩ := List.mem_map.mp hy
    exact hne (Prod.mk.inj he).1

private theorem paare_mem {α β : Type} {l : List α} {l' : List β} {a : α} {b : β} :
    (a, b) ∈ l.flatMap (fun a => l'.map (fun b => (a, b))) ↔ a ∈ l ∧ b ∈ l' := by
  simp

private theorem zwei_hoch_succ (j : Nat) : 2 ^ (j+1) = 2 ^ j + 2 ^ j := by
  rw [Nat.pow_succ]; omega

private theorem anzahlNN_schranke (j : Nat) (t : CD T4 j) : anzahlNN j t ≤ 2 ^ j := by
  induction j with
  | zero =>
    change T4 at t
    show gewicht t ≤ 1
    cases t <;> simp [gewicht]
  | succ j ih =>
    obtain ⟨a, b⟩ := t
    show anzahlNN j a + anzahlNN j b ≤ 2 ^ (j+1)
    have ha := ih a
    have hb := ih b
    rw [zwei_hoch_succ]
    omega

/-- Alle Wörter der Länge `n` über den vier Zeichen. -/
private def woerter : Nat → List (List T4)
  | 0 => [[]]
  | n+1 => [T4.null, T4.eins, T4.om, T4.omq].flatMap (fun c => (woerter n).map (c :: ·))

/-- Zahl der Buchstaben ≠ 0. -/
private def gew (l : List T4) : Nat := (l.map gewicht).sum

private theorem woerter_succ (n : Nat) :
    woerter (n+1)
      = [T4.null, T4.eins, T4.om, T4.omq].flatMap (fun c => (woerter n).map (c :: ·)) := rfl

private theorem gew_cons (c : T4) (l : List T4) : gew (c :: l) = gewicht c + gew l := by
  simp [gew]

private theorem gew_append (l l' : List T4) : gew (l ++ l') = gew l + gew l' := by
  simp [gew]

private theorem woerter_zaehlung (n r : Nat) :
    ((woerter n).filter (fun l => gew l = r)).length = binom n r * 3 ^ r := by
  induction n generalizing r with
  | zero =>
    cases r with
    | zero => simp [woerter, gew, binom]
    | succ r => simp [woerter, gew, binom]
  | succ n ih =>
    have h : ∀ (c : T4) (k : Nat), gewicht c = k →
        (((woerter n).map (c :: ·)).filter (fun l => gew l = r)).length
          = ((woerter n).filter (fun l => k + gew l = r)).length := by
      intro c k hk
      rw [List.filter_map, List.length_map]
      simp only [Function.comp_def, gew_cons, hk]
    rw [woerter_succ]
    simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil, List.filter_append,
      List.length_append]
    rw [h T4.null 0 rfl, h T4.eins 1 rfl, h T4.om 1 rfl, h T4.omq 1 rfl]
    simp only [Nat.zero_add]
    cases r with
    | zero =>
      have h0 : ((woerter n).filter (fun l => 1 + gew l = 0)).length = 0 := by
        simp
      rw [h0, ih]
      simp [binom]
    | succ r =>
      have h1 : (fun l => decide (1 + gew l = r + 1)) = (fun l => decide (gew l = r)) := by
        funext l
        exact decide_eq_decide.mpr (by omega)
      rw [h1, ih, ih]
      simp only [binom, Nat.pow_succ]
      grind

private theorem woerter_add (n m : Nat) :
    woerter (n + m) = (woerter n).flatMap (fun l => (woerter m).map (l ++ ·)) := by
  induction n with
  | zero => simp [woerter]
  | succ n ih =>
    rw [Nat.succ_add, woerter_succ, woerter_succ, ih, List.flatMap_assoc]
    congr 1
    funext c
    rw [List.map_flatMap, List.flatMap_map]
    congr 1
    funext l
    rw [List.map_map]
    rfl

private theorem paare_map {α β γ : Type} (l : List α) (l' : List β) (f : α × β → γ) :
    (l.flatMap (fun a => l'.map (fun b => (a, b)))).map f
      = l.flatMap (fun a => l'.map (fun b => f (a, b))) := by
  rw [List.map_flatMap]
  congr 1
  funext a
  rw [List.map_map]
  rfl

private theorem alle_woerter (j : Nat) : (alle j).map (toList j) = woerter (2 ^ j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    have h : (alle (j+1)).map (toList (j+1))
        = (alle j).flatMap (fun a => (alle j).map (fun b => toList j a ++ toList j b)) :=
      paare_map (alle j) (alle j) (toList (j+1))
    rw [h, zwei_hoch_succ, woerter_add, ← ih, List.flatMap_map]
    congr 1
    funext a
    rw [List.map_map]
    rfl

private theorem gew_toList (j : Nat) (t : CD T4 j) : gew (toList j t) = anzahlNN j t := by
  induction j with
  | zero =>
    change T4 at t
    show gew [t] = gewicht t
    simp [gew]
  | succ j ih =>
    obtain ⟨a, b⟩ := t
    show gew (toList j a ++ toList j b) = anzahlNN j a + anzahlNN j b
    rw [gew_append, ih, ih]

/-! ### Zielaussagen -/

/-- Es gibt `4^R` Tupel. -/
theorem alle_length (j : Nat) : (alle j).length = 4 ^ (2 ^ j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show ((alle j).flatMap (fun a => (alle j).map (fun b => (a, b)))).length = _
    rw [paare_length, ih, zwei_hoch_succ, Nat.pow_add]

/-- Die Liste enthält jedes Tupel. -/
theorem alle_vollstaendig (j : Nat) (t : CD T4 j) : t ∈ alle j := by
  induction j with
  | zero =>
    change T4 at t
    show t ∈ [T4.null, T4.eins, T4.om, T4.omq]
    cases t <;> simp
  | succ j ih =>
    obtain ⟨a, b⟩ := t
    exact paare_mem.mpr ⟨ih a, ih b⟩

/-- Die Liste enthält kein Tupel doppelt. -/
theorem alle_nodup (j : Nat) : (alle j).Nodup := by
  induction j with
  | zero =>
    show [T4.null, T4.eins, T4.om, T4.omq].Nodup
    decide
  | succ j ih => exact paare_nodup ih ih

/-- Es gibt `3^R` Tupel ohne Null-Komponente. -/
theorem alleNN_length (j : Nat) : (alleNN j).length = 3 ^ (2 ^ j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show ((alleNN j).flatMap (fun a => (alleNN j).map (fun b => (a, b)))).length = _
    rw [paare_length, ih, zwei_hoch_succ, Nat.pow_add]

theorem alleNN_nodup (j : Nat) : (alleNN j).Nodup := by
  induction j with
  | zero =>
    show [T4.eins, T4.om, T4.omq].Nodup
    decide
  | succ j ih => exact paare_nodup ih ih

/-- `alleNN` sind genau die Tupel mit `r = R`. -/
theorem mem_alleNN (j : Nat) (t : CD T4 j) : t ∈ alleNN j ↔ anzahlNN j t = 2 ^ j := by
  induction j with
  | zero =>
    change T4 at t
    show t ∈ [T4.eins, T4.om, T4.omq] ↔ gewicht t = 1
    cases t <;> simp [gewicht]
  | succ j ih =>
    obtain ⟨a, b⟩ := t
    show (a, b) ∈ (alleNN j).flatMap (fun a => (alleNN j).map (fun b => (a, b)))
      ↔ anzahlNN j a + anzahlNN j b = 2 ^ (j+1)
    rw [paare_mem, ih, ih, zwei_hoch_succ]
    have ha := anzahlNN_schranke j a
    have hb := anzahlNN_schranke j b
    omega

/-- `r ≤ R`. -/
theorem anzahlNN_le (j : Nat) (t : CD T4 j) : anzahlNN j t ≤ 2 ^ j := by
  exact anzahlNN_schranke j t

/-- `r = 0` genau für das Nulltupel. -/
theorem anzahlNN_null (j : Nat) (t : CD T4 j) : anzahlNN j t = 0 ↔ t = nullT j := by
  induction j with
  | zero =>
    change T4 at t
    show gewicht t = 0 ↔ t = T4.null
    cases t <;> simp [gewicht]
  | succ j ih =>
    obtain ⟨a, b⟩ := t
    show anzahlNN j a + anzahlNN j b = 0 ↔ (a, b) = (nullT j, nullT j)
    rw [Nat.add_eq_zero_iff, ih, ih]
    exact ⟨fun ⟨h1, h2⟩ => by rw [h1, h2], fun h => Prod.mk.inj h⟩

/-- Jedes `r ≤ R` kommt vor. -/
theorem klassen_existenz (j r : Nat) (hr : r ≤ 2 ^ j) : ∃ t : CD T4 j, anzahlNN j t = r := by
  induction j generalizing r with
  | zero =>
    have h : r = 0 ∨ r = 1 := by
      have : (2:Nat) ^ 0 = 1 := rfl
      omega
    cases h with
    | inl h => subst h; exact ⟨T4.null, rfl⟩
    | inr h => subst h; exact ⟨T4.eins, rfl⟩
  | succ j ih =>
    rw [zwei_hoch_succ] at hr
    obtain ⟨a, ha⟩ := ih (min r (2 ^ j)) (by omega)
    obtain ⟨b, hb⟩ := ih (r - min r (2 ^ j)) (by omega)
    refine ⟨(a, b), ?_⟩
    show anzahlNN j a + anzahlNN j b = r
    omega

/-- **Verfeinerung nach `r`**: es gibt `(R über r) · 3^r` Tupel mit genau `r` Komponenten ≠ 0. -/
theorem zaehlung_nach_r (j r : Nat) :
    ((alle j).filter (fun t => anzahlNN j t = r)).length = binom (2 ^ j) r * 3 ^ r := by
  rw [← woerter_zaehlung, ← alle_woerter, List.filter_map, List.length_map]
  simp only [Function.comp_def, gew_toList]

/-- Die Zahlen `4^R − 1` für die Stufen 4 bis 7. -/
theorem zahlen : 4 ^ (2 ^ 0) - 1 = 3 ∧ 4 ^ (2 ^ 1) - 1 = 15 ∧ 4 ^ (2 ^ 2) - 1 = 255
    ∧ 4 ^ (2 ^ 3) - 1 = 65535 := by
  decide

/-- Die Zahlen `3^R` für die Stufen 4 bis 7. -/
theorem zahlen_okt : 3 ^ (2 ^ 0) = 3 ∧ 3 ^ (2 ^ 1) = 9 ∧ 3 ^ (2 ^ 2) = 81
    ∧ 3 ^ (2 ^ 3) = 6561 := by
  decide

/-- Die Aufteilung nach `r` in Stufe 6: `255 = 12 + 54 + 108 + 81`. -/
theorem aufteilung_stufe6 : binom 4 1 * 3 ^ 1 = 12 ∧ binom 4 2 * 3 ^ 2 = 54
    ∧ binom 4 3 * 3 ^ 3 = 108 ∧ binom 4 4 * 3 ^ 4 = 81 := by
  decide

end QSFormal.Kopienturm
