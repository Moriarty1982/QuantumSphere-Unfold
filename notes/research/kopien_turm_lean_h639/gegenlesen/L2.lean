import QSFormal.Kopienturm.Ergaenzung
namespace QSFormal.Kopienturm
open Lean Grind
attribute [local instance] Semiring.natCast

-- A: Teil 1 im Wortlaut des Satzes, p × q = h·(pq − qp)
theorem A_teil1 {F : Type} [CommRing F] {h : F} (h2 : 2 * h = 1) (k : Nat) (p q : CD F 3)
    (hp : reO p = 0) (hq : reO q = 0) (v w : CD F k) :
    mul (k+3) (tensor k p v) (tensor k q w)
      = add (k+3) (tensor k (smul 3 h (sub 3 (mul 3 p q) (mul 3 q p))) (dirMul k v w))
          (tensor k (reellO (-(dot 3 p q))) (kern k v w)) := by
  have e : smul 3 h (smul 3 2 (imO (mul 3 p q))) = imO (mul 3 p q) := by cd_linear
  rw [struktur_allgemein k p q hp hq, kreuz_im p q hp hq, e, re_mul_imag p q hp hq]

-- M_n auch im zweiten Argument linear
theorem A_M2 {F : Type} [CommRing F] (k : Nat) (c : F) (u v w : CD F k) :
    dirMul k u (add k v (smul k c w)) = add k (dirMul k u v) (smul k c (dirMul k u w)) := by
  rw [dirMul_symm, dirMul_add, dirMul_smul, dirMul_symm k v, dirMul_symm k w]

-- B: Zahl der Komponenten ≠ 0 von χ(u) = Zeichenzahl des Tupels, nur aus kopien_nach_r
def nn {F : Type} [Field F] [DecidableEq F] (j : Nat) (u : CD F (j+1)) : Nat :=
  summe (α := Nat) j (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (chi j u))

theorem B_nn {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (t : CD T4 j) : nn j (loesung h w 1 j t) = anzahlNN j t :=
  (((kopien_nach_r h2 hw h3 j (anzahlNN j t)).2.2 _).1
    (List.mem_map.2 ⟨t, List.mem_filter.2 ⟨alle_vollstaendig j t, by simp⟩, rfl⟩)).2

theorem eins_sm {F : Type} [CommRing F] (n : Nat) (x : CD F n) : smul n 1 x = x := by cd_linear

-- C: jedes Idempotent ≠ 0 ist loesung t mit t ≠ Nulltupel
theorem C_tupel {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (u : CD F (j+1)) (hu : u ≠ null (j+1)) (hM : dirMul (j+1) u u = u) :
    ∃ t, t ≠ nullT j ∧ u = loesung h w 1 j t := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  have := (mem_loesungen h2 hw h3 h1 j u).2 ⟨hu, by rw [eins_sm]; exact hM⟩
  obtain ⟨t, _, rfl⟩ := List.mem_map.1 this
  exact ⟨t, fun e => hu ((loesung_null_iff h2 h1 j t).2 e), rfl⟩

def Iso {F : Type} [Field F] (k : Nat) (u u' : CD F k) : Prop :=
  ∃ φ : CD F (k+3) → CD F (k+3),
    (∀ x y, InO k u x → InO k u y → φ (add (k+3) x y) = add (k+3) (φ x) (φ y))
    ∧ (∀ (c : F) x, InO k u x → φ (smul (k+3) c x) = smul (k+3) c (φ x))
    ∧ (∀ x y, InO k u x → InO k u y → φ (mul (k+3) x y) = mul (k+3) (φ x) (φ y))
    ∧ (∀ x, InO k u x → InO k u' (φ x))
    ∧ (∀ x y, InO k u x → InO k u y → φ x = φ y → x = y)
    ∧ (∀ y, InO k u' y → ∃ x, InO k u x ∧ φ x = y)

-- D: Teil 5 in der Form des Satzes: r = Zahl der Komponenten ≠ 0 von χ(u), u, u' Idempotente
theorem D_iso {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0) (h3 : (3 : F) ≠ 0)
    (j : Nat) (u u' : CD F (j+1)) (hu : u ≠ null (j+1)) (hu' : u' ≠ null (j+1))
    (hM : dirMul (j+1) u u = u) (hM' : dirMul (j+1) u' u' = u') :
    Iso (j+1) u u' ↔ nn j u = nn j u' := by
  obtain ⟨t, ht, rfl⟩ := C_tupel h2 hw h3 j u hu hM
  obtain ⟨t', ht', rfl⟩ := C_tupel h2 hw h3 j u' hu' hM'
  rw [B_nn h2 hw h3, B_nn h2 hw h3]
  exact iso_iff_gleiches_r h2 hw hchar j t t' ht ht'

-- E: r ≥ 1: die Vektoren aus kopien_nach_r liegen in loesungen, geben also Kopien
theorem E_kopien {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j r : Nat) (hr : 0 < r) (u : CD F (j+1))
    (hu : u ∈ ((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)) :
    u ∈ loesungen h w 1 j := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  have hM := (((kopien_nach_r h2 hw h3 j r).2.2 u).1 hu).1
  obtain ⟨t, ht, rfl⟩ := List.mem_map.1 hu
  have hrt : anzahlNN j t = r := by simpa using (List.mem_filter.1 ht).2
  refine (mem_loesungen h2 hw h3 h1 j _).2 ⟨fun e => ?_, by rw [eins_sm]; exact hM⟩
  have := (anzahlNN_null j t).2 ((loesung_null_iff h2 h1 j t).1 e)
  omega

-- F: Teil 3 mit den vier Werten statt Zulaessig
theorem F_alle {β : Type} (P Q : β → Prop) (hPQ : ∀ z, P z ↔ Q z) :
    ∀ (j : Nat) (z : CD β j), Alle P j z ↔ Alle Q j z
  | 0, z => hPQ z
  | j+1, z => and_congr (F_alle P Q hPQ j z.1) (F_alle P Q hPQ j z.2)
theorem F_teil3 {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (j : Nat)
    (v : CD F (j+1)) (hv : v ≠ null (j+1)) :
    (∀ x y : CD F (j+1+3), InO (j+1) v x → InO (j+1) v y → InO (j+1) v (mul (j+1+3) x y))
      ↔ ∃ μ : F, μ ≠ 0 ∧ Alle (fun z : Cx F => ∃ t : T4, z = wert h w μ t) j (chi j v) := by
  rw [abschluss_wirklich, teil3 h2 j v hv]
  constructor <;> rintro ⟨μ, h0, hA⟩ <;> refine ⟨μ, h0, ?_⟩
  · exact (F_alle _ _ (fun z => zulaessig_iff h2 hw z μ) j _).1 hA
  · exact (F_alle _ _ (fun z => zulaessig_iff h2 hw z μ) j _).2 hA

-- G: ℤ₃-Regel der Stufe 4 mit Vektoren
def z3 : Fin 3 → T4 := fun i => if i = 0 then T4.eins else if i = 1 then T4.om else T4.omq
theorem G_z3 {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3) (a b : Fin 3) :
    dirMul 1 (loesung h w 1 0 (z3 a)) (loesung h w 1 0 (z3 b)) = loesung h w 1 0 (z3 (-(a + b))) := by
  have := produkt_tupel h2 hw 0 (z3 a) (z3 b)
  rw [show komp2 stern 0 (z3 a) (z3 b) = z3 (-(a+b)) from stern_z3 a b] at this
  exact this

-- H: Normalform ohne Wurzel: |v|² = 1, M(v,v) = λv ⇒ λ² r = R
theorem H_norm {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (h3 : (3 : F) ≠ 0) (j : Nat) (v : CD F (j+1)) (lam : F) (hv : v ≠ null (j+1))
    (hN : dot (j+1) v v = 1) (hM : dirMul (j+1) v v = smul (j+1) lam v) :
    ∃ t : CD T4 j, t ≠ nullT j ∧ lam ≠ 0 ∧ v = loesung h w lam j t
      ∧ lam * lam * ((anzahlNN j t : Nat) : F) = (2 : F) ^ j := by
  have h1 : (1 : F) ≠ 0 := fun e => Field.zero_ne_one e.symm
  have hl : lam ≠ 0 := by
    intro e; subst e
    exact hv (dirMul_selbst_null h2 j v (by rw [hM]; cd_linear))
  have := (mem_loesungen h2 hw h3 hl j v).2 ⟨hv, hM⟩
  obtain ⟨t, _, rfl⟩ := List.mem_map.1 this
  have hn := loesung_norm (μ := lam) h2 hw j t
  rw [hN] at hn
  exact ⟨t, fun e => hv ((loesung_null_iff h2 hl j t).2 e), hl, rfl, by grind⟩

-- I: aus hauptsatz_voll allein: Liste = Idempotente ≠ 0?; nicht isomorphe Kopien gibt es (j = 1, r = 1, 2)
theorem I_nichttrivial {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0) :
    ¬ Iso 2 (loesung h w 1 1 (T4.eins, T4.null)) (loesung h w 1 1 (T4.eins, T4.eins))
    ∧ Iso 2 (loesung h w 1 1 (T4.eins, T4.null)) (loesung h w 1 1 (T4.null, T4.om)) := by
  constructor
  · intro H
    have := (iso_iff_gleiches_r h2 hw hchar 1 (T4.eins, T4.null) (T4.eins, T4.eins)
      (fun e => by cases e) (fun e => by cases e)).1 H
    exact absurd this (by decide)
  · exact (iso_iff_gleiches_r h2 hw hchar 1 (T4.eins, T4.null) (T4.null, T4.om)
      (fun e => by cases e) (fun e => by cases e)).2 (by decide)

-- J: binom über R hinaus
theorem J_binom : ∀ R r : Nat, R < r → binom R r = 0
  | 0, r+1, _ => rfl
  | R+1, r+1, h => by
    show binom R r + binom R (r+1) = 0
    rw [J_binom R r (by omega), J_binom R (r+1) (by omega)]

-- K: Punkt 3 von hauptsatz_voll ist nicht leer: die Instanz gibt es klassisch immer
theorem K_punkt3 (F : Type) (P : DecidableEq F → Prop) (H : ∀ i : DecidableEq F, P i) :
    ∃ i : DecidableEq F, P i := ⟨fun a b => Classical.propDecidable (a = b), H _⟩
theorem K_inst (F : Type) (i i' : DecidableEq F) : i = i' := Subsingleton.elim _ _

-- L: Kopien O_v und O_v' (beliebige v) isomorph ⇔ gleiches r der zugehörigen Einträge
theorem Iso_kongr {F : Type} [Field F] (k : Nat) (v u v' u' : CD F k)
    (e : ∀ x, InO k v x ↔ InO k u x) (e' : ∀ x, InO k v' x ↔ InO k u' x) :
    Iso k v v' ↔ Iso k u u' := by
  unfold Iso; simp only [e, e']

-- M: hauptsatz_voll liefert (mit alle_vollstaendig) die Gleichheit der beiden r und nichtleeren Inhalt für j = 1
theorem M_voll : ∃ (F : Type) (_ : Field F) (h w : F), 2 * h = 1 ∧ w * w = 3
    ∧ (loesungen h w 1 1).length = 15
    ∧ ¬ Iso 2 (loesung h w 1 1 (T4.eins, T4.null)) (loesung h w 1 1 (T4.eins, T4.eins)) := by
  obtain ⟨F, i, h, w, h2, hw, hc, H⟩ := hauptsatz_voll
  obtain ⟨⟨a, _⟩, _⟩ := H 1
  exact ⟨F, i, h, w, h2, hw, a, (I_nichttrivial h2 hw hc).1⟩
#print axioms I_nichttrivial
#print axioms M_voll
#print axioms D_iso
#print axioms H_norm
#print axioms F_teil3
end QSFormal.Kopienturm
