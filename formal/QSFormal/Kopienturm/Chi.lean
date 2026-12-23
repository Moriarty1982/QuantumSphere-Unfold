import QSFormal.Kopienturm.Struktur

/-!
# H639, Teil 2 des Satzes: `(F^m, M_n) ≅` multikomplexe Zahlen mit `(x, y) ↦ (x y)†`, und `χ`

Über jedem kommutativen Ring `F`. `χ` fasst alle `R = 2^j` Komponenten `χ_σ` zusammen
(Stufe `n = j + 4`); die Umkehrung braucht `h = 1/2`.
-/

namespace QSFormal.Kopienturm
open Lean Grind

attribute [local instance] gesetzeR_von_ring

/-! ## Private Hilfssätze: Tupel komponentenweise -/

private theorem koord_komp {β γ : Type} (f : β → γ) : ∀ (j : Nat) (z : CD β j) (i : Nat),
    koord j (komp f j z) i = f (koord j z i)
  | 0, _, _ => rfl
  | j+1, z, i => by
    simp only [koord, komp]
    split <;> exact koord_komp f j _ _

private theorem koord_komp2 {β γ δ : Type} (f : β → γ → δ) :
    ∀ (j : Nat) (z : CD β j) (w : CD γ j) (i : Nat),
    koord j (komp2 f j z w) i = f (koord j z i) (koord j w i)
  | 0, _, _, _ => rfl
  | j+1, z, w, i => by
    simp only [koord, komp2]
    split <;> exact koord_komp2 f j _ _ _

/-- Identitäten zwischen Tupeln komplexer Zahlen: komponentenweise, dann Real- und Imaginärteil. -/
local macro "cx_tupel" : tactic =>
  `(tactic| (apply koord_ext; intro i _;
             (set_option linter.unusedSimpArgs false in
              simp only [koord_add, koord_sub, koord_neg, koord_komp, koord_komp2]);
             apply Cx.ext <;>
             (set_option linter.unusedSimpArgs false in
              simp only [Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im, Cx.neg_re, Cx.neg_im,
                Cx.mul_re, Cx.mul_im, Cx.quer, Cx.malI, Cx.malNegI, Cx.skal, Cx.tw]) <;>
             grind))

private theorem chi_sub {F : Type} [CommRing F] : ∀ (j : Nat) (v w : CD F (j+1)),
    chi j (sub (j+1) v w) = sub j (chi j v) (chi j w)
  | 0, _, _ => rfl
  | j+1, v, w => by
    show (add j (chi j (sub (j+1) v.1 w.1)) (komp Cx.malI j (chi j (sub (j+1) v.2 w.2))),
          sub j (chi j (sub (j+1) v.1 w.1)) (komp Cx.malI j (chi j (sub (j+1) v.2 w.2))))
       = (sub j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (add j (chi j w.1) (komp Cx.malI j (chi j w.2))),
          sub j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (sub j (chi j w.1) (komp Cx.malI j (chi j w.2))))
    rw [chi_sub j v.1 w.1, chi_sub j v.2 w.2]
    refine Prod.ext ?_ ?_
    · show add j (sub j (chi j v.1) (chi j w.1))
            (komp Cx.malI j (sub j (chi j v.2) (chi j w.2)))
         = sub j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (add j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel
    · show sub j (sub j (chi j v.1) (chi j w.1))
            (komp Cx.malI j (sub j (chi j v.2) (chi j w.2)))
         = sub j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (sub j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel

private theorem chi_neg {F : Type} [CommRing F] : ∀ (j : Nat) (v : CD F (j+1)),
    chi j (neg (j+1) v) = neg j (chi j v)
  | 0, _ => rfl
  | j+1, v => by
    show (add j (chi j (neg (j+1) v.1)) (komp Cx.malI j (chi j (neg (j+1) v.2))),
          sub j (chi j (neg (j+1) v.1)) (komp Cx.malI j (chi j (neg (j+1) v.2))))
       = (neg j (add j (chi j v.1) (komp Cx.malI j (chi j v.2))),
          neg j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2))))
    rw [chi_neg j v.1, chi_neg j v.2]
    refine Prod.ext ?_ ?_
    · show add j (neg j (chi j v.1)) (komp Cx.malI j (neg j (chi j v.2)))
         = neg j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel
    · show sub j (neg j (chi j v.1)) (komp Cx.malI j (neg j (chi j v.2)))
         = neg j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel

private theorem dagger_add {F : Type} [CommRing F] : ∀ (k : Nat) (x y : CD F k),
    dagger k (add k x y) = add k (dagger k x) (dagger k y)
  | 0, _, _ => rfl
  | k+1, x, y => by
    show (dagger k (add k x.1 y.1), neg k (dagger k (add k x.2 y.2)))
       = (add k (dagger k x.1) (dagger k y.1),
          add k (neg k (dagger k x.2)) (neg k (dagger k y.2)))
    rw [dagger_add k x.1 y.1, dagger_add k x.2 y.2]
    refine Prod.ext rfl ?_
    show neg k (add k (dagger k x.2) (dagger k y.2))
       = add k (neg k (dagger k x.2)) (neg k (dagger k y.2))
    cd_linear

private theorem dagger_sub {F : Type} [CommRing F] : ∀ (k : Nat) (x y : CD F k),
    dagger k (sub k x y) = sub k (dagger k x) (dagger k y)
  | 0, _, _ => rfl
  | k+1, x, y => by
    show (dagger k (sub k x.1 y.1), neg k (dagger k (sub k x.2 y.2)))
       = (sub k (dagger k x.1) (dagger k y.1),
          sub k (neg k (dagger k x.2)) (neg k (dagger k y.2)))
    rw [dagger_sub k x.1 y.1, dagger_sub k x.2 y.2]
    refine Prod.ext rfl ?_
    show neg k (sub k (dagger k x.2) (dagger k y.2))
       = sub k (neg k (dagger k x.2)) (neg k (dagger k y.2))
    cd_linear

private theorem norm_paar_0 {F : Type} [CommRing F] (a b : Cx F) :
    Cx.betragQ (a + Cx.malI b) + Cx.betragQ (a - Cx.malI b)
      = (2 : F) * (Cx.betragQ a + Cx.betragQ b) := by
  simp only [Cx.betragQ, Cx.malI, Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im]
  grind

private theorem norm_paar {F : Type} [CommRing F] : ∀ (j : Nat) (A B : CD (Cx F) j),
    summe j (komp Cx.betragQ j (add j A (komp Cx.malI j B)))
      + summe j (komp Cx.betragQ j (sub j A (komp Cx.malI j B)))
    = (2 : F) * (summe j (komp Cx.betragQ j A) + summe j (komp Cx.betragQ j B))
  | 0, A, B => norm_paar_0 (F := F) A B
  | j+1, A, B => by
    have h1 := norm_paar j A.1 B.1
    have h2 := norm_paar j A.2 B.2
    show (summe j (komp Cx.betragQ j (add j A.1 (komp Cx.malI j B.1)))
            + summe j (komp Cx.betragQ j (add j A.2 (komp Cx.malI j B.2))))
          + (summe j (komp Cx.betragQ j (sub j A.1 (komp Cx.malI j B.1)))
            + summe j (komp Cx.betragQ j (sub j A.2 (komp Cx.malI j B.2))))
        = (2 : F) * ((summe j (komp Cx.betragQ j A.1) + summe j (komp Cx.betragQ j A.2))
            + (summe j (komp Cx.betragQ j B.1) + summe j (komp Cx.betragQ j B.2)))
    grind

private theorem stufe5_aux {F : Type} [CommRing F] (v0 v1 v2 v3 : F) :
    (((⟨v0, v1⟩ : Cx F) + Cx.malI ⟨v2, v3⟩, (⟨v0, v1⟩ : Cx F) - Cx.malI ⟨v2, v3⟩) : Cx F × Cx F)
      = (⟨v0 - 1 * v3, v1 + 1 * v2⟩, ⟨v0 - (-1) * v3, v1 + (-1) * v2⟩) := by
  refine Prod.ext ?_ ?_ <;> apply Cx.ext <;>
    simp only [Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im, Cx.malI] <;> grind

private theorem stufe6_aux {F : Type} [CommRing F] (v0 v1 v2 v3 v4 v5 v6 v7 : F)
    (A B : Cx F × Cx F)
    (hA : A = ((⟨v0, v1⟩ : Cx F) + Cx.malI ⟨v2, v3⟩, (⟨v0, v1⟩ : Cx F) - Cx.malI ⟨v2, v3⟩))
    (hB : B = ((⟨v4, v5⟩ : Cx F) + Cx.malI ⟨v6, v7⟩, (⟨v4, v5⟩ : Cx F) - Cx.malI ⟨v6, v7⟩)) :
    (((A.1 + Cx.malI B.1, A.2 + Cx.malI B.2), (A.1 - Cx.malI B.1, A.2 - Cx.malI B.2))
        : (Cx F × Cx F) × (Cx F × Cx F))
      = ((⟨v0 - 1 * v3 - 1 * v5 - 1 * 1 * v6, v1 + 1 * v2 + 1 * v4 - 1 * 1 * v7⟩,
          ⟨v0 - (-1) * v3 - 1 * v5 - (-1) * 1 * v6, v1 + (-1) * v2 + 1 * v4 - (-1) * 1 * v7⟩),
         (⟨v0 - 1 * v3 - (-1) * v5 - 1 * (-1) * v6, v1 + 1 * v2 + (-1) * v4 - 1 * (-1) * v7⟩,
          ⟨v0 - (-1) * v3 - (-1) * v5 - (-1) * (-1) * v6,
            v1 + (-1) * v2 + (-1) * v4 - (-1) * (-1) * v7⟩)) := by
  subst hA hB
  refine Prod.ext (Prod.ext ?_ ?_) (Prod.ext ?_ ?_) <;> apply Cx.ext <;>
    simp only [Cx.add_re, Cx.add_im, Cx.sub_re, Cx.sub_im, Cx.malI] <;> grind

/-- **Teil 2**: `M_n(x, y) = (x y)†` mit dem Produkt der multikomplexen Zahlen. -/
theorem dirMul_eq_dagger {F : Type} [CommRing F] (k : Nat) (x y : CD F k) :
    dirMul k x y = dagger k (mcMul k x y) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    obtain ⟨x1, x2⟩ := x
    obtain ⟨y1, y2⟩ := y
    show (sub k (dirMul k x1 y1) (dirMul k y2 x2),
          sub k (neg k (dirMul k y2 x1)) (dirMul k x2 y1))
       = (dagger k (sub k (mcMul k x1 y1) (mcMul k x2 y2)),
          neg k (dagger k (add k (mcMul k x1 y2) (mcMul k x2 y1))))
    rw [dagger_sub, dagger_add, ← ih, ← ih, ← ih, ← ih, dirMul_symm k y2 x2,
      dirMul_symm k y2 x1]
    refine Prod.ext rfl ?_
    show sub k (neg k (dirMul k x1 y2)) (dirMul k x2 y1)
       = neg k (add k (dirMul k x1 y2) (dirMul k x2 y1))
    cd_linear

/-- `χ` ist additiv. -/
theorem chi_add {F : Type} [CommRing F] (j : Nat) (v w : CD F (j+1)) :
    chi j (add (j+1) v w) = add j (chi j v) (chi j w) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show (add j (chi j (add (j+1) v.1 w.1)) (komp Cx.malI j (chi j (add (j+1) v.2 w.2))),
          sub j (chi j (add (j+1) v.1 w.1)) (komp Cx.malI j (chi j (add (j+1) v.2 w.2))))
       = (add j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (add j (chi j w.1) (komp Cx.malI j (chi j w.2))),
          add j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (sub j (chi j w.1) (komp Cx.malI j (chi j w.2))))
    rw [ih v.1 w.1, ih v.2 w.2]
    refine Prod.ext ?_ ?_
    · show add j (add j (chi j v.1) (chi j w.1))
            (komp Cx.malI j (add j (chi j v.2) (chi j w.2)))
         = add j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (add j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel
    · show sub j (add j (chi j v.1) (chi j w.1))
            (komp Cx.malI j (add j (chi j v.2) (chi j w.2)))
         = add j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
                (sub j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel

/-- `χ` ist `F`-homogen. -/
theorem chi_smul {F : Type} [CommRing F] (j : Nat) (c : F) (v : CD F (j+1)) :
    chi j (smul (j+1) c v) = komp (Cx.skal c) j (chi j v) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show (add j (chi j (smul (j+1) c v.1)) (komp Cx.malI j (chi j (smul (j+1) c v.2))),
          sub j (chi j (smul (j+1) c v.1)) (komp Cx.malI j (chi j (smul (j+1) c v.2))))
       = (komp (Cx.skal c) j (add j (chi j v.1) (komp Cx.malI j (chi j v.2))),
          komp (Cx.skal c) j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2))))
    rw [ih v.1, ih v.2]
    refine Prod.ext ?_ ?_
    · show add j (komp (Cx.skal c) j (chi j v.1))
            (komp Cx.malI j (komp (Cx.skal c) j (chi j v.2)))
         = komp (Cx.skal c) j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel
    · show sub j (komp (Cx.skal c) j (chi j v.1))
            (komp Cx.malI j (komp (Cx.skal c) j (chi j v.2)))
         = komp (Cx.skal c) j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel

/-- `χ` führt das multikomplexe Produkt in das komponentenweise Produkt über. -/
theorem chi_mcMul {F : Type} [CommRing F] (j : Nat) (v w : CD F (j+1)) :
    chi j (mcMul (j+1) v w) = komp2 (fun z z' : Cx F => z * z') j (chi j v) (chi j w) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show (add j (chi j (sub (j+1) (mcMul (j+1) v.1 w.1) (mcMul (j+1) v.2 w.2)))
              (komp Cx.malI j (chi j (add (j+1) (mcMul (j+1) v.1 w.2) (mcMul (j+1) v.2 w.1)))),
          sub j (chi j (sub (j+1) (mcMul (j+1) v.1 w.1) (mcMul (j+1) v.2 w.2)))
              (komp Cx.malI j (chi j (add (j+1) (mcMul (j+1) v.1 w.2) (mcMul (j+1) v.2 w.1)))))
       = (komp2 (fun z z' : Cx F => z * z') j
              (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
              (add j (chi j w.1) (komp Cx.malI j (chi j w.2))),
          komp2 (fun z z' : Cx F => z * z') j
              (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
              (sub j (chi j w.1) (komp Cx.malI j (chi j w.2))))
    rw [chi_sub, chi_add, ih v.1 w.1, ih v.2 w.2, ih v.1 w.2, ih v.2 w.1]
    refine Prod.ext ?_ ?_
    · show add j
          (sub j (komp2 (fun z z' : Cx F => z * z') j (chi j v.1) (chi j w.1))
                 (komp2 (fun z z' : Cx F => z * z') j (chi j v.2) (chi j w.2)))
          (komp Cx.malI j
            (add j (komp2 (fun z z' : Cx F => z * z') j (chi j v.1) (chi j w.2))
                   (komp2 (fun z z' : Cx F => z * z') j (chi j v.2) (chi j w.1))))
        = komp2 (fun z z' : Cx F => z * z') j
              (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
              (add j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel
    · show sub j
          (sub j (komp2 (fun z z' : Cx F => z * z') j (chi j v.1) (chi j w.1))
                 (komp2 (fun z z' : Cx F => z * z') j (chi j v.2) (chi j w.2)))
          (komp Cx.malI j
            (add j (komp2 (fun z z' : Cx F => z * z') j (chi j v.1) (chi j w.2))
                   (komp2 (fun z z' : Cx F => z * z') j (chi j v.2) (chi j w.1))))
        = komp2 (fun z z' : Cx F => z * z') j
              (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
              (sub j (chi j w.1) (komp Cx.malI j (chi j w.2)))
      cx_tupel

/-- `χ` führt `†` in die komponentenweise komplexe Konjugation über. -/
theorem chi_dagger {F : Type} [CommRing F] (j : Nat) (v : CD F (j+1)) :
    chi j (dagger (j+1) v) = komp Cx.quer j (chi j v) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show (add j (chi j (dagger (j+1) v.1))
              (komp Cx.malI j (chi j (neg (j+1) (dagger (j+1) v.2)))),
          sub j (chi j (dagger (j+1) v.1))
              (komp Cx.malI j (chi j (neg (j+1) (dagger (j+1) v.2)))))
       = (komp Cx.quer j (add j (chi j v.1) (komp Cx.malI j (chi j v.2))),
          komp Cx.quer j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2))))
    rw [chi_neg, ih v.1, ih v.2]
    refine Prod.ext ?_ ?_
    · show add j (komp Cx.quer j (chi j v.1))
            (komp Cx.malI j (neg j (komp Cx.quer j (chi j v.2))))
         = komp Cx.quer j (add j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel
    · show sub j (komp Cx.quer j (chi j v.1))
            (komp Cx.malI j (neg j (komp Cx.quer j (chi j v.2))))
         = komp Cx.quer j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2)))
      cx_tupel

/-- **Schlüsselidentität**: `χ_σ(M(v, w)) = conj(χ_σ(v) χ_σ(w))` in jeder Komponente. -/
theorem chi_dirMul {F : Type} [CommRing F] (j : Nat) (v w : CD F (j+1)) :
    chi j (dirMul (j+1) v w) = komp2 Cx.tw j (chi j v) (chi j w) := by
  rw [dirMul_eq_dagger, chi_dagger, chi_mcMul]
  cx_tupel

/-- `χ` ist injektiv: `χ⁻¹ ∘ χ = id` (mit `h = 1/2`). -/
theorem chiInv_chi {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (v : CD F (j+1)) : chiInv h j (chi j v) = v := by
  induction j with
  | zero => rfl
  | succ j ih =>
    obtain ⟨v1, v2⟩ := v
    have e1 : komp (Cx.skal h) j
        (add j (add j (chi j v1) (komp Cx.malI j (chi j v2)))
               (sub j (chi j v1) (komp Cx.malI j (chi j v2)))) = chi j v1 := by
      cx_tupel
    have e2 : komp (Cx.skal h) j (komp Cx.malNegI j
        (sub j (add j (chi j v1) (komp Cx.malI j (chi j v2)))
               (sub j (chi j v1) (komp Cx.malI j (chi j v2))))) = chi j v2 := by
      cx_tupel
    show (chiInv h j (komp (Cx.skal h) j
            (add j (add j (chi j v1) (komp Cx.malI j (chi j v2)))
                   (sub j (chi j v1) (komp Cx.malI j (chi j v2))))),
          chiInv h j (komp (Cx.skal h) j (komp Cx.malNegI j
            (sub j (add j (chi j v1) (komp Cx.malI j (chi j v2)))
                   (sub j (chi j v1) (komp Cx.malI j (chi j v2)))))))
       = (v1, v2)
    rw [e1, e2, ih v1, ih v2]

/-- `χ` ist surjektiv: `χ ∘ χ⁻¹ = id` (mit `h = 1/2`). -/
theorem chi_chiInv {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (j : Nat)
    (z : CD (Cx F) j) : chi j (chiInv h j z) = z := by
  induction j with
  | zero => rfl
  | succ j ih =>
    obtain ⟨z1, z2⟩ := z
    show (add j
            (chi j (chiInv h j (komp (Cx.skal h) j (add j z1 z2))))
            (komp Cx.malI j (chi j (chiInv h j
              (komp (Cx.skal h) j (komp Cx.malNegI j (sub j z1 z2)))))),
          sub j
            (chi j (chiInv h j (komp (Cx.skal h) j (add j z1 z2))))
            (komp Cx.malI j (chi j (chiInv h j
              (komp (Cx.skal h) j (komp Cx.malNegI j (sub j z1 z2)))))))
       = (z1, z2)
    rw [ih, ih]
    refine Prod.ext ?_ ?_
    · show add j (komp (Cx.skal h) j (add j z1 z2))
            (komp Cx.malI j (komp (Cx.skal h) j (komp Cx.malNegI j (sub j z1 z2)))) = z1
      cx_tupel
    · show sub j (komp (Cx.skal h) j (add j z1 z2))
            (komp Cx.malI j (komp (Cx.skal h) j (komp Cx.malNegI j (sub j z1 z2)))) = z2
      cx_tupel

/-- Norm: `Σ_σ |χ_σ(v)|² = R |v|²` mit `R = 2^j`. -/
theorem chi_norm {F : Type} [CommRing F] (j : Nat) (v : CD F (j+1)) :
    summe j (komp Cx.betragQ j (chi j v)) = (2 : F) ^ j * dot (j+1) v v := by
  induction j with
  | zero =>
    show Cx.betragQ (F := F) ⟨v.1, v.2⟩
        = (2 : F) ^ 0 * (HMul.hMul (α := F) (β := F) (γ := F) v.1 v.1
            + HMul.hMul (α := F) (β := F) (γ := F) v.2 v.2)
    simp only [Cx.betragQ]
    grind
  | succ j ih =>
    show summe j (komp Cx.betragQ j (add j (chi j v.1) (komp Cx.malI j (chi j v.2))))
          + summe j (komp Cx.betragQ j (sub j (chi j v.1) (komp Cx.malI j (chi j v.2))))
        = (2 : F) ^ (j+1) * (dot (j+1) v.1 v.1 + dot (j+1) v.2 v.2)
    rw [norm_paar, ih v.1, ih v.2]
    grind

/-- Anschluss an Stufe 4: `χ = (a4, b4)`. -/
theorem chi_stufe4 {F : Type} [CommRing F] (v : CD F 1) :
    chi 0 v = (⟨a4 v, b4 v⟩ : Cx F) := by
  rfl

/-- Anschluss an Stufe 5: die zwei Komponenten sind `(a5 s, b5 s)` für `s = 1, −1`. -/
theorem chi_stufe5 {F : Type} [CommRing F] (v : CD F 2) :
    chi 1 v = ((⟨a5 1 v, b5 1 v⟩ : Cx F), (⟨a5 (-1) v, b5 (-1) v⟩ : Cx F)) := by
  obtain ⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩ := v
  exact stufe5_aux (F := F) v0 v1 v2 v3

/-- Anschluss an Stufe 6: die vier Komponenten sind `(a6 s t, b6 s t)` für `s, t = ±1`. -/
theorem chi_stufe6 {F : Type} [CommRing F] (v : CD F 3) :
    chi 2 v = (((⟨a6 1 1 v, b6 1 1 v⟩ : Cx F), (⟨a6 (-1) 1 v, b6 (-1) 1 v⟩ : Cx F)),
               ((⟨a6 1 (-1) v, b6 1 (-1) v⟩ : Cx F), (⟨a6 (-1) (-1) v, b6 (-1) (-1) v⟩ : Cx F))) := by
  obtain ⟨⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩, ⟨⟨v4, v5⟩, ⟨v6, v7⟩⟩⟩ := v
  exact stufe6_aux (F := F) v0 v1 v2 v3 v4 v5 v6 v7 _ _ rfl rfl

end QSFormal.Kopienturm
