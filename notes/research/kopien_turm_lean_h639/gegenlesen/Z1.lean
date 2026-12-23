import QSFormal.Kopienturm.Gesamt
namespace QSFormal.Kopienturm
open Lean Grind
attribute [local instance] Semiring.natCast

/-! Vorgeschlagene Zusatzaussagen (nur typgeprüft) -/
theorem kern_add_links {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k (add k u v) w = add k (kern k u w) (kern k v w) := by
  sorry
theorem kern_add_rechts {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k u (add k v w) = add k (kern k u v) (kern k u w) := by
  sorry
theorem kern_smul_links {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k (smul k c v) w = smul k c (kern k v w) := by
  sorry
theorem kern_smul_rechts {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k v (smul k c w) = smul k c (kern k v w) := by
  sorry

theorem kreuz_im {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    sub 3 (mul 3 p q) (mul 3 q p) = smul 3 2 (imO (mul 3 p q)) := by
  sorry

theorem kopien_nach_r {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j r : Nat) :
    (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).length
        = binom (2 ^ j) r * 3 ^ r
      ∧ (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).Nodup
      ∧ ∀ u : CD F (j+1),
          u ∈ ((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)
            ↔ dirMul (j+1) u u = u
              ∧ summe (α := Nat) j
                  (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (chi j u)) = r := by
  sorry

theorem el_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (a b : F) (p q : CD F 3) :
    add (k+3) (el k u a p) (el k u b q) = el k u (a + b) (add 3 p q) := by
  sorry
theorem el_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c a : F) (p : CD F 3) :
    smul (k+3) c (el k u a p) = el k u (c * a) (smul 3 c p) := by
  sorry
theorem einb_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (x y : CD F 3) :
    einb k u (add 3 x y) = add (k+3) (einb k u x) (einb k u y) := by
  sorry
theorem einb_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c : F) (x : CD F 3) :
    einb k u (smul 3 c x) = smul (k+3) c (einb k u x) := by
  sorry

theorem iso_iff_gleiches_r {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j) :
    (∃ φ : CD F (j+1+3) → CD F (j+1+3),
        (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ (add (j+1+3) x y) = add (j+1+3) (φ x) (φ y))
        ∧ (∀ (c : F) x, InO (j+1) (loesung h w 1 j t) x →
          φ (smul (j+1+3) c x) = smul (j+1+3) c (φ x))
        ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ (mul (j+1+3) x y) = mul (j+1+3) (φ x) (φ y))
        ∧ (∀ x, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t') (φ x))
        ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ x = φ y → x = y)
        ∧ (∀ y, InO (j+1) (loesung h w 1 j t') y →
          ∃ x, InO (j+1) (loesung h w 1 j t) x ∧ φ x = y))
      ↔ anzahlNN j t = anzahlNN j t' := by
  sorry

/-! Ableitbarkeit: diese Aussagen folgen allein aus den 84 Zielaussagen -/
theorem smul_eins {F : Type} [CommRing F] (n : Nat) (x : CD F n) : smul n 1 x = x := by cd_linear
theorem smul_nul {F : Type} [CommRing F] (n : Nat) (x : CD F n) : smul n 0 x = null n := by cd_linear

/-- Teil 3, zweite Äquivalenz in der Form des Satzes (μ ≠ 0). -/
theorem teil3 {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) (hv : v ≠ null (j+1)) :
    (∃ μ : F, dirMul (j+1) v v = smul (j+1) μ v)
      ↔ ∃ μ : F, μ ≠ 0 ∧ Alle (fun z : Cx F => Zulaessig z.re z.im μ) j (chi j v) := by
  constructor
  · rintro ⟨μ, hM⟩
    refine ⟨μ, ?_, (abschluss_komponenten h2 j v μ).1 hM⟩
    intro h0; subst h0
    exact hv (dirMul_selbst_null h2 j v (by rw [hM, smul_nul]))
  · rintro ⟨μ, _, hA⟩
    exact ⟨μ, (abschluss_komponenten h2 j v μ).2 hA⟩

/-- Jeder Eintrag gibt eine Kopie. -/
theorem eintrag_kopie {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (u : CD F (j+1)) (hu : u ∈ loesungen h w 1 j) :
    u ≠ null (j+1) ∧ ∀ x y : CD F (j+1+3), InO (j+1) u x → InO (j+1) u y →
      InO (j+1) u (mul (j+1+3) x y) := by
  have h1 : (1 : F) ≠ 0 := by grind
  have hu0 := ((mem_loesungen h2 hw h3 h1 j u).1 hu).1
  exact ⟨hu0, (kopien_genau h2 hw h3 j u hu0).2 ⟨u, hu, 1, h1, (smul_eins _ u).symm⟩⟩

/-- Jede Kopie ist als Teilraum O_u für genau einen Eintrag u. -/
theorem kopien_bijektion {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (hv : v ≠ null (j+1))
    (hab : ∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y)) :
    ∃ u ∈ loesungen h w 1 j, (∀ x : CD F (j+1+3), InO (j+1) v x ↔ InO (j+1) u x)
      ∧ ∀ u' ∈ loesungen h w 1 j, (∀ x : CD F (j+1+3), InO (j+1) v x ↔ InO (j+1) u' x) → u' = u := by
  obtain ⟨u, hu, c, hc, rfl⟩ := (kopien_genau h2 hw h3 j v hv).1 hab
  refine ⟨u, hu, fun x => InO_skal _ u c hc x, ?_⟩
  intro u' hu' hgl
  have hu0 := (eintrag_kopie h2 hw h3 j u' hu').1
  obtain ⟨d, _, hd⟩ := InO_gerade (j+1) u' u hu0
    (fun x hx => (InO_skal _ u c hc x).1 ((hgl x).2 hx))
  exact idempotent_eindeutig h2 hw h3 j u u' hu hu' d hd

/-- 3^R-Liste liegt in der Liste aller Lösungen. -/
theorem okt_teil {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (u : CD F (j+1)) (hu : u ∈ oktonionische h w 1 j) :
    u ∈ loesungen h w 1 j := by
  have h1 : (1 : F) ≠ 0 := by grind
  obtain ⟨t, ht, rfl⟩ := (mem_oktonionische j u).1 hu
  refine (mem_loesungen h2 hw h3 h1 j _).2 ⟨?_, loesung_gleichung h2 hw j t⟩
  intro h0
  have := (anzahlNN_null j t).2 ((loesung_null_iff h2 h1 j t).1 h0)
  have := Nat.two_pow_pos j
  omega

/-- Voraussetzungen von iso_nur_gleiches_r sind erfüllbar (φ = id). -/
example {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0) (j : Nat) (t : CD T4 j) (ht : t ≠ nullT j) :
    anzahlNN j t = anzahlNN j t :=
  iso_nur_gleiches_r h2 hw hchar j t t ht ht id (fun _ _ _ _ => rfl) (fun _ _ _ => rfl)
    (fun _ _ _ _ => rfl) (fun _ h => h) (fun _ _ _ _ h => h) (fun y hy => ⟨y, hy, rfl⟩)
end QSFormal.Kopienturm
