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

/-! ### Hilfssätze -/

private theorem komp_inj {β γ : Type} (f : β → γ) (hf : ∀ a b, f a = f b → a = b) :
    ∀ (j : Nat) (s t : CD β j), komp f j s = komp f j t → s = t
  | 0, s, t, h => hf s t h
  | j+1, s, t, h =>
    Prod.ext (komp_inj f hf j s.1 t.1 (congrArg Prod.fst h))
      (komp_inj f hf j s.2 t.2 (congrArg Prod.snd h))

private theorem null_malI {F : Type} [Field F] (h w μ : F) :
    ∀ j : Nat,
      add j (komp (wert h w μ) j (nullT j)) (komp Cx.malI j (komp (wert h w μ) j (nullT j)))
          = komp (wert h w μ) j (nullT j)
        ∧ sub j (komp (wert h w μ) j (nullT j)) (komp Cx.malI j (komp (wert h w μ) j (nullT j)))
          = komp (wert h w μ) j (nullT j)
  | 0 => by
    constructor
    · show (⟨0, 0⟩ : Cx F) + Cx.malI ⟨0, 0⟩ = ⟨0, 0⟩
      apply Cx.ext <;> simp only [Cx.add_re, Cx.add_im, Cx.malI] <;> grind
    · show (⟨0, 0⟩ : Cx F) - Cx.malI ⟨0, 0⟩ = ⟨0, 0⟩
      apply Cx.ext <;> simp only [Cx.sub_re, Cx.sub_im, Cx.malI] <;> grind
  | j+1 =>
    ⟨Prod.ext (null_malI h w μ j).1 (null_malI h w μ j).1,
     Prod.ext (null_malI h w μ j).2 (null_malI h w μ j).2⟩

private theorem chi_null {F : Type} [Field F] (h w μ : F) :
    ∀ j : Nat, chi j (null (j+1)) = komp (wert h w μ) j (nullT j)
  | 0 => rfl
  | j+1 => by
    show (add j (chi j (null (j+1))) (komp Cx.malI j (chi j (null (j+1)))),
          sub j (chi j (null (j+1))) (komp Cx.malI j (chi j (null (j+1)))))
        = (komp (wert h w μ) j (nullT j), komp (wert h w μ) j (nullT j))
    rw [chi_null h w μ j, (null_malI h w μ j).1, (null_malI h w μ j).2]

private theorem komp_wert_null {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hμ : μ ≠ 0) :
    ∀ (j : Nat) (t : CD T4 j),
      komp (wert h w μ) j t = komp (wert h w μ) j (nullT j) → t = nullT j
  | 0, t, e => by
    have hh : h * μ ≠ 0 := by grind
    have e' : wert h w μ t = ⟨0, 0⟩ := e
    cases t with
    | null => rfl
    | eins =>
      have : μ = 0 := congrArg Cx.re e'
      exact absurd this hμ
    | om =>
      have : -(h * μ) = 0 := congrArg Cx.re e'
      exact absurd (show h * μ = 0 by grind) hh
    | omq =>
      have : -(h * μ) = 0 := congrArg Cx.re e'
      exact absurd (show h * μ = 0 by grind) hh
  | j+1, t, e =>
    Prod.ext (komp_wert_null h2 hμ j t.1 (congrArg Prod.fst e))
      (komp_wert_null h2 hμ j t.2 (congrArg Prod.snd e))

private theorem tupel_von_zulaessig {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) :
    ∀ (j : Nat) (z : CD (Cx F) j), Alle (fun z : Cx F => Zulaessig z.re z.im μ) j z →
      ∃ t : CD T4 j, z = komp (wert h w μ) j t
  | 0, z, hz => (zulaessig_iff h2 hw z μ).1 hz
  | j+1, z, hz => by
    obtain ⟨a, ha⟩ := tupel_von_zulaessig h2 hw j z.1 hz.1
    obtain ⟨b, hb⟩ := tupel_von_zulaessig h2 hw j z.2 hz.2
    exact ⟨(a, b), Prod.ext ha hb⟩

private theorem smul_smul_cd {F : Type} [CommRing F] (n : Nat) (c d : F) (x : CD F n) :
    smul n c (smul n d x) = smul n (c * d) x := by
  cd_linear

private theorem smul_one_cd {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n (1 : F) x = x := by
  cd_linear

private theorem smul_zero_cd {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n (0 : F) x = null n := by
  cd_linear

private theorem smul_null_cd {F : Type} [CommRing F] (n : Nat) (c : F) :
    smul n c (null n) = null n := by
  cd_linear

private theorem dirMul_smul_smul {F : Type} [CommRing F] (k : Nat) (c : F) (v : CD F k) :
    dirMul k (smul k c v) (smul k c v) = smul k (c * c) (dirMul k v v) := by
  rw [dirMul_smul, dirMul_symm k v (smul k c v), dirMul_smul, smul_smul_cd]

private theorem summe_betrag {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3) :
    ∀ (j : Nat) (t : CD T4 j),
      summe j (komp Cx.betragQ j (komp (wert h w μ) j t))
        = ((anzahlNN j t : Nat) : F) * (μ * μ)
  | 0, t => by
    show Cx.betragQ (wert h w μ t) = ((gewicht t : Nat) : F) * (μ * μ)
    cases t <;> simp only [wert, gewicht, Cx.betragQ, Semiring.natCast_zero,
      Semiring.natCast_one] <;> grind
  | j+1, t => by
    show summe j (komp Cx.betragQ j (komp (wert h w μ) j t.1))
          + summe j (komp Cx.betragQ j (komp (wert h w μ) j t.2))
        = ((anzahlNN j t.1 + anzahlNN j t.2 : Nat) : F) * (μ * μ)
    rw [summe_betrag h2 hw j t.1, summe_betrag h2 hw j t.2, Semiring.natCast_add,
      Semiring.right_distrib]

/-- Die Lösung ist genau für das Nulltupel der Nullvektor. -/
theorem loesung_null_iff {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hμ : μ ≠ 0)
    (j : Nat) (t : CD T4 j) : loesung h w μ j t = null (j+1) ↔ t = nullT j := by
  constructor
  · intro e
    have e' := congrArg (chi j) e
    rw [chi_loesung h2, chi_null h w μ] at e'
    exact komp_wert_null h2 hμ j t e'
  · intro e
    subst e
    show chiInv h j (komp (wert h w μ) j (nullT j)) = null (j+1)
    rw [← chi_null h w μ j, chiInv_chi h2]

/-- Verschiedene Tupel geben verschiedene Lösungen. -/
theorem loesung_inj {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) (s t : CD T4 j) :
    loesung h w μ j s = loesung h w μ j t → s = t := by
  intro e
  have e' := congrArg (chi j) e
  rw [chi_loesung h2, chi_loesung h2] at e'
  exact komp_inj _ (wert_inj h2 hw h3 hμ) j s t e'

/-- **Zählung**: die Liste der Lösungen hat `4^R − 1` Einträge. -/
theorem loesungen_length {F : Type} [Field F] {h w μ : F} (j : Nat) :
    (loesungen h w μ j).length = 4 ^ (2 ^ j) - 1 := by
  unfold loesungen
  rw [List.length_map, List.length_erase_of_mem (alle_vollstaendig j (nullT j)), alle_length]

/-- Die Liste der Lösungen enthält keinen Eintrag doppelt. -/
theorem loesungen_nodup {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) : (loesungen h w μ j).Nodup := by
  unfold loesungen
  exact List.Pairwise.map (R := (· ≠ ·)) _ (fun a b hab e => hab (loesung_inj h2 hw h3 hμ j a b e))
    ((alle_nodup j).erase (nullT j))

/-- **Vollständigkeit**: die Liste enthält genau die `u ≠ 0` mit `M(u, u) = μ u`. -/
theorem mem_loesungen {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) (u : CD F (j+1)) :
    u ∈ loesungen h w μ j ↔ (u ≠ null (j+1) ∧ dirMul (j+1) u u = smul (j+1) μ u) := by
  unfold loesungen
  rw [List.mem_map]
  constructor
  · rintro ⟨t, ht, rfl⟩
    have ht' : t ≠ nullT j := ((alle_nodup j).mem_erase_iff.1 ht).1
    exact ⟨fun e => ht' ((loesung_null_iff h2 hμ j t).1 e), loesung_gleichung h2 hw j t⟩
  · rintro ⟨hu, hM⟩
    obtain ⟨t, ht⟩ := tupel_von_zulaessig h2 hw j (chi j u) ((abschluss_komponenten h2 j u μ).1 hM)
    have e : loesung h w μ j t = u := by
      show chiInv h j (komp (wert h w μ) j t) = u
      rw [← ht, chiInv_chi h2]
    refine ⟨t, (alle_nodup j).mem_erase_iff.2 ⟨?_, alle_vollstaendig j t⟩, e⟩
    intro hn
    exact hu (e.symm.trans ((loesung_null_iff h2 hμ j t).2 hn))

/-- Jede abgeschlossene Gerade enthält ein Idempotent der Liste (`μ = 1`). -/
theorem gerade_hat_idempotent {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (hv : v ≠ null (j+1))
    (hM : ∃ μ : F, dirMul (j+1) v v = smul (j+1) μ v) :
    ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u := by
  obtain ⟨μ, hμv⟩ := hM
  have hμ : μ ≠ 0 := by
    intro e
    rw [e, smul_zero_cd] at hμv
    exact hv (dirMul_selbst_null h2 j v hμv)
  have hinv : μ * μ⁻¹ = 1 := Field.mul_inv_cancel hμ
  have hv' : v = smul (j+1) μ (smul (j+1) μ⁻¹ v) := by
    rw [smul_smul_cd, hinv, smul_one_cd]
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  refine ⟨smul (j+1) μ⁻¹ v, (mem_loesungen h2 hw h3 h1 j _).2 ⟨?_, ?_⟩, μ, hμ, hv'⟩
  · intro e
    rw [e, smul_null_cd] at hv'
    exact hv hv'
  · have hc : μ⁻¹ * μ⁻¹ * μ = 1 * μ⁻¹ := by grind
    rw [dirMul_smul_smul, hμv, smul_smul_cd, smul_smul_cd, hc]

/-- Jede Gerade enthält höchstens ein Idempotent der Liste. -/
theorem idempotent_eindeutig {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j : Nat) (u u' : CD F (j+1))
    (hu : u ∈ loesungen h w 1 j) (hu' : u' ∈ loesungen h w 1 j) (c : F)
    (hc : u' = smul (j+1) c u) : u' = u := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  obtain ⟨hn, hM⟩ := (mem_loesungen h2 hw h3 h1 j u).1 hu
  obtain ⟨hn', hM'⟩ := (mem_loesungen h2 hw h3 h1 j u').1 hu'
  rw [smul_one_cd] at hM hM'
  have hcc : smul (j+1) (c * c) u = smul (j+1) c u := by
    rw [hc, dirMul_smul_smul, hM] at hM'
    exact hM'
  have hc0 : c ≠ 0 := by
    intro e
    rw [e, smul_zero_cd] at hc
    exact hn' hc
  have hc1 : c = 1 := by
    apply Classical.byContradiction
    intro hne
    apply hn
    apply koord_ext
    intro i _
    have hk := congrArg (fun x => koord (j+1) x i) hcc
    simp only [koord_smul] at hk
    rw [koord_null]
    have hd : c * c - c ≠ 0 := by
      intro e
      have : c * (c - 1) = 0 := by grind
      rcases Field.of_mul_eq_zero this with h0 | h0
      · exact hc0 h0
      · exact hne (by grind)
    have hz : (c * c - c) * koord (j+1) u i = 0 := by grind
    rcases Field.of_mul_eq_zero hz with h0 | h0
    · exact absurd h0 hd
    · exact h0
  rw [hc, hc1, smul_one_cd]

/-- **Teile 3 und 4 zusammen**: für `v ≠ 0` ist `O_v` genau dann unter dem wirklichen
Produkt abgeschlossen, wenn `v` ein Vielfaches ≠ 0 eines der `4^R − 1` Idempotente ist. -/
theorem kopien_genau {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (hv : v ≠ null (j+1)) :
    (∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y))
      ↔ ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u := by
  rw [abschluss_wirklich]
  constructor
  · intro hM
    exact gerade_hat_idempotent h2 hw h3 j v hv hM
  · rintro ⟨u, hu, c, _, e⟩
    have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
    obtain ⟨_, hM⟩ := (mem_loesungen h2 hw h3 h1 j u).1 hu
    refine ⟨c, ?_⟩
    rw [e, dirMul_smul_smul, hM, smul_smul_cd, smul_smul_cd, Semiring.mul_one]

/-- **Teil 5, `λ² = R/r`**: `R |u|² = r μ²` für die Lösung zum Tupel mit `r` Komponenten ≠ 0. -/
theorem loesung_norm {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (t : CD T4 j) :
    (2 : F) ^ j * dot (j+1) (loesung h w μ j t) (loesung h w μ j t)
      = ((anzahlNN j t : Nat) : F) * (μ * μ) := by
  rw [← chi_norm, chi_loesung h2, summe_betrag h2 hw]

/-- Es gibt `3^R` Lösungen mit `r = R`. -/
theorem oktonionische_length {F : Type} [Field F] {h w μ : F} (j : Nat) :
    (oktonionische h w μ j).length = 3 ^ (2 ^ j) := by
  unfold oktonionische
  rw [List.length_map, alleNN_length]

theorem oktonionische_nodup {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (j : Nat) :
    (oktonionische h w μ j).Nodup := by
  unfold oktonionische
  exact List.Pairwise.map (R := (· ≠ ·)) _ (fun a b hab e => hab (loesung_inj h2 hw h3 hμ j a b e))
    (alleNN_nodup j)

/-- Die Liste `oktonionische` enthält genau die Lösungen mit `r = R`. -/
theorem mem_oktonionische {F : Type} [Field F] {h w μ : F} (j : Nat) (u : CD F (j+1)) :
    u ∈ oktonionische h w μ j ↔ ∃ t : CD T4 j, anzahlNN j t = 2 ^ j ∧ u = loesung h w μ j t := by
  unfold oktonionische
  rw [List.mem_map]
  constructor
  · rintro ⟨t, ht, e⟩
    exact ⟨t, (mem_alleNN j t).1 ht, e.symm⟩
  · rintro ⟨t, ht, e⟩
    exact ⟨t, (mem_alleNN j t).2 ht, e.symm⟩

/-- **Zählsatz.** Über jedem Körper mit `1/2`, `√3` und `3 ≠ 0`, in jeder Stufe `n = j + 4`
(`R = 2^j`): die Liste der Idempotente hat `4^R − 1` paarweise verschiedene Einträge; für
`v ≠ 0` ist `O_v` genau dann abgeschlossen, wenn `v` ein Vielfaches ≠ 0 eines Eintrags ist;
und zwei Einträge auf derselben Geraden sind gleich. Die abgeschlossenen Geraden entsprechen
also eineindeutig den Einträgen der Liste. Dass damit auch die Kopien als Teilräume `O_v`
eineindeutig den Einträgen entsprechen (genau `4^R − 1` Kopien), braucht zusätzlich `InO_gerade`
und `InO_skal` und steht in `kopien_bijektion` (Datei `Ergaenzung.lean`). -/
theorem zaehlsatz {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) :
    (loesungen h w 1 j).length = 4 ^ (2 ^ j) - 1
      ∧ (loesungen h w 1 j).Nodup
      ∧ (∀ v : CD F (j+1), v ≠ null (j+1) →
          ((∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y))
            ↔ ∃ u ∈ loesungen h w 1 j, ∃ c : F, c ≠ 0 ∧ v = smul (j+1) c u))
      ∧ (∀ u ∈ loesungen h w 1 j, ∀ u' ∈ loesungen h w 1 j, ∀ c : F,
          u' = smul (j+1) c u → u' = u) := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  exact ⟨loesungen_length j, loesungen_nodup h2 hw h3 h1 j,
    fun v hv => kopien_genau h2 hw h3 j v hv,
    fun u hu u' hu' c hc => idempotent_eindeutig h2 hw h3 j u u' hu hu' c hc⟩

end QSFormal.Kopienturm
