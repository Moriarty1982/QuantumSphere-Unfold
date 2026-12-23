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

private theorem kern_add_beide {F : Type} [CommRing F] : ∀ (k : Nat) (u v w : CD F k),
    kern k (add k u v) w = add k (kern k u w) (kern k v w)
      ∧ kern k u (add k v w) = add k (kern k u v) (kern k u w)
  | 0, x, y, z => ⟨Semiring.right_distrib (α := F) x y z, Semiring.left_distrib (α := F) x y z⟩
  | k+1, u, v, w => by
    have hl : ∀ a b c : CD F k, kern k (add k a b) c = add k (kern k a c) (kern k b c) :=
      fun a b c => (kern_add_beide k a b c).1
    have hr : ∀ a b c : CD F k, kern k a (add k b c) = add k (kern k a b) (kern k a c) :=
      fun a b c => (kern_add_beide k a b c).2
    obtain ⟨u1, u2⟩ := u
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    constructor
    · refine Prod.ext ?_ ?_
      · show add k (kern k (add k u1 v1) w1) (kern k w2 (add k u2 v2))
          = add k (add k (kern k u1 w1) (kern k w2 u2)) (add k (kern k v1 w1) (kern k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (kern k w2 (add k u1 v1)) (kern k (add k u2 v2) w1)
          = add k (sub k (kern k w2 u1) (kern k u2 w1)) (sub k (kern k w2 v1) (kern k v2 w1))
        rw [hl, hr]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show add k (kern k u1 (add k v1 w1)) (kern k (add k v2 w2) u2)
          = add k (add k (kern k u1 v1) (kern k v2 u2)) (add k (kern k u1 w1) (kern k w2 u2))
        rw [hl, hr]
        cd_linear
      · show sub k (kern k (add k v2 w2) u1) (kern k u2 (add k v1 w1))
          = add k (sub k (kern k v2 u1) (kern k u2 v1)) (sub k (kern k w2 u1) (kern k u2 w1))
        rw [hl, hr]
        cd_linear

/-- `K_n` ist additiv im ersten Argument. -/
theorem kern_add_links {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k (add k u v) w = add k (kern k u w) (kern k v w) := by
  exact (kern_add_beide k u v w).1

/-- `K_n` ist additiv im zweiten Argument. -/
theorem kern_add_rechts {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k u (add k v w) = add k (kern k u v) (kern k u w) := by
  exact (kern_add_beide k u v w).2

private theorem kern_smul_beide {F : Type} [CommRing F] (c : F) : ∀ (k : Nat) (v w : CD F k),
    kern k (smul k c v) w = smul k c (kern k v w)
      ∧ kern k v (smul k c w) = smul k c (kern k v w)
  | 0, v, w => by
    refine ⟨Semiring.mul_assoc (α := F) c v w, ?_⟩
    have e : ∀ a b : F, a * (c * b) = c * (a * b) := fun a b => by grind
    exact e v w
  | k+1, v, w => by
    have hl : ∀ a b : CD F k, kern k (smul k c a) b = smul k c (kern k a b) :=
      fun a b => (kern_smul_beide c k a b).1
    have hr : ∀ a b : CD F k, kern k a (smul k c b) = smul k c (kern k a b) :=
      fun a b => (kern_smul_beide c k a b).2
    obtain ⟨v1, v2⟩ := v
    obtain ⟨w1, w2⟩ := w
    constructor
    · refine Prod.ext ?_ ?_
      · show add k (kern k (smul k c v1) w1) (kern k w2 (smul k c v2))
          = smul k c (add k (kern k v1 w1) (kern k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (kern k w2 (smul k c v1)) (kern k (smul k c v2) w1)
          = smul k c (sub k (kern k w2 v1) (kern k v2 w1))
        rw [hl, hr]
        cd_linear
    · refine Prod.ext ?_ ?_
      · show add k (kern k v1 (smul k c w1)) (kern k (smul k c w2) v2)
          = smul k c (add k (kern k v1 w1) (kern k w2 v2))
        rw [hl, hr]
        cd_linear
      · show sub k (kern k (smul k c w2) v1) (kern k v2 (smul k c w1))
          = smul k c (sub k (kern k w2 v1) (kern k v2 w1))
        rw [hl, hr]
        cd_linear

/-- `K_n` ist homogen im ersten Argument. -/
theorem kern_smul_links {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k (smul k c v) w = smul k c (kern k v w) := by
  exact (kern_smul_beide c k v w).1

/-- `K_n` ist homogen im zweiten Argument. -/
theorem kern_smul_rechts {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k v (smul k c w) = smul k c (kern k v w) := by
  exact (kern_smul_beide c k v w).2

/-! ## Lücke 2: `Im(p q) = p × q` -/

section Fest
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

/-- Für imaginäre Oktonionen ist `p q − q p = 2 Im(p q)`. Wo 2 invertierbar ist, heißt das
`Im(p q) = ½(p q − q p)`, und so ist `p × q` im Satz definiert. -/
theorem kreuz_im {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    sub 3 (mul 3 p q) (mul 3 q p) = smul 3 2 (imO (mul 3 p q)) := by
  obtain ⟨⟨⟨p0, p1⟩, ⟨p2, p3⟩⟩, ⟨⟨p4, p5⟩, ⟨p6, p7⟩⟩⟩ := p
  obtain ⟨⟨⟨q0, q1⟩, ⟨q2, q3⟩⟩, ⟨⟨q4, q5⟩, ⟨q6, q7⟩⟩⟩ := q
  simp only [reO] at hp hq
  simp only [imO, mul, add, sub, neg, conj, smul, Prod.mk.injEq]
  and_intros <;> grind

end Fest

private theorem reO_plus {F : Type} [CommRing F] (x y : CD F 3) :
    reO (add 3 x y) = reO x + reO y := koord_add 3 x y 0

private theorem reO_mal {F : Type} [CommRing F] (c : F) (x : CD F 3) :
    reO (smul 3 c x) = c * reO x := koord_smul 3 c x 0

section Fest2
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

private theorem imO_plus {F : Type} [CommRing F] (x y : CD F 3) :
    imO (add 3 x y) = add 3 (imO x) (imO y) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  obtain ⟨⟨⟨y0, y1⟩, ⟨y2, y3⟩⟩, ⟨⟨y4, y5⟩, ⟨y6, y7⟩⟩⟩ := y
  simp only [imO, add, Prod.mk.injEq]
  and_intros <;> grind

private theorem imO_mal {F : Type} [CommRing F] (c : F) (x : CD F 3) :
    imO (smul 3 c x) = smul 3 c (imO x) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  simp only [imO, smul, Prod.mk.injEq]
  and_intros <;> grind

end Fest2

/-! ## Lücke 4, erster Teil: die Koordinaten `(a, p) ↦ a + p ⊗ u` und die Einbettung sind linear -/

/-- `(a, p) ↦ a + p ⊗ u` ist additiv. -/
theorem el_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (a b : F) (p q : CD F 3) :
    add (k+3) (el k u a p) (el k u b q) = el k u (a + b) (add 3 p q) := by
  unfold el
  cd_linear

/-- `(a, p) ↦ a + p ⊗ u` ist homogen. -/
theorem el_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c a : F) (p : CD F 3) :
    smul (k+3) c (el k u a p) = el k u (c * a) (smul 3 c p) := by
  unfold el
  cd_linear

/-- Die Einbettung `𝕆 → O_u` ist additiv. -/
theorem einb_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (x y : CD F 3) :
    einb k u (add 3 x y) = add (k+3) (einb k u x) (einb k u y) := by
  unfold einb
  rw [el_add, reO_plus, imO_plus]

/-- Die Einbettung `𝕆 → O_u` ist homogen. -/
theorem einb_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c : F) (x : CD F 3) :
    einb k u (smul 3 c x) = smul (k+3) c (einb k u x) := by
  unfold einb
  rw [el_smul, reO_mal, imO_mal]

private theorem smul_eins {F : Type} [CommRing F] (n : Nat) (x : CD F n) : smul n 1 x = x := by
  cd_linear

/-! ## Lücke 3: die Aufteilung nach `r` für die Idempotente -/

private theorem traeger_zahl {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1) :
    ∀ (j : Nat) (t : CD T4 j), summe (α := Nat) j
      (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (komp (wert h w 1) j t))
        = anzahlNN j t := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  have hh : -(h * 1) ≠ (0 : F) := by grind
  intro j
  induction j with
  | zero =>
    intro t
    change T4 at t
    show (if wert h w (1 : F) t = ⟨0, 0⟩ then (0 : Nat) else 1) = gewicht t
    cases t <;> simp only [wert, gewicht, Cx.mk.injEq, h1, hh, false_and, ↓reduceIte]
  | succ j ih =>
    intro t
    obtain ⟨a, b⟩ := t
    show _ + _ = anzahlNN j a + anzahlNN j b
    rw [← ih a, ← ih b]
    rfl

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
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  refine ⟨?_, ?_, fun u => ?_⟩
  · rw [List.length_map, zaehlung_nach_r]
  · exact List.Pairwise.map (R := (· ≠ ·)) _ (fun a b hab e => hab (loesung_inj h2 hw h3 h1 j a b e))
      ((alle_nodup j).filter _)
  · have hz : ∀ t : CD T4 j, summe (α := Nat) j
        (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (chi j (loesung h w 1 j t)))
          = anzahlNN j t := by
      intro t
      rw [chi_loesung h2, traeger_zahl h2]
    rw [List.mem_map]
    constructor
    · rintro ⟨t, ht, rfl⟩
      refine ⟨?_, ?_⟩
      · rw [loesung_gleichung h2 hw j t, smul_eins]
      · rw [hz]
        simpa using (List.mem_filter.1 ht).2
    · rintro ⟨hM, hr⟩
      have key : ∃ t : CD T4 j, u = loesung h w 1 j t := by
        by_cases hu : u = null (j+1)
        · exact ⟨nullT j, by rw [hu, (loesung_null_iff h2 h1 j (nullT j)).2 rfl]⟩
        · have hm : u ∈ loesungen h w 1 j :=
            (mem_loesungen h2 hw h3 h1 j u).2 ⟨hu, by rw [smul_eins]; exact hM⟩
          unfold loesungen at hm
          obtain ⟨t, _, e⟩ := List.mem_map.1 hm
          exact ⟨t, e.symm⟩
      obtain ⟨t, rfl⟩ := key
      rw [hz] at hr
      exact ⟨t, List.mem_filter.2 ⟨alle_vollstaendig j t, by simpa using hr⟩, rfl⟩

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
  constructor
  · rintro ⟨φ, hadd, hsm, hmul, hbild, hinj, hsurj⟩
    exact iso_nur_gleiches_r h2 hw hchar j t t' ht ht' φ hadd hsm hmul hbild hinj hsurj
  · intro hr
    have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
    have hu : loesung h w 1 j t ≠ null (j+1) := fun e => ht ((loesung_null_iff h2 h1 j t).1 e)
    have hu' : loesung h w 1 j t' ≠ null (j+1) := fun e => ht' ((loesung_null_iff h2 h1 j t').1 e)
    have hex : ∃ φ : CD F (j+1+3) → CD F (j+1+3), ∀ (a : F) (p : CD F 3), reO p = 0 →
        φ (el (j+1) (loesung h w 1 j t) a p) = el (j+1) (loesung h w 1 j t') a p := by
      have hfun : ∀ x : CD F (j+1+3), ∃ y : CD F (j+1+3), ∀ (a : F) (p : CD F 3), reO p = 0 →
          x = el (j+1) (loesung h w 1 j t) a p → y = el (j+1) (loesung h w 1 j t') a p := by
        intro x
        by_cases hx : InO (j+1) (loesung h w 1 j t) x
        · obtain ⟨a, p, hp, e⟩ := hx
          refine ⟨el (j+1) (loesung h w 1 j t') a p, fun b q hq e' => ?_⟩
          obtain ⟨rfl, rfl⟩ := el_inj (j+1) _ hu a b p q hp hq (e.symm.trans e')
          rfl
        · exact ⟨x, fun a p hp e => absurd ⟨a, p, hp, e⟩ hx⟩
      exact ⟨fun x => Classical.choose (hfun x),
        fun a p hp => Classical.choose_spec (hfun _) a p hp rfl⟩
    obtain ⟨φ, hφ⟩ := hex
    have hsum : ∀ p q : CD F 3, reO p = 0 → reO q = 0 → reO (add 3 p q) = 0 := by
      intro p q hp hq
      rw [reO_plus, hp, hq]; grind
    refine ⟨φ, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rintro x y ⟨a, p, hp, rfl⟩ ⟨b, q, hq, rfl⟩
      rw [el_add, hφ a p hp, hφ b q hq, hφ _ _ (hsum p q hp hq), el_add]
    · rintro c x ⟨a, p, hp, rfl⟩
      have hp' : reO (smul 3 c p) = 0 := by rw [reO_mal, hp]; grind
      rw [el_smul, hφ a p hp, hφ _ _ hp', el_smul]
    · rintro x y ⟨a, p, hp, rfl⟩ ⟨b, q, hq, rfl⟩
      obtain ⟨c, s, hs, e, e'⟩ := iso_gleiches_r h2 hw j t t' hr a b p q hp hq
      rw [e, hφ a p hp, hφ b q hq, hφ c s hs, e']
    · rintro x ⟨a, p, hp, rfl⟩
      exact ⟨a, p, hp, hφ a p hp⟩
    · rintro x y ⟨a, p, hp, rfl⟩ ⟨b, q, hq, rfl⟩ e
      rw [hφ a p hp, hφ b q hq] at e
      obtain ⟨rfl, rfl⟩ := el_inj (j+1) _ hu' a b p q hp hq e
      rfl
    · rintro y ⟨a, p, hp, rfl⟩
      exact ⟨_, ⟨a, p, hp, rfl⟩, hφ a p hp⟩

/-! ## Folgerungen aus den Zielaussagen (aus dem Gegenlesen übernommen) -/

private theorem smul_nul {F : Type} [CommRing F] (n : Nat) (x : CD F n) :
    smul n 0 x = null n := by
  cd_linear

/-- Teil 3, zweite Äquivalenz in der Form des Satzes: `M(v, v) ∈ F v` genau dann, wenn es ein
`μ ≠ 0` gibt, sodass jede Komponente von `χ(v)` zulässig ist (`Zulaessig`). Dass „zulässig“
dasselbe heißt wie „liegt in `μ · {0, 1, ω, ω̄}`“, sagt erst `zulaessig_iff` (braucht `w² = 3`). -/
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
  decide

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
7. Produktregel: `M(u_s, u_t) = u_{s ⋆ t}` mit `s ⋆ t = conj(s t)` komponentenweise.

In Punkt 3 ist `r` die Zahl der Komponenten ≠ 0 von `χ(u)`, in den Punkten 4 bis 6 die Zahl der
Zeichen ≠ 0 des Tupels `t` mit `u = u_t` (`anzahlNN`). Dass beides dieselbe Zahl ist, folgt aus
Punkt 3. Nicht in dieser Aussage stehen Teil 3 des Satzes als Kriterium (`abschluss_wirklich`,
`teil3`), `λ² = R/r` (`loesung_norm`) und dass jedes `r ≤ R` vorkommt (`klassen_existenz`). -/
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
  obtain ⟨F, inst, h, w, h2, hw, h3, hchar⟩ := voraussetzungen_erfuellbar
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  refine ⟨F, inst, h, w, h2, hw, hchar, fun j => ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩
  · exact ⟨loesungen_length j, loesungen_nodup h2 hw h3 h1 j⟩
  · exact fun v hv hab => kopien_bijektion h2 hw h3 j v hv hab
  · exact fun u hu => eintrag_kopie h2 hw h3 j u hu
  · intro _ r
    exact kopien_nach_r h2 hw h3 j r
  · exact fun t ht => alternativ_iff h2 hw hchar j t ht
  · intro t ht
    obtain ⟨hm, hi, hb⟩ := okt_kopie_iso h2 hw j t ht
    exact ⟨einb_add (j+1) _, einb_smul (j+1) _, hm, hi, hb⟩
  · exact fun t t' ht ht' => iso_iff_gleiches_r h2 hw hchar j t t' ht ht'
  · exact fun s t => produkt_tupel h2 hw j s t

end QSFormal.Kopienturm
