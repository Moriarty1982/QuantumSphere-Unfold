import QSFormal.Kopienturm.Grund
namespace QSFormal.Kopienturm
open Lean Grind

example {F : Type} [CommRing F] (n : Nat) (a b : CD F n) (s t : F) :
    add n (smul n s a) (sub n (smul n t a) (neg n b)) = add n b (smul n (s + t) a) := by
  cd_linear
example {F : Type} [CommRing F] (n : Nat) (a : CD F n) : sub n a a = null n := by
  cd_linear
example {F : Type} [CommRing F] (k : Nat) (x y : CD F 3) (c : F) (u : CD F k) :
    tensor k (add 3 x (smul 3 c y)) u = add (k+3) (tensor k x u) (smul (k+3) c (tensor k y u)) := by
  cd_linear
example {F : Type} [CommRing F] (n : Nat) (c d : F) :
    add n (smul n c (basis n 0)) (smul n d (basis n 0)) = smul n (c + d) (basis n 0) := by
  cd_linear
-- braucht wirklich die Koordinaten der Basis: e₀ + e₁ ≠ … ; hier: c·e₃ hat an der Stelle 3 den Wert c
example {F : Type} [CommRing F] (n : Nat) (c : F) (h3 : 3 < 2^n) :
    koord n (smul n c (basis n 3)) 3 = c := by
  simp only [koord_smul, koord_basis, h3]
  grind
-- der Kern eines reellen Oktonions mal f₀ ist ein Vielfaches der Eins
example {F : Type} [CommRing F] (k : Nat) (c d : F) :
    tensor k (smul 3 c (basis 3 0)) (smul k d (basis k 0)) = smul (k+3) (c * d) (basis (k+3) 0) := by
  apply koord_ext_block; intro b hb c' hc'
  rw [koord_tensor_block _ _ _ _ _ hc', koord_smul, koord_smul, koord_smul,
    koord_basis (α := F) k 0 b hb, koord_basis (α := F) 3 0 c' hc',
    koord_basis (α := F) (k+3) 0 (8 * b + c') (block_lt k b c' hb hc')]
  by_cases h1 : b = 0 <;> by_cases h2 : c' = 0 <;> simp only [h1, h2, ↓reduceIte] <;> grind
example {F : Type} (p : CD F 3) : koord 3 p 1 = p.1.1.2 := rfl
example {F : Type} (p : CD F 3) : koord 3 p 3 = p.1.2.2 := rfl
-- lokale Instanz der Gesetze
attribute [local instance] gesetzeR_von_ring
example {F : Type} [CommRing F] (c : F) (n : Nat) (x y : CD F n) :
    smul n c (add n x y) = add n (smul n c x) (smul n c y) := smul_add' c n x y
-- Koordinatenauszug: aus e₁ ⊗ v = a·1 + p ⊗ v' folgt v = p₁ · v'
example {F : Type} [CommRing F] (k : Nat) (v v' : CD F k) (a : F) (p : CD F 3)
    (h : tensor k (basis 3 1) v = el k v' a p) : v = smul k (koord 3 p 1) v' := by
  apply koord_ext; intro b hb
  have h1 := congrArg (fun z => koord (k+3) z (8 * b + 1)) h
  have h8 : ¬ (8 * b + 1 = 0) := by omega
  simp only [el, koord_add, koord_smul, koord_tensor_block _ _ _ _ _ (show 1 < 8 by decide),
    koord_basis (α := F) (k+3) 0 (8 * b + 1) (block_lt k b 1 hb (by decide)),
    koord_basis (α := F) 3 1 1 (by decide), h8, ↓reduceIte] at h1
  rw [koord_smul]
  grind
end QSFormal.Kopienturm
