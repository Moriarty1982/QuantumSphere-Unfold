import QSFormal.Kopienturm.Chi

/-!
# H639, Teile 3 und 6 des Satzes: der Abschluss in den Komponenten, die Produktregel

Über einem Körper `F` mit `h = 1/2` und `w = √3`.
-/

namespace QSFormal.Kopienturm
open Lean Grind

/-- `χ` ist injektiv. -/
private theorem chi_inj {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    {v w : CD F (j+1)} (e : chi j v = chi j w) : v = w := by
  rw [← chiInv_chi h2 j v, e, chiInv_chi h2 j w]

private theorem komponente_abschluss {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (μ : F)
    (c : Cx F) : Cx.tw c c = Cx.skal μ c ↔ Zulaessig c.re c.im μ := by
  constructor
  · intro e
    exact zulaessig_von c.re c.im μ _ _ rfl rfl (congrArg Cx.re e) (congrArg Cx.im e)
  · intro hz
    have h41 : (4 : F) * (h * h) = 1 := by grind
    have h4 : (4 : F) ≠ 0 := by intro e; rw [e] at h41; grind
    have := L4_umkehr c.re c.im μ h4 hz
    apply Cx.ext <;> simp only [Cx.tw, Cx.quer, Cx.skal, Cx.mul_re, Cx.mul_im] <;> grind

private theorem tupel_abschluss {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (μ : F) :
    ∀ (j : Nat) (z : CD (Cx F) j), komp2 Cx.tw j z z = komp (Cx.skal μ) j z
      ↔ Alle (fun c : Cx F => Zulaessig c.re c.im μ) j z := by
  intro j
  induction j with
  | zero => intro z; exact komponente_abschluss h2 μ z
  | succ j ih =>
    intro z
    obtain ⟨z1, z2⟩ := z
    show ((komp2 Cx.tw j z1 z1, komp2 Cx.tw j z2 z2) : CD (Cx F) j × CD (Cx F) j)
          = (komp (Cx.skal μ) j z1, komp (Cx.skal μ) j z2)
        ↔ Alle (fun c : Cx F => Zulaessig c.re c.im μ) j z1
          ∧ Alle (fun c : Cx F => Zulaessig c.re c.im μ) j z2
    rw [Prod.mk.injEq, ih z1, ih z2]

/-- **Teil 3, zweite Äquivalenz**: `M(v, v) = μ v` genau dann, wenn jede Komponente
`χ_σ(v) = a + i b` zulässig ist (`b = 0` und `a ∈ {0, μ}`, oder `2a = −μ` und `4b² = 3μ²`). -/
theorem abschluss_komponenten {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) (μ : F) :
    dirMul (j+1) v v = smul (j+1) μ v
      ↔ Alle (fun z : Cx F => Zulaessig z.re z.im μ) j (chi j v) := by
  rw [← tupel_abschluss h2 μ j (chi j v), ← chi_dirMul, ← chi_smul]
  exact ⟨fun e => congrArg (chi j) e, fun e => chi_inj h2 j e⟩

/-- Zulässig heißt: die Komponente ist `μ · t` mit `t ∈ {0, 1, ω, ω̄}`. -/
theorem zulaessig_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (z : Cx F) (μ : F) :
    Zulaessig z.re z.im μ ↔ ∃ t : T4, z = wert h w μ t := by
  constructor
  · rintro (⟨hb, ha | ha⟩ | ⟨ha, hb⟩)
    · exact ⟨.null, by apply Cx.ext <;> simp only [wert] <;> assumption⟩
    · exact ⟨.eins, by apply Cx.ext <;> simp only [wert] <;> assumption⟩
    · have hre : z.re = -(h * μ) := by grind
      have hfak : (z.im - h * w * μ) * (z.im + h * w * μ) = 0 := by grind
      have hor : z.im - h * w * μ = 0 ∨ z.im + h * w * μ = 0 := by grind
      rcases hor with him | him
      · exact ⟨.om, by apply Cx.ext <;> simp only [wert] <;> grind⟩
      · exact ⟨.omq, by apply Cx.ext <;> simp only [wert] <;> grind⟩
  · rintro ⟨t, rfl⟩
    unfold Zulaessig
    cases t <;> simp only [wert]
    · exact Or.inl ⟨trivial, Or.inl trivial⟩
    · exact Or.inl ⟨trivial, Or.inr trivial⟩
    · exact Or.inr ⟨by grind, by grind⟩
    · exact Or.inr ⟨by grind, by grind⟩

/-- Die vier Werte sind für `μ ≠ 0` und `3 ≠ 0` paarweise verschieden. -/
theorem wert_inj {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (hμ : μ ≠ 0) (s t : T4) :
    wert h w μ s = wert h w μ t → s = t := by
  intro hst
  have hr := congrArg Cx.re hst
  have hi := congrArg Cx.im hst
  have hw0 : w ≠ 0 := by grind
  have hh0 : h ≠ 0 := by grind
  have hhμ : h * μ ≠ 0 := by grind
  have hhwμ : h * w * μ ≠ 0 := by
    have : h * w ≠ 0 := by grind
    grind
  cases s <;> cases t <;> first
    | rfl
    | (exfalso; simp only [wert] at hr hi; grind)

/-- `χ` der Lösung zum Tupel `t` ist das Tupel der Werte. -/
theorem chi_loesung {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1) (j : Nat)
    (t : CD T4 j) : chi j (loesung h w μ j t) = komp (wert h w μ) j t := by
  exact chi_chiInv h2 j _

private theorem wert_quadrat {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (t : T4) :
    Cx.tw (wert h w μ t) (wert h w μ t) = Cx.skal μ (wert h w μ t) := by
  cases t <;> apply Cx.ext <;>
    simp only [wert, Cx.tw, Cx.quer, Cx.skal, Cx.mul_re, Cx.mul_im] <;> grind

private theorem tupel_quadrat {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) : ∀ (j : Nat) (t : CD T4 j),
    komp2 Cx.tw j (komp (wert h w μ) j t) (komp (wert h w μ) j t)
      = komp (Cx.skal μ) j (komp (wert h w μ) j t) := by
  intro j
  induction j with
  | zero => intro t; exact wert_quadrat h2 hw t
  | succ j ih =>
    intro t
    obtain ⟨t1, t2⟩ := t
    exact Prod.ext (ih t1) (ih t2)

/-- Jede Lösung erfüllt `M(u, u) = μ u`. -/
theorem loesung_gleichung {F : Type} [Field F] {h w μ : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (j : Nat) (t : CD T4 j) :
    dirMul (j+1) (loesung h w μ j t) (loesung h w μ j t)
      = smul (j+1) μ (loesung h w μ j t) := by
  apply chi_inj h2 j
  rw [chi_dirMul, chi_smul, chi_loesung h2]
  exact tupel_quadrat h2 hw j t

private theorem tupel_null {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) :
    ∀ (j : Nat) (z : CD (Cx F) j), Alle (fun c : Cx F => Zulaessig c.re c.im 0) j z
      → komp (Cx.skal 0) j z = z := by
  intro j
  induction j with
  | zero =>
    intro z hz
    change Zulaessig (Cx.re z) (Cx.im z) 0 at hz
    have h41 : (4 : F) * (h * h) = 1 := by grind
    have h4 : (4 : F) ≠ 0 := by intro e; rw [e] at h41; grind
    have h0 : Cx.re z = 0 ∧ Cx.im z = 0 := by
      rcases hz with ⟨hb, ha | ha⟩ | ⟨ha, hb⟩
      · exact ⟨ha, hb⟩
      · exact ⟨ha, hb⟩
      · have hb2 : Cx.im z * Cx.im z = 0 := by grind
        exact ⟨by grind, by grind⟩
    obtain ⟨hre, him⟩ := h0
    show Cx.skal 0 (z : Cx F) = z
    apply Cx.ext <;> simp only [Cx.skal] <;> grind
  | succ j ih =>
    intro z hz
    obtain ⟨z1, z2⟩ := z
    exact Prod.ext (ih z1 hz.1) (ih z2 hz.2)

/-- Aus `M(v, v) = 0` folgt `v = 0`. -/
theorem dirMul_selbst_null {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) : dirMul (j+1) v v = null (j+1) → v = null (j+1) := by
  intro hv
  have hnull : null (α := F) (j+1) = smul (j+1) 0 v := by cd_linear
  have hz := (abschluss_komponenten h2 j v 0).1 (hv.trans hnull)
  rw [hnull]
  apply chi_inj h2 j
  rw [chi_smul, tupel_null h2 j _ hz]

private theorem komponente_produkt {F : Type} [CommRing F] (c d : Cx F)
    (hc : Cx.tw c c = c) (hd : Cx.tw d d = d) :
    Cx.tw (Cx.tw c d) (Cx.tw c d) = Cx.tw c d := by
  have hcr := congrArg Cx.re hc
  have hci := congrArg Cx.im hc
  have hdr := congrArg Cx.re hd
  have hdi := congrArg Cx.im hd
  simp only [Cx.tw, Cx.quer, Cx.mul_re, Cx.mul_im] at hcr hci hdr hdi
  apply Cx.ext <;> simp only [Cx.tw, Cx.quer, Cx.mul_re, Cx.mul_im] <;> grind

private theorem tupel_produkt {F : Type} [CommRing F] : ∀ (j : Nat) (z z' : CD (Cx F) j),
    komp2 Cx.tw j z z = z → komp2 Cx.tw j z' z' = z' →
    komp2 Cx.tw j (komp2 Cx.tw j z z') (komp2 Cx.tw j z z') = komp2 Cx.tw j z z' := by
  intro j
  induction j with
  | zero => intro z z' hz hz'; exact komponente_produkt z z' hz hz'
  | succ j ih =>
    intro z z' hz hz'
    obtain ⟨z1, z2⟩ := z
    obtain ⟨y1, y2⟩ := z'
    exact Prod.ext (ih z1 y1 (congrArg Prod.fst hz) (congrArg Prod.fst hz'))
      (ih z2 y2 (congrArg Prod.snd hz) (congrArg Prod.snd hz'))

/-- **Teil 6, Produktregel**: die Idempotente von `M_n` (mit der Null) sind unter `M_n`
abgeschlossen. -/
theorem produktregel {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (u u' : CD F (j+1)) (hu : dirMul (j+1) u u = u) (hu' : dirMul (j+1) u' u' = u') :
    dirMul (j+1) (dirMul (j+1) u u') (dirMul (j+1) u u') = dirMul (j+1) u u' := by
  have hz := congrArg (chi j) hu
  have hz' := congrArg (chi j) hu'
  rw [chi_dirMul] at hz hz'
  apply chi_inj h2 j
  rw [chi_dirMul, chi_dirMul]
  exact tupel_produkt j _ _ hz hz'

private theorem wert_stern {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (a b : T4) : Cx.tw (wert h w 1 a) (wert h w 1 b) = wert h w 1 (stern a b) := by
  cases a <;> cases b <;> apply Cx.ext <;>
    simp only [stern, wert, Cx.tw, Cx.quer, Cx.mul_re, Cx.mul_im] <;> grind

private theorem tupel_stern {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) :
    ∀ (j : Nat) (s t : CD T4 j),
    komp2 Cx.tw j (komp (wert h w 1) j s) (komp (wert h w 1) j t)
      = komp (wert h w 1) j (komp2 stern j s t) := by
  intro j
  induction j with
  | zero => intro s t; exact wert_stern h2 hw s t
  | succ j ih =>
    intro s t
    obtain ⟨s1, s2⟩ := s
    obtain ⟨t1, t2⟩ := t
    exact Prod.ext (ih s1 t1) (ih s2 t2)

/-- **Teil 6, ausgeschrieben**: das Richtungsprodukt zweier Lösungen ist die Lösung zum
komponentenweise verknüpften Tupel, `M(u_s, u_t) = u_{s ⋆ t}` mit `s ⋆ t = conj(s t)`.
Für Stufe 4 (`j = 0`) ist das die ℤ₃-Regel `M(u_a, u_b) = u_{−(a+b)}`. -/
theorem produkt_tupel {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (s t : CD T4 j) :
    dirMul (j+1) (loesung h w 1 j s) (loesung h w 1 j t)
      = loesung h w 1 j (komp2 stern j s t) := by
  apply chi_inj h2 j
  rw [chi_dirMul, chi_loesung h2, chi_loesung h2, chi_loesung h2]
  exact tupel_stern h2 hw j s t

end QSFormal.Kopienturm
