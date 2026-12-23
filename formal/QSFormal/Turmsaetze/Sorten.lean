import QSFormal.Turmsaetze.Automorphismen

/-!
# Sorten von Kopien im Turm (Theoremlet v5-r157.2, Teile 1 und 2 und die Zahlen bis Stufe 6;
Test H644)
-/

namespace QSFormal.Kopienturm

open Lean Grind

attribute [local instance] gesetzeR_von_ring
attribute [local instance] Semiring.natCast

/-! ## Hilfssätze: abstrakte Wirkung von `S₃^k` -/

section Abstrakt
variable {β : Type}

/-- Die Wirkung einer Liste durch eine Familie von Erzeugern `E i`, `P i`. -/
private def gAb (E P : Nat → β → β) : Nat → SigD → β → β
  | _, [], z => z
  | i, s :: l, z => hoch (E i) s.1.toNat (hoch (P i) s.2.val (gAb E P (i+1) l z))

/-- Die Relationen der Erzeuger mit Index `< N`. -/
private structure Rel (E P : Nat → β → β) (N : Nat) : Prop where
  ee : ∀ i, i < N → ∀ z, E i (E i z) = z
  ppp : ∀ i, i < N → ∀ z, P i (P i (P i z)) = z
  epe : ∀ i, i < N → ∀ z, E i (P i (E i z)) = P i (P i z)
  cee : ∀ i i', i < N → i' < N → i ≠ i' → ∀ z, E i (E i' z) = E i' (E i z)
  cep : ∀ i i', i < N → i' < N → i ≠ i' → ∀ z, E i (P i' z) = P i' (E i z)
  cpp : ∀ i i', i < N → i' < N → i ≠ i' → ∀ z, P i (P i' z) = P i' (P i z)

private theorem hoch_vert (f g : β → β) (hfg : ∀ z, f (g z) = g (f z)) :
    ∀ (m : Nat) (z : β), hoch f m (g z) = g (hoch f m z)
  | 0, _ => rfl
  | m+1, z => by simp only [hoch, hoch_vert f g hfg m z, hfg]

private theorem gAb_vert (E P : Nat → β → β) (g : β → β) (N : Nat) :
    ∀ (l : SigD) (i : Nat), i + l.length ≤ N →
      (∀ i', i ≤ i' → i' < N → (∀ z, E i' (g z) = g (E i' z)) ∧ (∀ z, P i' (g z) = g (P i' z))) →
      ∀ z, gAb E P i l (g z) = g (gAb E P i l z)
  | [], _, _, _, _ => rfl
  | s :: l, i, hl, hg, z => by
    simp only [List.length_cons] at hl
    have hi := hg i (Nat.le_refl i) (by omega)
    simp only [gAb]
    rw [gAb_vert E P g N l (i+1) (by omega) (fun i' h1 h2 => hg i' (by omega) h2) z,
      hoch_vert _ _ hi.2, hoch_vert _ _ hi.1]

private theorem s3_wort (f g : β → β) (h1 : ∀ z, f (f z) = z) (h2 : ∀ z, g (g (g z)) = z)
    (h3 : ∀ z, f (g (f z)) = g (g z)) (s t : S3D) (z : β) :
    hoch f s.1.toNat (hoch g s.2.val (hoch f t.1.toNat (hoch g t.2.val z)))
      = hoch f (s3Mul s t).1.toNat (hoch g (s3Mul s t).2.val z) := by
  have h4 : ∀ z, g (f z) = f (g (g z)) := fun z => by rw [← h3, h1]
  obtain ⟨e, c⟩ := s
  obtain ⟨e', c'⟩ := t
  have hc : c = 0 ∨ c = 1 ∨ c = 2 := by revert c; decide
  have hc' : c' = 0 ∨ c' = 1 ∨ c' = 2 := by revert c'; decide
  rcases hc with rfl | rfl | rfl <;> rcases hc' with rfl | rfl | rfl <;> cases e <;> cases e' <;>
    simp [s3Mul, hoch, h1, h2, h4]

private theorem gAb_produkt (E P : Nat → β → β) (N : Nat) (R : Rel E P N) :
    ∀ (l l' : SigD) (i : Nat), i + l.length ≤ N → l.length = l'.length → ∀ z,
      gAb E P i l (gAb E P i l' z) = gAb E P i (List.zipWith s3Mul l l') z
  | [], [], _, _, _, _ => rfl
  | [], _ :: _, _, _, h, _ => by simp at h
  | _ :: _, [], _, _, h, _ => by simp at h
  | s :: l, s' :: l', i, hl, hll, z => by
    simp only [List.length_cons] at hl hll
    simp only [gAb, List.zipWith]
    have vE : ∀ z, gAb E P (i+1) l (E i z) = E i (gAb E P (i+1) l z) :=
      gAb_vert E P (E i) N l (i+1) (by omega) (fun i' h1 h2 =>
        ⟨fun z => R.cee i' i h2 (by omega) (by omega) z,
         fun z => (R.cep i i' (by omega) h2 (by omega) z).symm⟩)
    have vP : ∀ z, gAb E P (i+1) l (P i z) = P i (gAb E P (i+1) l z) :=
      gAb_vert E P (P i) N l (i+1) (by omega) (fun i' h1 h2 =>
        ⟨fun z => R.cep i' i h2 (by omega) (by omega) z,
         fun z => R.cpp i' i h2 (by omega) (by omega) z⟩)
    have wE : ∀ (m : Nat) z, gAb E P (i+1) l (hoch (E i) m z)
        = hoch (E i) m (gAb E P (i+1) l z) := fun m z =>
      (hoch_vert (E i) (gAb E P (i+1) l) (fun z => (vE z).symm) m z).symm
    have wP : ∀ (m : Nat) z, gAb E P (i+1) l (hoch (P i) m z)
        = hoch (P i) m (gAb E P (i+1) l z) := fun m z =>
      (hoch_vert (P i) (gAb E P (i+1) l) (fun z => (vP z).symm) m z).symm
    rw [wE, wP, gAb_produkt E P N R l l' (i+1) (by omega) (by omega) z]
    exact s3_wort (E i) (P i) (R.ee i (by omega)) (R.ppp i (by omega)) (R.epe i (by omega)) s s' _

private theorem gAb_append (E P : Nat → β → β) : ∀ (l l' : SigD) (i : Nat) (z : β),
    gAb E P i (l ++ l') z = gAb E P i l (gAb E P (i + l.length) l' z)
  | [], _, _, _ => rfl
  | s :: l, l', i, z => by
    simp only [List.cons_append, gAb, List.length_cons]
    rw [gAb_append E P l l' (i+1) z, show i + 1 + l.length = i + (l.length + 1) by omega]

private theorem gAb_eins (E P : Nat → β → β) : ∀ (k i : Nat) (z : β),
    gAb E P i (List.replicate k (false, 0)) z = z
  | 0, _, _ => rfl
  | k+1, i, z => by
    simp only [List.replicate_succ, gAb]
    exact gAb_eins E P k (i+1) z

end Abstrakt

/-- Das Inverse in `S₃`. -/
private def s3Inv (s : S3D) : S3D := if s.1 then s else (false, 3 - s.2)

private theorem s3Inv_mul (s : S3D) : s3Mul (s3Inv s) s = (false, 0) :=
  (by decide : ∀ (e : Bool) (c : Fin 3), s3Mul (s3Inv (e, c)) (e, c) = (false, 0)) s.1 s.2
private theorem s3_kuerzen (r s t : S3D) : s3Mul r s = s3Mul r t → s = t :=
  (by decide +kernel : ∀ (e : Bool) (c : Fin 3) (e' : Bool) (c' : Fin 3) (e'' : Bool) (c'' : Fin 3),
    s3Mul (e, c) (e', c') = s3Mul (e, c) (e'', c'') → ((e', c') : S3D) = (e'', c''))
    r.1 r.2 s.1 s.2 t.1 t.2

private theorem liste_inv_mul : ∀ l : SigD,
    List.zipWith s3Mul (l.map s3Inv) l = List.replicate l.length (false, 0)
  | [] => rfl
  | s :: l => by
    simp only [List.map, List.zipWith, List.length_cons, List.replicate_succ, s3Inv_mul,
      liste_inv_mul l]

private theorem liste_kuerzen : ∀ r l l' : SigD, r.length = l.length → r.length = l'.length →
    List.zipWith s3Mul r l = List.zipWith s3Mul r l' → l = l'
  | [], [], [], _, _, _ => rfl
  | [], _ :: _, _, h, _, _ => by simp at h
  | [], [], _ :: _, _, h, _ => by simp at h
  | _ :: _, [], _, h, _, _ => by simp at h
  | _ :: _, _ :: _, [], _, h, _ => by simp at h
  | r :: R, s :: l, s' :: l', h, h', e => by
    simp only [List.length_cons] at h h'
    simp only [List.zipWith, List.cons.injEq] at e
    rw [s3_kuerzen r s s' e.1, liste_kuerzen R l l' (by omega) (by omega) e.2]

/-! ## Hilfssätze: die Erzeuger auf den Tupeln -/

private theorem komp_komp {β γ δ : Type} (f : γ → δ) (g : β → γ) : ∀ (j : Nat) (z : CD β j),
    komp f j (komp g j z) = komp (fun x => f (g x)) j z
  | 0, _ => rfl
  | j+1, z => Prod.ext (komp_komp f g j z.1) (komp_komp f g j z.2)

private theorem komp_id {β : Type} (f : β → β) (hf : ∀ x, f x = x) : ∀ (j : Nat) (z : CD β j),
    komp f j z = z
  | 0, z => hf z
  | j+1, z => Prod.ext (komp_id f hf j z.1) (komp_id f hf j z.2)

private theorem omq_omq (t : T4) : t.malOmq.malOmq = t.malOm := by cases t <;> rfl
private theorem om_om (t : T4) : t.malOm.malOm = t.malOmq := by cases t <;> rfl
private theorem om_omq (t : T4) : t.malOm.malOmq = t := by cases t <;> rfl
private theorem omq_om (t : T4) : t.malOmq.malOm = t := by cases t <;> rfl
private theorem quer_quer (t : T4) : t.quer.quer = t := by cases t <;> rfl
private theorem quer_om (t : T4) : t.malOm.quer = t.quer.malOmq := by cases t <;> rfl
private theorem quer_omq (t : T4) : t.malOmq.quer = t.quer.malOm := by cases t <;> rfl

private theorem k_omq_omq (j : Nat) (z : CD T4 j) :
    komp T4.malOmq j (komp T4.malOmq j z) = komp T4.malOm j z := by
  rw [komp_komp]; simp only [omq_omq]
private theorem k_om_om (j : Nat) (z : CD T4 j) :
    komp T4.malOm j (komp T4.malOm j z) = komp T4.malOmq j z := by
  rw [komp_komp]; simp only [om_om]
private theorem k_om_omq (j : Nat) (z : CD T4 j) :
    komp T4.malOmq j (komp T4.malOm j z) = z := by
  rw [komp_komp]; exact komp_id _ om_omq j z
private theorem k_omq_om (j : Nat) (z : CD T4 j) :
    komp T4.malOm j (komp T4.malOmq j z) = z := by
  rw [komp_komp]; exact komp_id _ omq_om j z

open Lean.Parser.Tactic in
/-- `simp only`, danach `rfl` für Paare (der Typ `CD α (n+1)` ist nicht reduzibel). -/
local macro "cdsimp" "[" ls:simpLemma,* "]" : tactic =>
  `(tactic| (set_option linter.unusedSimpArgs false in simp only [$ls,*]) <;> (first | done | rfl | exact ⟨rfl, rfl⟩))

private theorem komp_paar {β γ : Type} (f : β → γ) (j : Nat) (a b : CD β j) :
    komp f (j+1) (a, b) = (komp f j a, komp f j b) := rfl
private theorem tEps_top (j : Nat) (a b : CD T4 j) : tEps (j+1) (j+1) (a, b) = (b, a) := by
  cdsimp [tEps, ↓reduceIte]
private theorem tEps_null (j : Nat) (a b : CD T4 j) :
    tEps (j+1) 0 (a, b) = (tEps j 0 b, tEps j 0 a) := by
  cdsimp [tEps, ↓reduceIte, show ¬ (0 = j+1) by omega]
private theorem tEps_mitte (j i : Nat) (h0 : i ≠ 0) (hi : i ≠ j + 1) (a b : CD T4 j) :
    tEps (j+1) i (a, b) = (tEps j i a, tEps j i b) := by
  cdsimp [tEps, h0, hi, ↓reduceIte]
private theorem tPsi_top (j : Nat) (a b : CD T4 j) :
    tPsi (j+1) (j+1) (a, b) = (komp T4.malOmq j a, komp T4.malOm j b) := by
  cdsimp [tPsi, ↓reduceIte]
private theorem tPsi_mitte (j i : Nat) (hi : i ≠ j + 1) (a b : CD T4 j) :
    tPsi (j+1) i (a, b) = (tPsi j i a, tPsi j i b) := by
  cdsimp [tPsi, hi, ↓reduceIte]

private theorem tEps_quadrat : ∀ (j i : Nat) (z : CD T4 j), tEps j i (tEps j i z) = z
  | 0, _, z => quer_quer z
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases hi : i = j + 1
    · subst hi; rw [tEps_top, tEps_top]
    · by_cases h0 : i = 0
      · subst h0; rw [tEps_null, tEps_null, tEps_quadrat, tEps_quadrat]
      · rw [tEps_mitte j i h0 hi, tEps_mitte j i h0 hi, tEps_quadrat, tEps_quadrat]

private theorem tPsi_kubik : ∀ (j i : Nat) (z : CD T4 j), tPsi j i (tPsi j i (tPsi j i z)) = z
  | 0, _, z => by
    show T4.malOmq (T4.malOmq (T4.malOmq z)) = z
    cases (z : T4) <;> rfl
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases hi : i = j + 1
    · subst hi; cdsimp [tPsi_top, k_omq_omq, k_om_om, k_om_omq, k_omq_om]
    · cdsimp [tPsi_mitte j i hi, tPsi_kubik j i]

/-- `tEps j 0` ist „antilinear“. -/
private theorem tEps_null_om : ∀ (j : Nat) (z : CD T4 j),
    tEps j 0 (komp T4.malOm j z) = komp T4.malOmq j (tEps j 0 z)
      ∧ tEps j 0 (komp T4.malOmq j z) = komp T4.malOm j (tEps j 0 z)
  | 0, z => ⟨quer_om z, quer_omq z⟩
  | j+1, z => by
    obtain ⟨a, b⟩ := z
    cdsimp [tEps_null, komp_paar, (tEps_null_om j _).1, (tEps_null_om j _).2, and_self]

/-- `tEps j i` für `i ≥ 1` und `tPsi j i` sind „linear“. -/
private theorem tEps_komp (f : T4 → T4) : ∀ (j i : Nat) (_ : i ≠ 0) (_ : i ≤ j) (z : CD T4 j),
    tEps j i (komp f j z) = komp f j (tEps j i z)
  | 0, i, h0, hi, _ => absurd (Nat.le_zero.mp hi) h0
  | j+1, i, h0, hi, z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · subst h; cdsimp [tEps_top, komp_paar]
    · cdsimp [tEps_mitte j i h0 h, komp_paar, tEps_komp f j i h0 (by omega)]

private theorem tPsi_komp (f : T4 → T4) (h1 : ∀ t, f (T4.malOmq t) = T4.malOmq (f t))
    (h2 : ∀ t, f (T4.malOm t) = T4.malOm (f t)) : ∀ (j i : Nat) (z : CD T4 j),
    tPsi j i (komp f j z) = komp f j (tPsi j i z)
  | 0, _, z => (h1 z).symm
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · subst h; cdsimp [tPsi_top, komp_paar, komp_komp, h1, h2]
    · cdsimp [tPsi_mitte j i h, komp_paar, tPsi_komp f h1 h2 j i]

private theorem tEPE : ∀ (j i : Nat) (z : CD T4 j),
    tEps j i (tPsi j i (tEps j i z)) = tPsi j i (tPsi j i z)
  | 0, _, z => by
    show T4.quer (T4.malOmq (T4.quer z)) = T4.malOmq (T4.malOmq z)
    cases (z : T4) <;> rfl
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases hi : i = j + 1
    · subst hi; cdsimp [tEps_top, tPsi_top, k_omq_omq, k_om_om]
    · by_cases h0 : i = 0
      · subst h0; cdsimp [tEps_null, tPsi_mitte j 0 hi, tEPE j 0]
      · cdsimp [tEps_mitte j i h0 hi, tPsi_mitte j i hi, tEPE j i]

private theorem tPsi_om (j i : Nat) (z : CD T4 j) :
    tPsi j i (komp T4.malOm j z) = komp T4.malOm j (tPsi j i z) :=
  tPsi_komp _ (fun t => by rw [om_omq, omq_om]) (fun _ => rfl) j i z
private theorem tPsi_omq (j i : Nat) (z : CD T4 j) :
    tPsi j i (komp T4.malOmq j z) = komp T4.malOmq j (tPsi j i z) :=
  tPsi_komp _ (fun _ => rfl) (fun t => by rw [om_omq, omq_om]) j i z

private theorem tPP : ∀ (j i i' : Nat) (z : CD T4 j),
    tPsi j i (tPsi j i' z) = tPsi j i' (tPsi j i z)
  | 0, _, _, _ => rfl
  | j+1, i, i', z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · by_cases h' : i' = j + 1
      · rw [h, h']
      · subst h; cdsimp [tPsi_top, tPsi_mitte j i' h', tPsi_om, tPsi_omq]
    · by_cases h' : i' = j + 1
      · subst h'; cdsimp [tPsi_top, tPsi_mitte j i h, tPsi_om, tPsi_omq]
      · cdsimp [tPsi_mitte j i h, tPsi_mitte j i' h', tPP j i i']

private theorem tEE : ∀ (j i i' : Nat) (z : CD T4 j),
    tEps j i (tEps j i' z) = tEps j i' (tEps j i z)
  | 0, _, _, _ => rfl
  | j+1, i, i', z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1 <;> by_cases h' : i' = j + 1
    · rw [h, h']
    · subst h
      by_cases h0 : i' = 0
      · subst h0; cdsimp [tEps_top, tEps_null]
      · cdsimp [tEps_top, tEps_mitte j i' h0 h']
    · subst h'
      by_cases h0 : i = 0
      · subst h0; cdsimp [tEps_top, tEps_null]
      · cdsimp [tEps_top, tEps_mitte j i h0 h]
    · by_cases h0 : i = 0 <;> by_cases h0' : i' = 0
      · rw [h0, h0']
      · subst h0; cdsimp [tEps_null, tEps_mitte j i' h0' h', tEE j 0 i']
      · subst h0'; cdsimp [tEps_null, tEps_mitte j i h0 h, tEE j i 0]
      · cdsimp [tEps_mitte j i h0 h, tEps_mitte j i' h0' h', tEE j i i']

private theorem tEP : ∀ (j i i' : Nat) (_ : i ≤ j) (_ : i' ≤ j) (_ : i ≠ i') (z : CD T4 j),
    tEps j i (tPsi j i' z) = tPsi j i' (tEps j i z)
  | 0, _, _, h, h', n, _ => absurd (by omega) n
  | j+1, i, i', hi, hi', hn, z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · subst h
      cdsimp [tEps_top, tPsi_mitte j i' (Ne.symm hn)]
    · by_cases h' : i' = j + 1
      · subst h'
        by_cases h0 : i = 0
        · subst h0; cdsimp [tPsi_top, tEps_null, (tEps_null_om j _).1, (tEps_null_om j _).2]
        · cdsimp [tPsi_top, tEps_mitte j i h0 h, tEps_komp _ j i h0 (by omega)]
      · by_cases h0 : i = 0
        · subst h0
          cdsimp [tEps_null, tPsi_mitte j i' h', tEP j 0 i' (by omega) (by omega) hn]
        · cdsimp [tEps_mitte j i h0 h, tPsi_mitte j i' h',
            tEP j i i' (by omega) (by omega) hn]

private theorem tRel (j : Nat) : Rel (tEps j) (tPsi j) (j+1) where
  ee i _ z := tEps_quadrat j i z
  ppp i _ z := tPsi_kubik j i z
  epe i _ z := tEPE j i z
  cee i i' _ _ _ z := tEE j i i' z
  cep i i' h h' hn z := tEP j i i' (by omega) (by omega) hn z
  cpp i i' _ _ _ z := tPP j i i' z

private theorem tAb_gAb (j : Nat) : ∀ (l : SigD) (i : Nat) (z : CD T4 j),
    tAb j i l z = gAb (tEps j) (tPsi j) i l z
  | [], _, _ => rfl
  | s :: l, i, z => by simp only [tAb, gAb, tAb_gAb j l (i+1) z]

private theorem tW (j : Nat) (l : SigD) (z : CD T4 j) :
    tWirk j l z = gAb (tEps j) (tPsi j) 0 l z := tAb_gAb j l 0 z

private theorem tW_produkt (j : Nat) (l l' : SigD) (hl : l.length = j + 1)
    (hl' : l'.length = j + 1) (t : CD T4 j) :
    tWirk j l (tWirk j l' t) = tWirk j (List.zipWith s3Mul l l') t := by
  simp only [tW]
  exact gAb_produkt _ _ (j+1) (tRel j) l l' 0 (by omega) (by omega) t

private theorem tW_eins (j k : Nat) (t : CD T4 j) :
    tWirk j (List.replicate k (false, 0)) t = t := by
  rw [tW]; exact gAb_eins _ _ k 0 t

private theorem tW_inv (j : Nat) (l : SigD) (hl : l.length = j + 1) (t : CD T4 j) :
    tWirk j (l.map s3Inv) (tWirk j l t) = t := by
  rw [tW_produkt j _ l (by simpa using hl) hl, liste_inv_mul, tW_eins]

private theorem anzahl_paar (j : Nat) (a b : CD T4 j) :
    anzahlNN (j+1) (a, b) = anzahlNN j a + anzahlNN j b := rfl

private theorem anzahl_komp (f : T4 → T4) (hf : ∀ t, gewicht (f t) = gewicht t) :
    ∀ (j : Nat) (z : CD T4 j), anzahlNN j (komp f j z) = anzahlNN j z
  | 0, z => hf z
  | j+1, z => by simp only [anzahlNN, komp, anzahl_komp f hf j]

private theorem anzahl_tEps : ∀ (j i : Nat) (z : CD T4 j), anzahlNN j (tEps j i z) = anzahlNN j z
  | 0, _, z => by show gewicht (T4.quer z) = gewicht z; cases (z : T4) <;> rfl
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · subst h; simp only [tEps_top, anzahl_paar]; omega
    · by_cases h0 : i = 0
      · subst h0; simp only [tEps_null, anzahl_paar, anzahl_tEps j]; omega
      · simp only [tEps_mitte j i h0 h, anzahl_paar, anzahl_tEps j]

private theorem anzahl_tPsi : ∀ (j i : Nat) (z : CD T4 j), anzahlNN j (tPsi j i z) = anzahlNN j z
  | 0, _, z => by show gewicht (T4.malOmq z) = gewicht z; cases (z : T4) <;> rfl
  | j+1, i, z => by
    obtain ⟨a, b⟩ := z
    by_cases h : i = j + 1
    · subst h
      simp only [tPsi_top, anzahl_paar, anzahl_komp T4.malOmq (fun t => by cases t <;> rfl),
        anzahl_komp T4.malOm (fun t => by cases t <;> rfl)]
    · simp only [tPsi_mitte j i h, anzahl_paar, anzahl_tPsi j]

private theorem hoch_inv {β γ : Type} (f : β → β) (g : β → γ) (h : ∀ x, g (f x) = g x) :
    ∀ (m : Nat) (x : β), g (hoch f m x) = g x
  | 0, _ => rfl
  | m+1, x => by simp only [hoch, h, hoch_inv f g h m]

private theorem anzahl_tAb (j : Nat) : ∀ (l : SigD) (i : Nat) (z : CD T4 j),
    anzahlNN j (tAb j i l z) = anzahlNN j z
  | [], _, _ => rfl
  | s :: l, i, z => by
    simp only [tAb]
    rw [hoch_inv _ _ (anzahl_tEps j i), hoch_inv _ _ (anzahl_tPsi j i), anzahl_tAb j l]

private theorem fin3_fall : ∀ c : Fin 3, c = 0 ∨ c = 1 ∨ c = 2 := by decide

/-! ### Treue Wirkung auf den Tupeln -/

private theorem gAb_paar (j : Nat) : ∀ (l : SigD) (i : Nat), i ≠ 0 → i + l.length ≤ j + 1 →
    ∀ a b : CD T4 j, gAb (tEps (j+1)) (tPsi (j+1)) i l (a, b)
      = (gAb (tEps j) (tPsi j) i l a, gAb (tEps j) (tPsi j) i l b)
  | [], _, _, _, _, _ => rfl
  | s :: l, i, h0, hl, a, b => by
    simp only [List.length_cons] at hl
    have hE : ∀ (m : Nat) (a b : CD T4 j), hoch (tEps (j+1) i) m (a, b)
        = (hoch (tEps j i) m a, hoch (tEps j i) m b) := by
      intro m a b
      induction m with
      | zero => rfl
      | succ m ih => simp only [hoch]; rw [ih, tEps_mitte j i h0 (by omega)]
    have hP : ∀ (m : Nat) (a b : CD T4 j), hoch (tPsi (j+1) i) m (a, b)
        = (hoch (tPsi j i) m a, hoch (tPsi j i) m b) := by
      intro m a b
      induction m with
      | zero => rfl
      | succ m ih => simp only [hoch]; rw [ih, tPsi_mitte j i (by omega)]
    simp only [gAb]
    rw [gAb_paar j l (i+1) (by omega) (by omega) a b, hP, hE]

private theorem gAb_paar_null (j : Nat) (e : Bool) (c : Fin 3) (l : SigD) (hl : l.length ≤ j)
    (a b : CD T4 j) : gAb (tEps (j+1)) (tPsi (j+1)) 0 ((e, c) :: l) (a, b)
      = if e then (tWirk j ((e, c) :: l) b, tWirk j ((e, c) :: l) a)
        else (tWirk j ((e, c) :: l) a, tWirk j ((e, c) :: l) b) := by
  have hP : ∀ (m : Nat) (a b : CD T4 j), hoch (tPsi (j+1) 0) m (a, b)
      = (hoch (tPsi j 0) m a, hoch (tPsi j 0) m b) := by
    intro m a b
    induction m with
    | zero => rfl
    | succ m ih => simp only [hoch]; rw [ih, tPsi_mitte j 0 (by omega)]
  simp only [tW, gAb]
  rw [gAb_paar j l 1 (by omega) (by omega) a b, hP]
  cases e
  · rfl
  · show tEps (j+1) 0 (_, _) = _
    rw [tEps_null]; rfl

/-- Das konstante Tupel. -/
private def kon (t : T4) : (j : Nat) → CD T4 j
  | 0 => t
  | j+1 => (kon t j, kon t j)

private theorem kon_komp (f : T4 → T4) (t : T4) : ∀ j, komp f j (kon t j) = kon (f t) j
  | 0 => rfl
  | j+1 => Prod.ext (kon_komp f t j) (kon_komp f t j)

private theorem kon_inj (s t : T4) : ∀ j, kon s j = kon t j → s = t
  | 0, h => h
  | j+1, h => kon_inj s t j (congrArg Prod.fst h)

private theorem tW_anzahl (j : Nat) (l : SigD) (z : CD T4 j) :
    anzahlNN j (tWirk j l z) = anzahlNN j z := anzahl_tAb j l 0 z

private theorem top_wirkung (j : Nat) (e : Bool) (c : Fin 3) (a b : CD T4 j) :
    gAb (tEps (j+1)) (tPsi (j+1)) (j+1) [(e, c)] (a, b)
      = if e then (hoch (komp T4.malOm j) c.val b, hoch (komp T4.malOmq j) c.val a)
        else (hoch (komp T4.malOmq j) c.val a, hoch (komp T4.malOm j) c.val b) := by
  have hP : ∀ (m : Nat) (a b : CD T4 j), hoch (tPsi (j+1) (j+1)) m (a, b)
      = (hoch (komp T4.malOmq j) m a, hoch (komp T4.malOm j) m b) := by
    intro m a b
    induction m with
    | zero => rfl
    | succ m ih => simp only [hoch]; rw [ih, tPsi_top]
  simp only [gAb]
  rw [hP]
  cases e
  · rfl
  · show tEps (j+1) (j+1) (_, _) = _
    rw [tEps_top]; rfl

private theorem tW_kern : ∀ (j : Nat) (l : SigD), l.length = j + 1 →
    (∀ t : CD T4 j, tWirk j l t = t) → l = List.replicate (j+1) (false, 0)
  | 0, [(e, c)], _, h => by
    have h1 := h T4.eins
    have h2 := h T4.om
    have : ∀ (e : Bool) (c : Fin 3), hoch T4.quer e.toNat (hoch T4.malOmq c.val T4.eins) = T4.eins →
        hoch T4.quer e.toNat (hoch T4.malOmq c.val T4.om) = T4.om → e = false ∧ c = 0 := by decide
    obtain ⟨rfl, rfl⟩ := this e c h1 h2
    rfl
  | 0, [], h, _ => by simp at h
  | 0, _ :: _ :: _, h, _ => by simp at h
  | j+1, l, hl, h => by
    obtain ⟨l0, ⟨e, c⟩, rfl⟩ : ∃ l0 s, l = l0 ++ [s] := by
      have hne : l ≠ [] := by intro e; subst e; simp at hl
      exact ⟨l.dropLast, l.getLast hne, (List.dropLast_concat_getLast hne).symm⟩
    have hl0 : l0.length = j + 1 := by simpa using hl
    match l0, hl0 with
    | (e0, c0) :: l1, hl0 =>
      have hl1 : l1.length ≤ j := by simp only [List.length_cons] at hl0; omega
      have hz : ∀ a b : CD T4 j, gAb (tEps (j+1)) (tPsi (j+1)) 0 ((e0, c0) :: l1)
          (if e then (hoch (komp T4.malOm j) c.val b, hoch (komp T4.malOmq j) c.val a)
            else (hoch (komp T4.malOmq j) c.val a, hoch (komp T4.malOm j) c.val b)) = (a, b) := by
        intro a b
        have h1 := (gAb_append (tEps (j+1)) (tPsi (j+1)) ((e0, c0) :: l1) [(e, c)] 0 (a, b)).symm.trans
          ((tW (j+1) _ _).symm.trans (h (a, b)))
        rw [hl0, Nat.zero_add] at h1
        exact (congrArg (gAb (tEps (j+1)) (tPsi (j+1)) 0 ((e0, c0) :: l1))
          (top_wirkung j e c a b)).symm.trans h1
      have hmisch : ∀ L : CD T4 j → CD T4 j, (∀ x, anzahlNN j (L x) = anzahlNN j x) →
          (∀ a b : CD T4 j, L (hoch (komp T4.malOm j) c.val b) = a) → False := by
        intro L hL hab
        have h1 := hab (kon T4.null j) (kon T4.null j)
        have h2 := hab (kon T4.eins j) (kon T4.null j)
        rw [h1] at h2
        exact absurd (kon_inj _ _ j h2) (by decide)
      have hgut : e = e0 ∧ ∀ a : CD T4 j,
          tWirk j ((e0, c0) :: l1) (hoch (komp T4.malOmq j) c.val a) = a
            ∧ tWirk j ((e0, c0) :: l1) (hoch (komp T4.malOm j) c.val a) = a := by
        cases e <;> cases e0
        · refine ⟨rfl, fun a => ?_⟩
          have := hz a a
          erw [gAb_paar_null j _ c0 l1 hl1] at this
          exact ⟨congrArg Prod.fst this, congrArg Prod.snd this⟩
        · refine (hmisch _ (tW_anzahl j ((true, c0) :: l1)) fun a b => ?_).elim
          have := hz a b
          erw [gAb_paar_null j _ c0 l1 hl1] at this
          exact congrArg Prod.fst this
        · refine (hmisch _ (tW_anzahl j ((false, c0) :: l1)) fun a b => ?_).elim
          have := hz a b
          erw [gAb_paar_null j _ c0 l1 hl1] at this
          exact congrArg Prod.fst this
        · refine ⟨rfl, fun a => ?_⟩
          have := hz a a
          erw [gAb_paar_null j _ c0 l1 hl1] at this
          exact ⟨congrArg Prod.fst this, congrArg Prod.snd this⟩
      obtain ⟨he, hg⟩ := hgut
      have hc : c = 0 := by
        have h1 := (hg (kon T4.eins j)).1.trans (hg (kon T4.eins j)).2.symm
        have h2 := congrArg (tWirk j (((e0, c0) :: l1).map s3Inv)) h1
        rw [tW_inv j _ hl0, tW_inv j _ hl0] at h2
        have hc := fin3_fall c
        rcases hc with rfl | rfl | rfl
        · rfl
        · have h3 : komp T4.malOmq j (kon T4.eins j) = komp T4.malOm j (kon T4.eins j) := h2
          rw [kon_komp, kon_komp] at h3
          exact absurd (kon_inj _ _ j h3) (by decide)
        · have h3 : komp T4.malOmq j (komp T4.malOmq j (kon T4.eins j))
            = komp T4.malOm j (komp T4.malOm j (kon T4.eins j)) := h2
          rw [kon_komp, kon_komp, kon_komp, kon_komp] at h3
          exact absurd (kon_inj _ _ j h3) (by decide)
      subst hc
      have hrec := tW_kern j ((e0, c0) :: l1) hl0 (fun a => (hg a).1)
      have he0 : e0 = false := by
        rw [List.replicate_succ, List.cons.injEq] at hrec
        exact congrArg Prod.fst hrec.1
      rw [hrec, he, he0]
      exact List.replicate_succ'.symm

private theorem mem_alleSig : ∀ (k : Nat) (l : SigD), l ∈ alleSig k ↔ l.length = k
  | 0, l => by simp [alleSig]
  | k+1, [] => by simp [alleSig]
  | k+1, (e, c) :: l => by
    have hc := fin3_fall c
    have ih := mem_alleSig k l
    simp only [alleSig, List.mem_flatMap, List.map, List.length_cons, Nat.add_right_cancel_iff,
      List.mem_cons, List.cons.injEq, Prod.mk.injEq]
    constructor
    · rintro ⟨l', hl', h⟩
      have : l = l' := by grind
      rw [this]; exact (mem_alleSig k l').1 hl'
    · intro h
      refine ⟨l, ih.2 h, ?_⟩
      rcases hc with rfl | rfl | rfl <;> cases e <;> simp

private theorem alleSig_nodup : ∀ k : Nat, (alleSig k).Nodup
  | 0 => by simp [alleSig]
  | k+1 => by
    have ih := alleSig_nodup k
    unfold List.Nodup at *
    simp only [alleSig]
    rw [List.pairwise_flatMap]
    constructor
    · intro l _
      simp
    · refine ih.imp ?_
      intro l l' hne x hx y hy e
      simp only [List.mem_map] at hx hy
      obtain ⟨s, _, rfl⟩ := hx
      obtain ⟨s', _, rfl⟩ := hy
      exact hne (List.cons.inj e).2

private theorem alleSig_length : ∀ k : Nat, (alleSig k).length = 6 ^ k
  | 0 => rfl
  | k+1 => by
    have : ∀ L : List SigD, (L.flatMap (fun l =>
        [(false, (0 : Fin 3)), (false, 1), (false, 2), (true, 0), (true, 1), (true, 2)].map
          (fun s => s :: l))).length = L.length * 6 := by
      intro L
      induction L with
      | nil => rfl
      | cons l L ih => rw [List.flatMap_cons, List.length_append, ih]; simp; omega
    simp only [alleSig]
    rw [this, alleSig_length k, Nat.pow_succ]

private theorem t4Gleich_iff : ∀ (j : Nat) (a b : CD T4 j), t4Gleich j a b = true ↔ a = b
  | 0, _, _ => decide_eq_true_iff
  | j+1, (a, b), (c, d) => by
    show (t4Gleich j a c && t4Gleich j b d) = true ↔ _
    rw [Bool.and_eq_true, t4Gleich_iff j a c, t4Gleich_iff j b d]
    exact ⟨fun h => Prod.ext h.1 h.2, fun h => ⟨congrArg Prod.fst h, congrArg Prod.snd h⟩⟩

private theorem inBahn_sig (j : Nat) (y z : CD T4 j) :
    inBahn j y z = true ↔ ∃ l : SigD, l.length = j + 1 ∧ tWirk j l y = z := by
  simp only [inBahn, List.any_eq_true, mem_alleSig, t4Gleich_iff]

private theorem bahn_refl (j : Nat) (y : CD T4 j) : inBahn j y y = true :=
  (inBahn_sig j y y).2 ⟨List.replicate (j+1) (false, 0), List.length_replicate, tW_eins j _ y⟩

private theorem vertreter_spec (j : Nat) : ∀ (m : Nat) (L : List (CD T4 j)), L.length ≤ m →
    (∀ y ∈ vertreter j m L, y ∈ L)
      ∧ (vertreter j m L).Pairwise (fun y z => inBahn j y z = false)
      ∧ ∀ z ∈ L, ∃ y ∈ vertreter j m L, inBahn j y z = true
  | 0, L, h => by
    have : L = [] := List.length_eq_zero_iff.1 (by omega)
    subst this
    simp [vertreter]
  | m+1, [], _ => by simp [vertreter]
  | m+1, y :: r, h => by
    have hf : (r.filter (fun z => !inBahn j y z)).length ≤ m := by
      have := List.length_filter_le (fun z => !inBahn j y z) r
      simp only [List.length_cons] at h
      omega
    obtain ⟨h1, h2, h3⟩ := vertreter_spec j m _ hf
    simp only [vertreter]
    refine ⟨?_, ?_, ?_⟩
    · intro x hx
      rcases List.mem_cons.1 hx with rfl | hx
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (List.mem_filter.1 (h1 x hx)).1
    · refine List.pairwise_cons.2 ⟨fun x hx => ?_, h2⟩
      simpa using (List.mem_filter.1 (h1 x hx)).2
    · intro z hz
      by_cases hyz : inBahn j y z = true
      · exact ⟨y, List.mem_cons_self, hyz⟩
      · have hz' : z ∈ r.filter (fun z => !inBahn j y z) := by
          rcases List.mem_cons.1 hz with rfl | hz
          · exact absurd (bahn_refl j z) hyz
          · exact List.mem_filter.2 ⟨hz, by simpa using hyz⟩
        obtain ⟨x, hx, hxz⟩ := h3 z hz'
        exact ⟨x, List.mem_cons_of_mem _ hx, hxz⟩

/-! ## Hilfssätze: die Hebungen im Turm -/

private theorem basis_null_succ {F : Type} [CommRing F] (n : Nat) :
    basis (α := F) (n+1) 0 = ((basis n 0, null n) : CD F n × CD F n) := by
  refine Prod.ext rfl ?_
  show ofFn n (fun c => if 2^n + c = 0 then (1 : F) else 0) = null n
  apply koord_ext
  intro i hi
  have : ¬ (2^n + i = 0) := by have := Nat.two_pow_pos n; omega
  rw [koord_ofFn n _ i hi, koord_null]
  simp only [this, ↓reduceIte]

private theorem smul_null' {F : Type} [CommRing F] (n : Nat) (c : F) :
    smul n c (null n) = null n := by cd_linear

/-- Der Realteil über die Konjugation: `Re x = (x + x̄)/2`. -/
private theorem reT_conj {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) : ∀ (n : Nat) (x : CD F n),
    reT n x = smul n h (add n x (conj n x))
  | 0, x => by
    have : ∀ a : F, a * 1 = h * (a + a) := fun a => by grind
    exact this x
  | n+1, (a, b) => by
    have ih := reT_conj h2 n a
    simp only [reT, eins, re0] at ih ⊢
    rw [basis_null_succ]
    show ((smul n (re0 n a) (basis n 0), smul n (re0 n a) (null n)) : CD F n × CD F n)
      = (smul n h (add n a (conj n a)), smul n h (add n b (neg n b)))
    rw [ih, smul_null']
    congr 1
    cd_linear

section Heben
set_option linter.unusedSectionVars false
variable {F : Type} [Field F]

/-- Linear, multiplikativ und mit der Konjugation vertauschbar. -/
private structure Gut (n : Nat) (θ : CD F n → CD F n) : Prop where
  aut : IstAut n θ
  konj : ∀ x, θ (conj n x) = conj n (θ x)

private theorem Gut.neg {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ) (x : CD F n) :
    θ (neg n x) = neg n (θ x) := by
  have h : ∀ x : CD F n, QSFormal.Kopienturm.neg n x = smul n (-1 : F) x := fun x => by cd_linear
  rw [h, h, g.aut.homogen]

private theorem Gut.sub {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ) (x y : CD F n) :
    θ (sub n x y) = sub n (θ x) (θ y) := by
  have h : ∀ x y : CD F n, QSFormal.Kopienturm.sub n x y
      = add n x (QSFormal.Kopienturm.neg n y) := fun x y => by cd_linear
  rw [h, h, g.aut.additiv, g.neg]

private theorem Gut.reT {h : F} (h2 : 2 * h = 1) {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ)
    (x : CD F n) : θ (reT n x) = reT n (θ x) := by
  rw [reT_conj h2, reT_conj h2, g.aut.homogen, g.aut.additiv, g.konj]

private theorem Gut.imT {h : F} (h2 : 2 * h = 1) {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ)
    (x : CD F n) : θ (imT n x) = imT n (θ x) := by
  simp only [QSFormal.Kopienturm.imT]
  rw [g.sub, g.reT h2]

private theorem Gut.hebe {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ) : Gut (n+1) (hebe n θ) where
  aut := {
    additiv := fun x y => Prod.ext (g.aut.additiv x.1 y.1) (g.aut.additiv x.2 y.2)
    homogen := fun c x => Prod.ext (g.aut.homogen c x.1) (g.aut.homogen c x.2)
    multiplikativ := fun x y => by
      refine Prod.ext ?_ ?_
      · show θ (QSFormal.Kopienturm.sub n (mul n x.1 y.1) (mul n (conj n y.2) x.2))
          = QSFormal.Kopienturm.sub n (mul n (θ x.1) (θ y.1)) (mul n (conj n (θ y.2)) (θ x.2))
        rw [g.sub, g.aut.multiplikativ, g.aut.multiplikativ, g.konj]
      · show θ (add n (mul n y.2 x.1) (mul n x.2 (conj n y.1)))
          = add n (mul n (θ y.2) (θ x.1)) (mul n (θ x.2) (conj n (θ y.1)))
        rw [g.aut.additiv, g.aut.multiplikativ, g.aut.multiplikativ, g.konj]
    injektiv := fun x y e => Prod.ext (g.aut.injektiv _ _ (congrArg Prod.fst e))
      (g.aut.injektiv _ _ (congrArg Prod.snd e))
    surjektiv := fun y => by
      obtain ⟨a, ha⟩ := g.aut.surjektiv y.1
      obtain ⟨b, hb⟩ := g.aut.surjektiv y.2
      exact ⟨(a, b), Prod.ext ha hb⟩ }
  konj := fun x => Prod.ext (g.konj x.1) (g.neg x.2)

private theorem Gut.eps_vert {n : Nat} {θ : CD F n → CD F n} (g : Gut n θ) (x : CD F (n+1)) :
    eps n (QSFormal.Kopienturm.hebe n θ x) = QSFormal.Kopienturm.hebe n θ (eps n x) :=
  Prod.ext rfl (g.neg x.2).symm

private theorem Gut.psi_vert {h : F} (h2 : 2 * h = 1) (w : F) {n : Nat} {θ : CD F n → CD F n}
    (g : Gut n θ) (x : CD F (n+1)) :
    psi h w n (QSFormal.Kopienturm.hebe n θ x) = QSFormal.Kopienturm.hebe n θ (psi h w n x) := by
  refine Prod.ext ?_ ?_
  · show add n (QSFormal.Kopienturm.sub n _ _) _ = θ (add n (QSFormal.Kopienturm.sub n _ _) _)
    rw [g.aut.additiv, g.sub, g.aut.homogen, g.aut.homogen, g.reT h2, g.imT h2, g.imT h2]; rfl
  · show QSFormal.Kopienturm.sub n (QSFormal.Kopienturm.sub n _ _) _
      = θ (QSFormal.Kopienturm.sub n (QSFormal.Kopienturm.sub n _ _) _)
    rw [g.sub, g.sub, g.aut.homogen, g.aut.homogen, g.reT h2, g.imT h2, g.imT h2]; rfl

private theorem epsAuf_top (n : Nat) : epsAuf (F := F) (n+1) (n+1) = eps n := by
  funext x; simp only [epsAuf, ↓reduceIte]
private theorem epsAuf_heb (t n : Nat) (ht : n + 1 ≠ t) :
    epsAuf (F := F) t (n+1) = hebe n (epsAuf t n) := by
  funext x; simp only [epsAuf, ht, ↓reduceIte]
private theorem psiAuf_top (h w : F) (n : Nat) : psiAuf h w (n+1) (n+1) = psi h w n := by
  funext x; simp only [psiAuf, ↓reduceIte]
private theorem psiAuf_heb (h w : F) (t n : Nat) (ht : n + 1 ≠ t) :
    psiAuf h w t (n+1) = hebe n (psiAuf h w t n) := by
  funext x; simp only [psiAuf, ht, ↓reduceIte]

private theorem auf_gut {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (t : Nat) (ht : 1 ≤ t) :
    ∀ n, t ≤ n → Gut n (epsAuf (F := F) t n) ∧ Gut n (psiAuf h w t n)
  | 0, h => absurd h (by omega)
  | n+1, hn => by
    by_cases e : n + 1 = t
    · subst e
      rw [epsAuf_top, psiAuf_top]
      exact ⟨⟨eps_aut n, fun x => (eps_psi_relationen h2 hw n x).2.2.2.1⟩,
        ⟨psi_aut h2 hw n, fun x => (eps_psi_relationen h2 hw n x).2.2.2.2⟩⟩
    · rw [epsAuf_heb t n e, psiAuf_heb h w t n e]
      obtain ⟨g1, g2⟩ := auf_gut h2 hw t ht n (by omega)
      exact ⟨g1.hebe, g2.hebe⟩

private theorem auf_rel {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (t : Nat) (ht : 1 ≤ t) :
    ∀ n, t ≤ n → ∀ x : CD F n, epsAuf t n (epsAuf t n x) = x
      ∧ psiAuf h w t n (psiAuf h w t n (psiAuf h w t n x)) = x
      ∧ epsAuf t n (psiAuf h w t n (epsAuf t n x)) = psiAuf h w t n (psiAuf h w t n x)
  | 0, h, _ => absurd h (by omega)
  | n+1, hn, x => by
    by_cases e : n + 1 = t
    · subst e
      rw [epsAuf_top, psiAuf_top]
      have := eps_psi_relationen h2 hw n x
      exact ⟨this.1, this.2.1, this.2.2.1⟩
    · rw [epsAuf_heb t n e, psiAuf_heb h w t n e]
      have a := auf_rel h2 hw t ht n (by omega) x.1
      have b := auf_rel h2 hw t ht n (by omega) x.2
      exact ⟨Prod.ext a.1 b.1, Prod.ext a.2.1 b.2.1, Prod.ext a.2.2 b.2.2⟩

private theorem auf_vert {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (t t' : Nat) (ht : 1 ≤ t)
    (ht' : 1 ≤ t') (htt : t ≠ t') : ∀ n, t ≤ n → t' ≤ n → ∀ x : CD F n,
    epsAuf t n (epsAuf t' n x) = epsAuf t' n (epsAuf t n x)
      ∧ epsAuf t n (psiAuf h w t' n x) = psiAuf h w t' n (epsAuf t n x)
      ∧ psiAuf h w t n (psiAuf h w t' n x) = psiAuf h w t' n (psiAuf h w t n x)
  | 0, h, _, _ => absurd h (by omega)
  | n+1, hn, hn', x => by
    by_cases e : n + 1 = t
    · subst e
      obtain ⟨g1, g2⟩ := auf_gut h2 hw t' ht' n (by omega)
      rw [epsAuf_top, psiAuf_top, epsAuf_heb t' n htt, psiAuf_heb h w t' n htt]
      exact ⟨g1.eps_vert x, g2.eps_vert x, g2.psi_vert h2 w x⟩
    · by_cases e' : n + 1 = t'
      · subst e'
        obtain ⟨g1, g2⟩ := auf_gut h2 hw t ht n (by omega)
        rw [epsAuf_top, psiAuf_top, epsAuf_heb t n e, psiAuf_heb h w t n e]
        exact ⟨(g1.eps_vert x).symm, (g1.psi_vert h2 w x).symm, (g2.psi_vert h2 w x).symm⟩
      · rw [epsAuf_heb t n e, psiAuf_heb h w t n e, epsAuf_heb t' n e', psiAuf_heb h w t' n e']
        have a := auf_vert h2 hw t t' ht ht' htt n (by omega) (by omega) x.1
        have b := auf_vert h2 hw t t' ht ht' htt n (by omega) (by omega) x.2
        exact ⟨Prod.ext a.1 b.1, Prod.ext a.2.1 b.2.1, Prod.ext a.2.2 b.2.2⟩

private theorem auf_ord {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (h3 : (3 : F) ≠ 0)
    (t : Nat) (ht : 1 ≤ t) : ∀ n, t ≤ n →
    (∃ x : CD F n, epsAuf t n x ≠ x) ∧ (2 ≤ t → ∃ x : CD F n, psiAuf h w t n x ≠ x)
  | 0, h => absurd h (by omega)
  | n+1, hn => by
    by_cases e : n + 1 = t
    · subst e
      rw [epsAuf_top, psiAuf_top]
      match n with
      | 0 =>
        refine ⟨⟨((0 : F), (1 : F)), fun e => ?_⟩, fun h => absurd h (by omega)⟩
        have e1 : -(1 : F) = 1 := congrArg Prod.snd e
        have : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
        grind
      | n+1 =>
        have := eps_psi_ordnung h2 hw h3 (n+1) (by omega)
        exact ⟨this.1, fun _ => this.2.1⟩
    · rw [epsAuf_heb t n e, psiAuf_heb h w t n e]
      obtain ⟨⟨x, hx⟩, b⟩ := auf_ord h2 hw h3 t ht n (by omega)
      refine ⟨⟨(x, x), fun e => hx (congrArg Prod.fst e)⟩, fun h => ?_⟩
      obtain ⟨y, hy⟩ := b h
      exact ⟨(y, y), fun e => hy (congrArg Prod.fst e)⟩

end Heben

/-! ## Hilfssätze: die Brücke von den Kopien zu den Tupeln -/

section Bruecke
set_option linter.unusedSectionVars false
variable {F : Type} [Field F]

/-- `ε_{i+4}` auf den Richtungen `v`: Vorzeichenwechsel der zweiten Hälfte in der Stufe `i`. -/
private def dE : (k : Nat) → Nat → CD F k → CD F k
  | 0, _, v => v
  | k+1, i, v => if i = k then (v.1, neg k v.2) else (dE k i v.1, dE k i v.2)

/-- `ψ_{i+4}` auf den Richtungen `v`. -/
private def dP (h w : F) : (k : Nat) → Nat → CD F k → CD F k
  | 0, _, v => v
  | k+1, i, v =>
    if i = k then
      (add k (neg k (smul k h v.1)) (smul k (h * w) v.2),
       sub k (neg k (smul k (h * w) v.1)) (smul k h v.2))
    else (dP h w k i v.1, dP h w k i v.2)

private theorem el_paar (k : Nat) (a b : CD F k) (c : F) (p : CD F 3) :
    el (k+1) ((a, b) : CD F k × CD F k) c p
      = ((el k a c p, el k b 0 p) : CD F (k+3) × CD F (k+3)) := by
  unfold el
  refine Prod.ext rfl ?_
  have hb : (basis (α := F) ((k+3)+1) 0).2 = null (k+3) :=
    congrArg Prod.snd (basis_null_succ (F := F) (k+3))
  show add (k+3) (smul (k+3) c (basis (α := F) ((k+3)+1) 0).2) (tensor k p b)
    = add (k+3) (smul (k+3) 0 (basis (k+3) 0)) (tensor k p b)
  rw [hb]
  cd_linear

private theorem re0_koord : ∀ (n : Nat) (x : CD F n), re0 n x = koord n x 0
  | 0, _ => rfl
  | n+1, x => by
    simp only [re0, koord, Nat.zero_testBit, Bool.false_eq_true, ↓reduceIte]
    exact re0_koord n x.1

private theorem re0_el (k : Nat) (v : CD F k) (c : F) (p : CD F 3) (hp : reO p = 0) :
    re0 (k+3) (el k v c p) = c := by
  have h8 : (0 : Nat) < 2^(k+3) := Nat.two_pow_pos _
  have r : koord 3 p 0 = 0 := hp
  rw [re0_koord]
  unfold el
  rw [koord_add, koord_smul, koord_basis _ _ _ h8, koord_tensor, r]
  simp only [↓reduceIte]
  grind

private theorem eps_el (k : Nat) (a b : CD F k) (c : F) (p : CD F 3) :
    eps (k+3) (el (k+1) ((a, b) : CD F k × CD F k) c p)
      = el (k+1) ((a, neg k b) : CD F k × CD F k) c p := by
  rw [el_paar, el_paar]
  refine Prod.ext rfl ?_
  show neg (k+3) (el k b 0 p) = el k (neg k b) 0 p
  unfold el
  cd_linear

private theorem psi_el (h w : F) (k : Nat) (a b : CD F k) (c : F) (p : CD F 3) (hp : reO p = 0) :
    psi h w (k+3) (el (k+1) ((a, b) : CD F k × CD F k) c p)
      = el (k+1) ((add k (neg k (smul k h a)) (smul k (h * w) b),
          sub k (neg k (smul k (h * w) a)) (smul k h b)) : CD F k × CD F k) c p := by
  rw [el_paar, el_paar]
  have ra := re0_el k a c p hp
  have rb := re0_el k b 0 p hp
  unfold psi reT imT reT eins
  refine Prod.ext ?_ ?_
  · simp only [ra, rb]
    unfold el
    cd_linear
  · simp only [ra, rb]
    unfold el
    cd_linear

private theorem epsAuf_el (p : CD F 3) : ∀ (k i : Nat), i < k → ∀ (v : CD F k) (c : F),
    epsAuf (i+4) (k+3) (el k v c p) = el k (dE k i v) c p
  | 0, _, h, _, _ => absurd h (by omega)
  | k+1, i, hi, (a, b), c => by
    show epsAuf (i+4) ((k+3)+1) _ = _
    by_cases e : i = k
    · subst e
      refine (congrFun (epsAuf_top (F := F) (i+3)) _).trans ?_
      simp only [dE, ↓reduceIte]
      exact eps_el i a b c p
    · rw [epsAuf_heb _ _ (by omega)]
      simp only [dE, e, ↓reduceIte]
      refine (congrArg _ (el_paar k a b c p)).trans (Eq.trans ?_ (el_paar k _ _ c p).symm)
      exact Prod.ext (epsAuf_el p k i (by omega) a c) (epsAuf_el p k i (by omega) b 0)

private theorem psiAuf_el (h w : F) (p : CD F 3) (hp : reO p = 0) :
    ∀ (k i : Nat), i < k → ∀ (v : CD F k) (c : F),
    psiAuf h w (i+4) (k+3) (el k v c p) = el k (dP h w k i v) c p
  | 0, _, h, _, _ => absurd h (by omega)
  | k+1, i, hi, (a, b), c => by
    show psiAuf h w (i+4) ((k+3)+1) _ = _
    by_cases e : i = k
    · subst e
      refine (congrFun (psiAuf_top h w (i+3)) _).trans ?_
      simp only [dP, ↓reduceIte]
      exact psi_el h w i a b c p hp
    · rw [psiAuf_heb _ _ _ _ (by omega)]
      simp only [dP, e, ↓reduceIte]
      refine (congrArg _ (el_paar k a b c p)).trans (Eq.trans ?_ (el_paar k _ _ c p).symm)
      exact Prod.ext (psiAuf_el h w p hp k i (by omega) a c)
        (psiAuf_el h w p hp k i (by omega) b 0)

/-- `tEps` auf den komplexen Komponenten. -/
private def cE : (j : Nat) → Nat → CD (Cx F) j → CD (Cx F) j
  | 0, _, z => Cx.quer z
  | j+1, i, z =>
    if i = j + 1 then (z.2, z.1)
    else if i = 0 then (cE j 0 z.2, cE j 0 z.1)
    else (cE j i z.1, cE j i z.2)

/-- `tPsi` auf den komplexen Komponenten. -/
private def cP (h w : F) : (j : Nat) → Nat → CD (Cx F) j → CD (Cx F) j
  | 0, _, z => HMul.hMul (α := Cx F) (β := Cx F) (γ := Cx F) ⟨-h, -(h * w)⟩ z
  | j+1, i, z =>
    if i = j + 1 then
      (komp (fun c => (⟨-h, -(h * w)⟩ : Cx F) * c) j z.1, komp (fun c => (⟨-h, h * w⟩ : Cx F) * c) j z.2)
    else (cP h w j i z.1, cP h w j i z.2)

private theorem kI_add : ∀ (j : Nat) (x y : CD (Cx F) j),
    komp Cx.malI j (add j x y) = add j (komp Cx.malI j x) (komp Cx.malI j y)
      ∧ komp Cx.malI j (sub j x y) = sub j (komp Cx.malI j x) (komp Cx.malI j y)
  | 0, x, y => by
    have : ∀ x y : Cx F, Cx.malI (x + y) = Cx.malI x + Cx.malI y
        ∧ Cx.malI (x - y) = Cx.malI x - Cx.malI y := fun x y => by
      constructor <;> apply Cx.ext <;> simp only [Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im] <;> grind
    exact this x y
  | j+1, x, y => ⟨Prod.ext (kI_add j x.1 y.1).1 (kI_add j x.2 y.2).1,
      Prod.ext (kI_add j x.1 y.1).2 (kI_add j x.2 y.2).2⟩

/-- Antilinear über `i`. -/
private theorem cE_null_lin : ∀ (j : Nat) (x y : CD (Cx F) j),
    cE j 0 (add j x (komp Cx.malI j y)) = sub j (cE j 0 x) (komp Cx.malI j (cE j 0 y))
      ∧ cE j 0 (sub j x (komp Cx.malI j y)) = add j (cE j 0 x) (komp Cx.malI j (cE j 0 y))
  | 0, x, y => by
    have : ∀ x y : Cx F, Cx.quer (x + Cx.malI y) = Cx.quer x - Cx.malI (Cx.quer y)
        ∧ Cx.quer (x - Cx.malI y) = Cx.quer x + Cx.malI (Cx.quer y) := fun x y => by
      constructor <;> apply Cx.ext <;>
        simp only [Cx.quer, Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im] <;> grind
    exact this x y
  | j+1, (x1, x2), (y1, y2) => by
    have a := cE_null_lin j x1 y1
    have b := cE_null_lin j x2 y2
    simp only [cE, ↓reduceIte, show ¬ (0 = j+1) by omega]
    exact ⟨Prod.ext b.1 a.1, Prod.ext b.2 a.2⟩

private theorem cE_lin : ∀ (j i : Nat), i ≠ 0 → i ≤ j → ∀ (x y : CD (Cx F) j),
    cE j i (add j x (komp Cx.malI j y)) = add j (cE j i x) (komp Cx.malI j (cE j i y))
      ∧ cE j i (sub j x (komp Cx.malI j y)) = sub j (cE j i x) (komp Cx.malI j (cE j i y))
  | 0, _, h0, hi, _, _ => absurd (Nat.le_zero.mp hi) h0
  | j+1, i, h0, hi, (x1, x2), (y1, y2) => by
    by_cases h : i = j + 1
    · simp only [cE, h, ↓reduceIte]
      exact ⟨rfl, rfl⟩
    · have a := cE_lin j i h0 (by omega) x1 y1
      have b := cE_lin j i h0 (by omega) x2 y2
      simp only [cE, h, h0, ↓reduceIte]
      exact ⟨Prod.ext a.1 b.1, Prod.ext a.2 b.2⟩

/-- Rechenregeln für `χ` in der obersten Verdopplung. -/
private theorem oben_eps : ∀ (j : Nat) (x y : CD (Cx F) j),
    add j x (komp Cx.malI j (komp (fun c => -c) j y)) = sub j x (komp Cx.malI j y)
      ∧ sub j x (komp Cx.malI j (komp (fun c => -c) j y)) = add j x (komp Cx.malI j y)
  | 0, x, y => by
    have : ∀ x y : Cx F, x + Cx.malI (-y) = x - Cx.malI y ∧ x - Cx.malI (-y) = x + Cx.malI y :=
      fun x y => by
        constructor <;> apply Cx.ext <;>
          simp only [Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im, Cx.neg_re, Cx.neg_im] <;>
          grind
    exact this x y
  | j+1, x, y => ⟨Prod.ext (oben_eps j x.1 y.1).1 (oben_eps j x.2 y.2).1,
      Prod.ext (oben_eps j x.1 y.1).2 (oben_eps j x.2 y.2).2⟩

/-- `-h x + hw y` und `-hw x - h y` komponentenweise. -/
private def mP (h w : F) (x y : Cx F) : Cx F := -(Cx.skal h x) + Cx.skal (h * w) y
private def mQ (h w : F) (x y : Cx F) : Cx F := -(Cx.skal (h * w) x) - Cx.skal h y

private theorem oben_psi (h w : F) : ∀ (j : Nat) (x y : CD (Cx F) j),
    add j (komp2 (mP h w) j x y) (komp Cx.malI j (komp2 (mQ h w) j x y))
        = komp (fun c => (⟨-h, -(h * w)⟩ : Cx F) * c) j (add j x (komp Cx.malI j y))
      ∧ sub j (komp2 (mP h w) j x y) (komp Cx.malI j (komp2 (mQ h w) j x y))
        = komp (fun c => (⟨-h, h * w⟩ : Cx F) * c) j (sub j x (komp Cx.malI j y))
  | 0, x, y => by
    have : ∀ x y : Cx F, mP h w x y + Cx.malI (mQ h w x y)
          = (⟨-h, -(h * w)⟩ : Cx F) * (x + Cx.malI y)
        ∧ mP h w x y - Cx.malI (mQ h w x y) = (⟨-h, h * w⟩ : Cx F) * (x - Cx.malI y) :=
      fun x y => by
        constructor <;> apply Cx.ext <;>
          simp only [mP, mQ, Cx.skal, Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im,
            Cx.neg_re, Cx.neg_im, Cx.mul_re, Cx.mul_im] <;> grind
    exact this x y
  | j+1, x, y => ⟨Prod.ext (oben_psi h w j x.1 y.1).1 (oben_psi h w j x.2 y.2).1,
      Prod.ext (oben_psi h w j x.1 y.1).2 (oben_psi h w j x.2 y.2).2⟩

/-- `cP` ist linear über `i`. -/
private theorem kmul_lin (d : Cx F) : ∀ (j : Nat) (x y : CD (Cx F) j),
    komp (fun c => d * c) j (add j x (komp Cx.malI j y))
        = add j (komp (fun c => d * c) j x) (komp Cx.malI j (komp (fun c => d * c) j y))
      ∧ komp (fun c => d * c) j (sub j x (komp Cx.malI j y))
        = sub j (komp (fun c => d * c) j x) (komp Cx.malI j (komp (fun c => d * c) j y))
  | 0, x, y => by
    have : ∀ x y : Cx F, d * (x + Cx.malI y) = d * x + Cx.malI (d * y)
        ∧ d * (x - Cx.malI y) = d * x - Cx.malI (d * y) := fun x y => by
      constructor <;> apply Cx.ext <;>
        simp only [Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im, Cx.mul_re, Cx.mul_im] <;>
        grind
    exact this x y
  | j+1, x, y => ⟨Prod.ext (kmul_lin d j x.1 y.1).1 (kmul_lin d j x.2 y.2).1,
      Prod.ext (kmul_lin d j x.1 y.1).2 (kmul_lin d j x.2 y.2).2⟩

private theorem cP_lin (h w : F) : ∀ (j i : Nat) (x y : CD (Cx F) j),
    cP h w j i (add j x (komp Cx.malI j y))
        = add j (cP h w j i x) (komp Cx.malI j (cP h w j i y))
      ∧ cP h w j i (sub j x (komp Cx.malI j y))
        = sub j (cP h w j i x) (komp Cx.malI j (cP h w j i y))
  | 0, _, x, y => kmul_lin ⟨-h, -(h * w)⟩ 0 x y
  | j+1, i, (x1, x2), (y1, y2) => by
    by_cases e : i = j + 1
    · simp only [cP, e, ↓reduceIte]
      have a := kmul_lin (⟨-h, -(h * w)⟩ : Cx F) j x1 y1
      have b := kmul_lin (⟨-h, h * w⟩ : Cx F) j x2 y2
      exact ⟨Prod.ext a.1 b.1, Prod.ext a.2 b.2⟩
    · simp only [cP, e, ↓reduceIte]
      have a := cP_lin h w j i x1 y1
      have b := cP_lin h w j i x2 y2
      exact ⟨Prod.ext a.1 b.1, Prod.ext a.2 b.2⟩

private theorem chi_neg' : ∀ (j : Nat) (v : CD F (j+1)),
    chi j (neg (j+1) v) = komp (fun c => -c) j (chi j v) := by
  intro j v
  have h1 : neg (j+1) v = smul (j+1) (-1 : F) v := by cd_linear
  rw [h1, chi_smul]
  congr 1
  funext c
  apply Cx.ext <;> simp only [Cx.skal, Cx.neg_re, Cx.neg_im] <;> grind

private theorem chi_paar (j : Nat) (a b : CD F (j+1)) :
    chi (j+1) ((a, b) : CD F (j+1) × CD F (j+1))
      = ((add j (chi j a) (komp Cx.malI j (chi j b)), sub j (chi j a) (komp Cx.malI j (chi j b)))
          : CD (Cx F) j × CD (Cx F) j) := rfl

private theorem chi_dE : ∀ (j i : Nat), i ≤ j → ∀ v : CD F (j+1),
    chi j (dE (j+1) i v) = cE j i (chi j v)
  | 0, i, hi, v => by
    have : i = 0 := by omega
    subst this
    rfl
  | j+1, i, hi, (a, b) => by
    by_cases e : i = j + 1
    · show chi (j+1) (if i = j + 1 then (a, neg (j+1) b) else (dE (j+1) i a, dE (j+1) i b)) = _
      rw [cE]
      simp only [e, ↓reduceIte]
      rw [chi_paar, chi_paar, chi_neg', (oben_eps j _ _).1, (oben_eps j _ _).2]
    · by_cases h0 : i = 0
      · subst h0
        show chi (j+1) (if 0 = j + 1 then (a, neg (j+1) b) else (dE (j+1) 0 a, dE (j+1) 0 b)) = _
        rw [cE]
        simp only [show ¬ (0 = j + 1) by omega, ↓reduceIte]
        rw [chi_paar, chi_paar, chi_dE j 0 (by omega), chi_dE j 0 (by omega),
          (cE_null_lin j _ _).1, (cE_null_lin j _ _).2]
      · show chi (j+1) (if i = j + 1 then (a, neg (j+1) b) else (dE (j+1) i a, dE (j+1) i b)) = _
        rw [cE]
        simp only [e, h0, ↓reduceIte]
        rw [chi_paar, chi_paar, chi_dE j i (by omega), chi_dE j i (by omega),
          (cE_lin j i h0 (by omega) _ _).1, (cE_lin j i h0 (by omega) _ _).2]

private theorem chi_mPQ (h w : F) : ∀ (j : Nat) (a b : CD F (j+1)),
    chi j (add (j+1) (neg (j+1) (smul (j+1) h a)) (smul (j+1) (h * w) b))
        = komp2 (mP h w) j (chi j a) (chi j b)
      ∧ chi j (sub (j+1) (neg (j+1) (smul (j+1) (h * w) a)) (smul (j+1) h b))
        = komp2 (mQ h w) j (chi j a) (chi j b)
  | 0, _, _ => ⟨rfl, rfl⟩
  | j+1, (a, a'), (b, b') => by
    have m1 : ∀ (j : Nat) (x y x' y' : CD (Cx F) j),
        add j (komp2 (mP h w) j x y) (komp Cx.malI j (komp2 (mP h w) j x' y'))
            = komp2 (mP h w) j (add j x (komp Cx.malI j x')) (add j y (komp Cx.malI j y'))
          ∧ sub j (komp2 (mP h w) j x y) (komp Cx.malI j (komp2 (mP h w) j x' y'))
            = komp2 (mP h w) j (sub j x (komp Cx.malI j x')) (sub j y (komp Cx.malI j y'))
          ∧ add j (komp2 (mQ h w) j x y) (komp Cx.malI j (komp2 (mQ h w) j x' y'))
            = komp2 (mQ h w) j (add j x (komp Cx.malI j x')) (add j y (komp Cx.malI j y'))
          ∧ sub j (komp2 (mQ h w) j x y) (komp Cx.malI j (komp2 (mQ h w) j x' y'))
            = komp2 (mQ h w) j (sub j x (komp Cx.malI j x')) (sub j y (komp Cx.malI j y')) := by
      intro j
      induction j with
      | zero =>
        have : ∀ x y x' y' : Cx F,
            mP h w x y + Cx.malI (mP h w x' y') = mP h w (x + Cx.malI x') (y + Cx.malI y')
            ∧ mP h w x y - Cx.malI (mP h w x' y') = mP h w (x - Cx.malI x') (y - Cx.malI y')
            ∧ mQ h w x y + Cx.malI (mQ h w x' y') = mQ h w (x + Cx.malI x') (y + Cx.malI y')
            ∧ mQ h w x y - Cx.malI (mQ h w x' y') = mQ h w (x - Cx.malI x') (y - Cx.malI y') :=
          fun x y x' y' => by
            and_intros <;> apply Cx.ext <;>
              simp only [mP, mQ, Cx.skal, Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im,
                Cx.neg_re, Cx.neg_im] <;> grind
        exact this
      | succ j ih =>
        intro x y x' y'
        have a := ih x.1 y.1 x'.1 y'.1
        have b := ih x.2 y.2 x'.2 y'.2
        exact ⟨Prod.ext a.1 b.1, Prod.ext a.2.1 b.2.1, Prod.ext a.2.2.1 b.2.2.1,
          Prod.ext a.2.2.2 b.2.2.2⟩
    have ha := chi_mPQ h w j a b
    have hb := chi_mPQ h w j a' b'
    have m := m1 j (chi j a) (chi j b) (chi j a') (chi j b')
    constructor
    · refine (chi_paar j _ _).trans ?_
      erw [ha.1, hb.1, m.1, m.2.1]; rfl
    · refine (chi_paar j _ _).trans ?_
      erw [ha.2, hb.2, m.2.2.1, m.2.2.2]; rfl

private theorem chi_dP (h w : F) : ∀ (j i : Nat), i ≤ j → ∀ v : CD F (j+1),
    chi j (dP h w (j+1) i v) = cP h w j i (chi j v)
  | 0, i, hi, v => by
    have : i = 0 := by omega
    subst this
    have : ∀ a b : F, (⟨-(h * a) + (h * w) * b, -((h * w) * a) - h * b⟩ : Cx F)
        = (⟨-h, -(h * w)⟩ : Cx F) * ⟨a, b⟩ := fun a b => by
      apply Cx.ext <;> simp only [Cx.mul_re, Cx.mul_im] <;> grind
    exact this v.1 v.2
  | j+1, i, hi, (a, b) => by
    by_cases e : i = j + 1
    · show chi (j+1) (if i = j + 1 then
          (add (j+1) (neg (j+1) (smul (j+1) h a)) (smul (j+1) (h * w) b),
            sub (j+1) (neg (j+1) (smul (j+1) (h * w) a)) (smul (j+1) h b))
          else (dP h w (j+1) i a, dP h w (j+1) i b)) = _
      rw [cP]
      simp only [e, ↓reduceIte]
      rw [chi_paar, chi_paar, (chi_mPQ h w j a b).1, (chi_mPQ h w j a b).2, (oben_psi h w j _ _).1,
        (oben_psi h w j _ _).2]
    · show chi (j+1) (if i = j + 1 then
          (add (j+1) (neg (j+1) (smul (j+1) h a)) (smul (j+1) (h * w) b),
            sub (j+1) (neg (j+1) (smul (j+1) (h * w) a)) (smul (j+1) h b))
          else (dP h w (j+1) i a, dP h w (j+1) i b)) = _
      rw [cP]
      simp only [e, ↓reduceIte]
      rw [chi_paar, chi_paar, chi_dP h w j i (by omega), chi_dP h w j i (by omega),
        (cP_lin h w j i _ _).1, (cP_lin h w j i _ _).2]

private theorem cE_wert (h w : F) : ∀ (j i : Nat) (t : CD T4 j),
    cE j i (komp (wert h w 1) j t) = komp (wert h w 1) j (tEps j i t)
  | 0, _, t => by
    have : ∀ t : T4, Cx.quer (wert h w 1 t) = wert h w 1 (T4.quer t) := fun t => by
      cases t <;> apply Cx.ext <;> simp only [wert, Cx.quer, T4.quer] <;> grind
    exact this t
  | j+1, i, (a, b) => by
    by_cases e : i = j + 1
    · simp only [cE, tEps, e, ↓reduceIte]; rfl
    · by_cases h0 : i = 0
      · simp only [cE, tEps, h0, show ¬ (0 = j + 1) by omega, ↓reduceIte]
        exact Prod.ext (cE_wert h w j 0 b) (cE_wert h w j 0 a)
      · simp only [cE, tEps, e, h0, ↓reduceIte]
        exact Prod.ext (cE_wert h w j i a) (cE_wert h w j i b)

private theorem wert_omq {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (t : T4) :
    (⟨-h, -(h * w)⟩ : Cx F) * wert h w 1 t = wert h w 1 t.malOmq := by
  cases t <;> apply Cx.ext <;> simp only [wert, T4.malOmq, Cx.mul_re, Cx.mul_im] <;> grind
private theorem wert_om {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (t : T4) :
    (⟨-h, h * w⟩ : Cx F) * wert h w 1 t = wert h w 1 t.malOm := by
  cases t <;> apply Cx.ext <;> simp only [wert, T4.malOm, Cx.mul_re, Cx.mul_im] <;> grind

private theorem cP_wert {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) :
    ∀ (j i : Nat) (t : CD T4 j),
    cP h w j i (komp (wert h w 1) j t) = komp (wert h w 1) j (tPsi j i t)
  | 0, _, t => wert_omq h2 hw t
  | j+1, i, (a, b) => by
    by_cases e : i = j + 1
    · simp only [cP, tPsi, e, ↓reduceIte]
      refine Prod.ext ?_ ?_
      · show komp _ j (komp (wert h w 1) j a) = komp (wert h w 1) j (komp T4.malOmq j a)
        rw [komp_komp, komp_komp]; simp only [wert_omq h2 hw]
      · show komp _ j (komp (wert h w 1) j b) = komp (wert h w 1) j (komp T4.malOm j b)
        rw [komp_komp, komp_komp]; simp only [wert_om h2 hw]
    · simp only [cP, tPsi, e, ↓reduceIte]
      exact Prod.ext (cP_wert h2 hw j i a) (cP_wert h2 hw j i b)

private theorem dE_loesung {h w : F} (h2 : 2 * h = 1) (j i : Nat) (hi : i ≤ j) (t : CD T4 j) :
    dE (j+1) i (loesung h w 1 j t) = loesung h w 1 j (tEps j i t) := by
  rw [← chiInv_chi h2 j (dE (j+1) i _), chi_dE j i hi, chi_loesung h2, cE_wert]; rfl

private theorem dP_loesung {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (j i : Nat) (hi : i ≤ j)
    (t : CD T4 j) : dP h w (j+1) i (loesung h w 1 j t) = loesung h w 1 j (tPsi j i t) := by
  rw [← chiInv_chi h2 j (dP h w (j+1) i _), chi_dP h w j i hi, chi_loesung h2, cP_wert h2 hw]; rfl

end Bruecke

/-! ## Hilfssätze: Kopien und Tupel -/

section Kopien
variable {F : Type} [Field F] {h w : F}

private theorem eps_einb (h2 : 2 * h = 1) (j i : Nat) (hi : i ≤ j)
    (t : CD T4 j) (x : CD F 3) :
    epsAuf (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tEps j i t)) x := by
  unfold einb
  rw [epsAuf_el _ (j+1) i (by omega), dE_loesung h2 j i hi]

private theorem psi_einb (h2 : 2 * h = 1) (hw : w * w = 3) (j i : Nat) (hi : i ≤ j)
    (t : CD T4 j) (x : CD F 3) :
    psiAuf h w (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tPsi j i t)) x := by
  unfold einb
  rw [psiAuf_el h w _ rfl (j+1) i (by omega), dP_loesung h2 hw j i hi]

private theorem hoch_uebertragen {β γ : Type} (f : β → β) (g : γ → γ) (φ : γ → β)
    (e : ∀ t, f (φ t) = φ (g t)) : ∀ (m : Nat) (t : γ), hoch f m (φ t) = φ (hoch g m t)
  | 0, _ => rfl
  | m+1, t => by simp only [hoch]; rw [hoch_uebertragen f g φ e m t, e]

private theorem sig_einb (h2 : 2 * h = 1) (hw : w * w = 3) (j : Nat) (x : CD F 3) :
    ∀ (l : SigD) (i : Nat), i + l.length ≤ j + 1 → ∀ t : CD T4 j,
      sigAb h w (j+1+3) i l (einb (j+1) (loesung h w 1 j t) x)
        = einb (j+1) (loesung h w 1 j (tAb j i l t)) x
  | [], _, _, _ => rfl
  | s :: l, i, hl, t => by
    simp only [List.length_cons] at hl
    simp only [sigAb, tAb]
    rw [sig_einb h2 hw j x l (i+1) (by omega) t,
      hoch_uebertragen _ (tPsi j i) (fun t => einb (j+1) (loesung h w 1 j t) x)
        (fun t => psi_einb h2 hw j i (by omega) t x),
      hoch_uebertragen _ (tEps j i) (fun t => einb (j+1) (loesung h w 1 j t) x)
        (fun t => eps_einb h2 j i (by omega) t x)]

/-- Das Bild der Kopie zu `t` ist die Kopie zu `tWirk j l t`. -/
private theorem bild_kopie (h2 : 2 * h = 1) (hw : w * w = 3) (j : Nat) (l : SigD)
    (hl : l.length = j + 1) (t : CD T4 j) (z : CD F (j+1+3)) :
    (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x)
      ↔ InO (j+1) (loesung h w 1 j (tWirk j l t)) z := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    obtain ⟨y, rfl⟩ := (einb_bild _ _ x).1 hx
    exact (einb_bild _ _ _).2 ⟨y, sig_einb h2 hw j y l 0 (by omega) t⟩
  · intro hz
    obtain ⟨y, rfl⟩ := (einb_bild _ _ z).1 hz
    exact ⟨_, (einb_bild _ _ _).2 ⟨y, rfl⟩, (sig_einb h2 hw j y l 0 (by omega) t).symm⟩

private theorem tW_ne_null (j : Nat) (l : SigD) (t : CD T4 j) (ht : t ≠ nullT j) :
    tWirk j l t ≠ nullT j := fun e =>
  ht ((anzahlNN_null j t).1 ((tW_anzahl j l t).symm.trans ((anzahlNN_null j _).2 e)))

/-- Eine Kopie bestimmt ihr Tupel. -/
private theorem kopie_tupel (h2 : 2 * h = 1) (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j : Nat)
    (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j)
    (hm : ∀ z : CD F (j+1+3),
      InO (j+1) (loesung h w 1 j t) z ↔ InO (j+1) (loesung h w 1 j t') z) : t = t' := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  have hmem : ∀ s : CD T4 j, s ≠ nullT j → loesung h w 1 j s ∈ loesungen h w 1 j := fun s hs =>
    (mem_loesungen h2 hw h3 h1 j _).2
      ⟨fun e => hs ((loesung_null_iff h2 h1 j s).1 e), loesung_gleichung h2 hw j s⟩
  have hu := hmem t ht
  have hn := ((mem_loesungen h2 hw h3 h1 j _).1 hu).1
  obtain ⟨d, _, hd⟩ := InO_gerade (j+1) _ _ hn (fun x hx => (hm x).1 hx)
  exact loesung_inj h2 hw h3 h1 j t t' (idempotent_eindeutig h2 hw h3 j _ _ (hmem t' ht') hu d hd)

end Kopien

/-! ## Die Zielaussagen -/

/-- **Teil (1)**: die Hebungen `ε_t^{(n)}` und `ψ_t^{(n)}`, `1 ≤ t ≤ n`, sind Automorphismen
von `A_n`. -/
theorem auf_aut {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) :
    IstAut n (epsAuf (F := F) t n) ∧ IstAut n (psiAuf h w t n) := by
  exact ⟨(auf_gut h2 hw t ht n htn).1.aut, (auf_gut h2 hw t ht n htn).2.aut⟩

/-- **Teil (1)**: die Relationen der Hebungen. -/
theorem auf_relationen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) (x : CD F n) :
    epsAuf t n (epsAuf t n x) = x
      ∧ psiAuf h w t n (psiAuf h w t n (psiAuf h w t n x)) = x
      ∧ epsAuf t n (psiAuf h w t n (epsAuf t n x)) = psiAuf h w t n (psiAuf h w t n x) := by
  exact auf_rel h2 hw t ht n htn x

/-- **Teil (1)**: Hebungen zu verschiedenen Stufen vertauschen. -/
theorem auf_vertauschen {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t t' n : Nat) (ht : 1 ≤ t) (ht' : 1 ≤ t') (htt : t ≠ t') (htn : t ≤ n) (htn' : t' ≤ n)
    (x : CD F n) :
    epsAuf t n (epsAuf t' n x) = epsAuf t' n (epsAuf t n x)
      ∧ epsAuf t n (psiAuf h w t' n x) = psiAuf h w t' n (epsAuf t n x)
      ∧ psiAuf h w t n (psiAuf h w t' n x) = psiAuf h w t' n (psiAuf h w t n x) := by
  exact auf_vert h2 hw t t' ht ht' htt n htn htn' x

/-- **Teil (2), Erzeuger `ε`**: `ε_{i+4}^{(j+4)}` bildet die Kopie zum Tupel `t` auf die
Kopie zum Tupel `tEps j i t` ab, Punkt für Punkt. -/
theorem sorte_eps {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j i : Nat) (hi : i ≤ j) (t : CD T4 j) (x : CD F 3) :
    epsAuf (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tEps j i t)) x := by
  unfold einb
  rw [epsAuf_el _ (j+1) i (by omega), dE_loesung h2 j i hi]

/-- **Teil (2), Erzeuger `ψ`**: `ψ_{i+4}^{(j+4)}` bildet die Kopie zum Tupel `t` auf die
Kopie zum Tupel `tPsi j i t` ab, Punkt für Punkt. -/
theorem sorte_psi {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j i : Nat) (hi : i ≤ j) (t : CD T4 j) (x : CD F 3) :
    psiAuf h w (i+4) (j+1+3) (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tPsi j i t)) x := by
  unfold einb
  rw [psiAuf_el h w _ rfl (j+1) i (by omega), dP_loesung h2 hw j i hi]

/-- **Teil (2)**: jedes Element von `Σ_{j+4}` bildet Kopien auf Kopien ab, und zwar so, wie die
Liste auf den Tupeln wirkt. -/
theorem sorte_wirkung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (j : Nat) (l : SigD) (hl : l.length = j + 1) (t : CD T4 j) (x : CD F 3) :
    sigWirk h w (j+1+3) l (einb (j+1) (loesung h w 1 j t) x)
      = einb (j+1) (loesung h w 1 j (tWirk j l t)) x := by
  exact sig_einb h2 hw j x l 0 (by omega) t

/-- **Teil (2)**: die Wirkung auf den Tupeln ist eine Wirkung der Gruppe `S₃^{j+1}`. -/
theorem tWirk_produkt (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (t : CD T4 j) :
    tWirk j l (tWirk j l' t) = tWirk j (List.zipWith s3Mul l l') t := by
  exact tW_produkt j l l' hl hl' t

/-- **Teil (2)**: die Wirkung auf den Tupeln ist treu. -/
theorem tWirk_treu (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (hgl : ∀ t : CD T4 j, tWirk j l t = tWirk j l' t) : l = l' := by
  have hr : (l.map s3Inv).length = j + 1 := by simpa using hl
  refine liste_kuerzen (l.map s3Inv) l l' (by omega) (by omega) ?_
  rw [liste_inv_mul, hl]
  refine (tW_kern j _ (by simp; omega) fun t => ?_).symm
  rw [← tW_produkt j _ l' hr hl', ← hgl, tW_inv j l hl]

/-- **Teil (2)**: die Daten von `Σ_{k+3}`: die Liste `alleSig k` enthält genau die Listen
der Länge `k`, jede einmal, und hat die Länge `6^k`. -/
theorem alleSig_zahl (k : Nat) :
    (alleSig k).length = 6 ^ k ∧ (alleSig k).Nodup
      ∧ ∀ l : SigD, l ∈ alleSig k ↔ l.length = k := by
  exact ⟨alleSig_length k, alleSig_nodup k, mem_alleSig k⟩

/-- **Teil (3), erste Hälfte**: die Wirkung erhält die Zahl `r` der Komponenten ≠ 0; keine Sorte mischt `r`. -/
theorem tWirk_r (j : Nat) (l : SigD) (t : CD T4 j) :
    anzahlNN j (tWirk j l t) = anzahlNN j t := by
  exact tW_anzahl j l t

/-- **Teil (4), Zahlen**: 1, 2 und 7 Sorten auf den Stufen 4, 5 und 6. -/
theorem sorten_zahlen : sortenZahl 0 = 1 ∧ sortenZahl 1 = 2 ∧ sortenZahl 2 = 7 := by
  decide +kernel

/-- Die Bahn-Probe stimmt: `inBahn j y z` gilt genau dann, wenn ein Element von `Σ_{j+4}` das
Tupel `y` auf `z` abbildet. -/
theorem inBahn_iff (j : Nat) (y z : CD T4 j) :
    inBahn j y z = true ↔ ∃ l : SigD, l.length = j + 1 ∧ tWirk j l y = z := by
  exact inBahn_sig j y z

/-- **Teil (1)**: die Hebungen vertauschen mit der Konjugation. -/
theorem auf_konj {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) (x : CD F n) :
    epsAuf t n (conj n x) = conj n (epsAuf t n x)
      ∧ psiAuf h w t n (conj n x) = conj n (psiAuf h w t n x) := by
  exact ⟨(auf_gut h2 hw t ht n htn).1.konj x, (auf_gut h2 hw t ht n htn).2.konj x⟩

/-- **Teil (1)**: die Hebung von `ε_t` ist nicht die Identität, die von `ψ_t` für `t ≥ 2` auch
nicht; mit den Relationen haben sie die Ordnungen 2 und 3. -/
theorem auf_ordnung {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (t n : Nat) (ht : 1 ≤ t) (htn : t ≤ n) :
    (∃ x : CD F n, epsAuf t n x ≠ x) ∧ (2 ≤ t → ∃ x : CD F n, psiAuf h w t n x ≠ x) := by
  exact auf_ord h2 hw h3 t ht n htn

/-- „In derselben Bahn“ ist eine Äquivalenzrelation auf den Tupeln. -/
theorem inBahn_aequivalenz (j : Nat) :
    (∀ y : CD T4 j, inBahn j y y = true)
      ∧ (∀ y z : CD T4 j, inBahn j y z = true → inBahn j z y = true)
      ∧ (∀ x y z : CD T4 j, inBahn j x y = true → inBahn j y z = true → inBahn j x z = true) := by
  refine ⟨bahn_refl j, fun y z h => ?_, fun x y z h h' => ?_⟩
  · obtain ⟨l, hl, rfl⟩ := (inBahn_sig j y z).1 h
    exact (inBahn_sig j _ _).2 ⟨l.map s3Inv, by simpa using hl, tW_inv j l hl y⟩
  · obtain ⟨l, hl, rfl⟩ := (inBahn_sig j x y).1 h
    obtain ⟨l', hl', rfl⟩ := (inBahn_sig j _ z).1 h'
    exact (inBahn_sig j _ _).2 ⟨List.zipWith s3Mul l' l, by simp [hl, hl'],
      (tW_produkt j l' l hl' hl x).symm⟩

/-- `sortenZahl j` zählt die Bahnen: es gibt eine Liste dieser Länge mit genau einem Tupel ≠ 0
aus jeder Bahn. -/
theorem sortenZahl_korrekt (j : Nat) :
    ∃ L : List (CD T4 j), L.length = sortenZahl j
      ∧ (∀ y ∈ L, y ≠ nullT j)
      ∧ L.Pairwise (fun y z => inBahn j y z = false)
      ∧ ∀ z : CD T4 j, z ≠ nullT j → ∃ y ∈ L, inBahn j y z = true := by
  have hlen : ((alle j).filter (fun z => !t4Gleich j z (nullT j))).length ≤ 4 ^ (2 ^ j) := by
    rw [← alle_length j]; exact List.length_filter_le _ _
  obtain ⟨h1, h2, h3⟩ := vertreter_spec j _ _ hlen
  refine ⟨_, rfl, fun y hy e => ?_, h2, fun z hz => h3 z (List.mem_filter.2 ⟨alle_vollstaendig j z, ?_⟩)⟩
  · have := (List.mem_filter.1 (h1 y hy)).2
    rw [(t4Gleich_iff j y (nullT j)).2 e] at this
    exact absurd this (by decide)
  · have : t4Gleich j z (nullT j) = false := by
      rw [Bool.eq_false_iff]; exact fun h => hz ((t4Gleich_iff j _ _).1 h)
    rw [this]; rfl

/-- **Teil (2)**: zwei Tupel ≠ 0 liegen genau dann in einer Bahn, wenn ein Element von `Σ_{j+4}`
die eine Kopie auf die andere abbildet (als Mengen). -/
theorem sorte_iff {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j) :
    inBahn j t t' = true ↔ ∃ l : SigD, l.length = j + 1 ∧ ∀ z : CD F (j+1+3),
      InO (j+1) (loesung h w 1 j t') z
        ↔ ∃ x : CD F (j+1+3), InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x := by
  constructor
  · intro hb
    obtain ⟨l, hl, rfl⟩ := (inBahn_sig j t t').1 hb
    exact ⟨l, hl, fun z => (bild_kopie h2 hw j l hl t z).symm⟩
  · rintro ⟨l, hl, hm⟩
    refine (inBahn_sig j t t').2 ⟨l, hl, ?_⟩
    exact kopie_tupel h2 hw h3 j _ _ (tW_ne_null j l t ht) ht' fun z =>
      ((hm z).trans (bild_kopie h2 hw j l hl t z)).symm

/-- **Teil (2)**: `Σ_{j+4}` wirkt treu auf den Kopien (als Mengen). -/
theorem sorte_treu {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (l l' : SigD) (hl : l.length = j + 1) (hl' : l'.length = j + 1)
    (hgl : ∀ t : CD T4 j, t ≠ nullT j → ∀ z : CD F (j+1+3),
      (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l x)
        ↔ (∃ x, InO (j+1) (loesung h w 1 j t) x ∧ z = sigWirk h w (j+1+3) l' x)) : l = l' := by
  refine tWirk_treu j l l' hl hl' fun t => ?_
  by_cases ht : t = nullT j
  · subst ht
    have h0 : ∀ l : SigD, tWirk j l (nullT j) = nullT j := fun l =>
      (anzahlNN_null j _).1 ((tWirk_r j l _).trans ((anzahlNN_null j _).2 rfl))
    rw [h0, h0]
  · exact kopie_tupel h2 hw h3 j _ _ (tW_ne_null j l t ht) (tW_ne_null j l' t ht) fun z =>
      (bild_kopie h2 hw j l hl t z).symm.trans ((hgl t ht z).trans (bild_kopie h2 hw j l' hl' t z))

end QSFormal.Kopienturm
