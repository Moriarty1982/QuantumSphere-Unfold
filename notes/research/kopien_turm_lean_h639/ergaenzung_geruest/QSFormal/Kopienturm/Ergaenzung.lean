import QSFormal.Kopienturm.Gesamt

/-!
# H639, nach der Vorab-Notiz ergänzt: Aussagen aus dem Gegenlesen (Kriterium c)

Das unabhängige Gegenlesen der 84 Zielaussagen gegen den Satz aus Runde v5-r155 hat vier Lücken
benannt. Die Aussagen dieser Datei schließen sie. Sie gehören nicht zu den 84 vorab
festgeschriebenen Aussagen und werden als „nach der Vorab-Notiz ergänzt“ geführt.

* Lücke 1 (Teil 1): `K_n` ist bilinear (`kern_add_links`, `kern_add_rechts`, `kern_smul_links`,
  `kern_smul_rechts`).
* Lücke 2 (Teil 1): `Im(p q) = p × q = ½(p q − q p)` für imaginäre Oktonionen (`kreuz_im`).
* Lücke 3 (Teile 4 und 5): die Aufteilung nach `r` für die Idempotente selbst, mit `r` als Zahl
  der Komponenten ≠ 0 von `χ(u)` (`kopien_nach_r`).
* Lücke 4 (Teil 5): die Abbildungen `x ↦ Re x + Im x ⊗ u` und `a + p ⊗ u ↦ a + p ⊗ u'` sind linear
  (`el_add`, `el_smul`, `einb_add`, `einb_smul`); „isomorph genau bei gleichem `r`“ mit einem
  Begriff von Isomorphie in beiden Richtungen (`iso_iff_gleiches_r`).

Dazu vier Folgerungen aus den Zielaussagen, die das Gegenlesen als Hinweise angeregt hat
(`teil3`, `eintrag_kopie`, `kopien_bijektion`, `okt_teil`), die ℤ₃-Regel der Stufe 4 mit Indizes
(`stern_z3`) und der Zählsatz in einem Stück (`hauptsatz_voll`).
-/

namespace QSFormal.Kopienturm
open Lean Grind

-- Die kanonische Abbildung `Nat → F` eines Halbrings, für die Schreibweise `((n : Nat) : F)`.
attribute [local instance] Semiring.natCast

/-! ## Lücke 1: `K_n` ist bilinear -/

/-- `K_n` ist additiv im ersten Argument. -/
theorem kern_add_links {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k (add k u v) w = add k (kern k u w) (kern k v w) := by
  sorry

/-- `K_n` ist additiv im zweiten Argument. -/
theorem kern_add_rechts {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k u (add k v w) = add k (kern k u v) (kern k u w) := by
  sorry

/-- `K_n` ist homogen im ersten Argument. -/
theorem kern_smul_links {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k (smul k c v) w = smul k c (kern k v w) := by
  sorry

/-- `K_n` ist homogen im zweiten Argument. -/
theorem kern_smul_rechts {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k v (smul k c w) = smul k c (kern k v w) := by
  sorry

/-! ## Lücke 2: `Im(p q) = p × q` -/

/-- Für imaginäre Oktonionen ist `p q − q p = 2 Im(p q)`, also `Im(p q) = ½(p q − q p) = p × q`. -/
theorem kreuz_im {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    sub 3 (mul 3 p q) (mul 3 q p) = smul 3 2 (imO (mul 3 p q)) := by
  sorry

/-! ## Lücke 4, erster Teil: die Koordinaten `(a, p) ↦ a + p ⊗ u` und die Einbettung sind linear -/

/-- `(a, p) ↦ a + p ⊗ u` ist additiv. -/
theorem el_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (a b : F) (p q : CD F 3) :
    add (k+3) (el k u a p) (el k u b q) = el k u (a + b) (add 3 p q) := by
  sorry

/-- `(a, p) ↦ a + p ⊗ u` ist homogen. -/
theorem el_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c a : F) (p : CD F 3) :
    smul (k+3) c (el k u a p) = el k u (c * a) (smul 3 c p) := by
  sorry

/-- Die Einbettung `𝕆 → O_u` ist additiv. -/
theorem einb_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (x y : CD F 3) :
    einb k u (add 3 x y) = add (k+3) (einb k u x) (einb k u y) := by
  sorry

/-- Die Einbettung `𝕆 → O_u` ist homogen. -/
theorem einb_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c : F) (x : CD F 3) :
    einb k u (smul 3 c x) = smul (k+3) c (einb k u x) := by
  sorry

/-! ## Lücke 3: die Aufteilung nach `r` für die Idempotente -/

/-- **Aufteilung nach `r`** (Teile 4 und 5): die Lösungen zu den Tupeln mit genau `r` Zeichen ≠ 0
sind `(R über r) · 3^r` paarweise verschiedene Vektoren, und es sind genau die `u` mit
`M(u, u) = u`, deren `χ(u)` genau `r` Komponenten ≠ 0 hat. Für `r = 0` ist das der Nullvektor
allein, für `r ≥ 1` sind es die Idempotente der Kopien mit genau `r` Komponenten ≠ 0. -/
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

/-! ## Lücke 4, zweiter Teil: isomorph genau bei gleichem `r` -/

/-- **Isomorph genau bei gleichem `r`** (Teil 5, in Charakteristik 0): es gibt genau dann eine
auf `O_u` additive, homogene, multiplikative und injektive Abbildung mit Bild `O_u'`, wenn die
Tupel von `u` und `u'` gleich viele Zeichen ≠ 0 haben. -/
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

/-! ## Folgerungen aus den Zielaussagen (aus dem Gegenlesen übernommen) -/

private theorem smul_eins {F : Type} [CommRing F] (n : Nat) (x : CD F n) : smul n 1 x = x := by
  cd_linear

private theorem smul_nul {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n 0 x = null n := by
  cd_linear

/-- Teil 3, zweite Äquivalenz in der Form des Satzes: `M(v, v) ∈ F v` genau dann, wenn es ein
`μ ≠ 0` gibt, sodass jede Komponente von `χ(v)` in `μ · {0, 1, ω, ω̄}` liegt. -/
theorem teil3 {F : Type} [Field F] {h : F} (h2 : 2 * h = 1) (j : Nat)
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

/-- Jeder Eintrag der Liste gibt eine Kopie: `u ≠ 0`, und `O_u` ist abgeschlossen. -/
theorem eintrag_kopie {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (u : CD F (j+1)) (hu : u ∈ loesungen h w 1 j) :
    u ≠ null (j+1) ∧ ∀ x y : CD F (j+1+3), InO (j+1) u x → InO (j+1) u y →
      InO (j+1) u (mul (j+1+3) x y) := by
  have h1 : (1 : F) ≠ 0 := by grind
  have hu0 := ((mem_loesungen h2 hw h3 h1 j u).1 hu).1
  exact ⟨hu0, (kopien_genau h2 hw h3 j u hu0).2 ⟨u, hu, 1, h1, (smul_eins _ u).symm⟩⟩

/-- **Kopien und Einträge entsprechen einander eineindeutig**: jede Kopie (jeder abgeschlossene
Teilraum `O_v` mit `v ≠ 0`) ist als Teilraum gleich `O_u` für genau einen Eintrag `u` der Liste. -/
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

/-- Die `3^R` Lösungen mit `r = R` liegen in der Liste aller Lösungen. -/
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

/-- **ℤ₃-Regel der Stufe 4** (Teil 6): mit `u_0 = 1`, `u_1 = ω`, `u_2 = ω̄` ist
`u_a ⋆ u_b = u_{−(a+b)}`, Indizes in ℤ₃. Zusammen mit `produkt_tupel` für `j = 0` ist das
`M(u_a, u_b) = u_{−(a+b)}`. -/
theorem stern_z3 :
    ∀ a b : Fin 3,
      stern ((fun i : Fin 3 => if i = 0 then T4.eins else if i = 1 then T4.om else T4.omq) a)
          ((fun i : Fin 3 => if i = 0 then T4.eins else if i = 1 then T4.om else T4.omq) b)
        = (fun i : Fin 3 => if i = 0 then T4.eins else if i = 1 then T4.om else T4.omq)
            (-(a + b)) := by
  sorry

/-! ## Der Zählsatz in einem Stück -/

/-- **Der Zählsatz in einem Stück** (fasst zusammen, ersetzt `hauptsatz` nicht). Es gibt einen
Körper `F` der Charakteristik 0 mit `h = 1/2` und `w = √3`, sodass in jeder Stufe `n = j + 4`
(`R = 2^j`) gilt:

1. die Liste der Idempotente `u ≠ 0` hat `4^R − 1` paarweise verschiedene Einträge;
2. jede Kopie (jeder unter dem Produkt abgeschlossene Teilraum `O_v` mit `v ≠ 0`) ist als
   Teilraum gleich `O_u` für genau einen Eintrag `u`, und jeder Eintrag gibt eine Kopie;
3. für jedes `r` gibt es genau `(R über r) · 3^r` Vektoren `u` mit `M(u, u) = u`, deren `χ(u)`
   genau `r` Komponenten ≠ 0 hat;
4. `O_u` ist genau für `r = R` alternativ;
5. für `r = R` ist `x ↦ Re x + Im x ⊗ u` ein Isomorphismus `𝕆 → O_u` (additiv, homogen,
   multiplikativ, injektiv, mit Bild `O_u`);
6. `O_u` und `O_u'` sind genau bei gleichem `r` isomorph (linear, multiplikativ, bijektiv);
7. Produktregel: `M(u_s, u_t) = u_{s ⋆ t}` mit `s ⋆ t = conj(s t)` komponentenweise. -/
theorem hauptsatz_voll :
    ∃ (F : Type) (_ : Field F) (h w : F),
      2 * h = 1 ∧ w * w = 3
      ∧ (∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
      ∧ ∀ j : Nat,
          -- 1
          ((loesungen h w 1 j).length = 4 ^ (2 ^ j) - 1 ∧ (loesungen h w 1 j).Nodup)
          -- 2
          ∧ (∀ v : CD F (j+1), v ≠ null (j+1) →
              (∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y →
                InO (j+1) v (mul (j+1+3) x y)) →
              ∃ u ∈ loesungen h w 1 j, (∀ x : CD F (j+1+3), InO (j+1) v x ↔ InO (j+1) u x)
                ∧ ∀ u' ∈ loesungen h w 1 j,
                    (∀ x : CD F (j+1+3), InO (j+1) v x ↔ InO (j+1) u' x) → u' = u)
          ∧ (∀ u ∈ loesungen h w 1 j, u ≠ null (j+1)
              ∧ ∀ x y : CD F (j+1+3), InO (j+1) u x → InO (j+1) u y →
                  InO (j+1) u (mul (j+1+3) x y))
          -- 3
          ∧ (∀ [DecidableEq F] (r : Nat),
              (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).length
                  = binom (2 ^ j) r * 3 ^ r
                ∧ (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).Nodup
                ∧ ∀ u : CD F (j+1),
                    u ∈ ((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)
                      ↔ dirMul (j+1) u u = u
                        ∧ summe (α := Nat) j
                            (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (chi j u)) = r)
          -- 4
          ∧ (∀ t : CD T4 j, t ≠ nullT j →
              ((∀ x y : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x →
                  InO (j+1) (loesung h w 1 j t) y →
                  mul (j+1+3) (mul (j+1+3) x x) y = mul (j+1+3) x (mul (j+1+3) x y)
                    ∧ mul (j+1+3) (mul (j+1+3) y x) x = mul (j+1+3) y (mul (j+1+3) x x))
                ↔ anzahlNN j t = 2 ^ j))
          -- 5
          ∧ (∀ t : CD T4 j, anzahlNN j t = 2 ^ j →
              (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) (add 3 x y)
                  = add (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
                      (einb (j+1) (loesung h w 1 j t) y))
              ∧ (∀ (c : F) (x : CD F 3), einb (j+1) (loesung h w 1 j t) (smul 3 c x)
                  = smul (j+1+3) c (einb (j+1) (loesung h w 1 j t) x))
              ∧ (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) (mul 3 x y)
                  = mul (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
                      (einb (j+1) (loesung h w 1 j t) y))
              ∧ (∀ x y : CD F 3, einb (j+1) (loesung h w 1 j t) x
                  = einb (j+1) (loesung h w 1 j t) y → x = y)
              ∧ (∀ z : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) z
                  ↔ ∃ x : CD F 3, z = einb (j+1) (loesung h w 1 j t) x))
          -- 6
          ∧ (∀ t t' : CD T4 j, t ≠ nullT j → t' ≠ nullT j →
              ((∃ φ : CD F (j+1+3) → CD F (j+1+3),
                  (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
                    φ (add (j+1+3) x y) = add (j+1+3) (φ x) (φ y))
                  ∧ (∀ (c : F) x, InO (j+1) (loesung h w 1 j t) x →
                    φ (smul (j+1+3) c x) = smul (j+1+3) c (φ x))
                  ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
                    φ (mul (j+1+3) x y) = mul (j+1+3) (φ x) (φ y))
                  ∧ (∀ x, InO (j+1) (loesung h w 1 j t) x →
                    InO (j+1) (loesung h w 1 j t') (φ x))
                  ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
                    φ x = φ y → x = y)
                  ∧ (∀ y, InO (j+1) (loesung h w 1 j t') y →
                    ∃ x, InO (j+1) (loesung h w 1 j t) x ∧ φ x = y))
                ↔ anzahlNN j t = anzahlNN j t'))
          -- 7
          ∧ (∀ s t : CD T4 j,
              dirMul (j+1) (loesung h w 1 j s) (loesung h w 1 j t)
                = loesung h w 1 j (komp2 stern j s t)) := by
  sorry

end QSFormal.Kopienturm
