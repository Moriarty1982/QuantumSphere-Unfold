import QSFormal.Kopienturm.Grund
namespace QSFormal.Kopienturm
open Lean Grind

example {F : Type} [CommRing F] (k : Nat) (b : Nat) (hb : b < 2^k) :
    koord (k+3) (basis (α := F) (k+3) 0) (8 * b + 1) = 0 := by
  have := koord_basis (α := F) (k+3) 0 (8*b+1) (block_lt k b 1 hb (by decide))
  rw [this]
  have h8 : ¬ (8 * b + 1 = 0) := by omega
  simp only [h8, ↓reduceIte]

example {F : Type} [CommRing F] (k : Nat) (v' : CD F k) (a : F) (p : CD F 3) (b : Nat) (hb : b < 2^k) :
    koord (k+3) (el k v' a p) (8 * b + 1) = koord k v' b * koord 3 p 1 := by
  simp only [el, koord_add, koord_smul, koord_tensor_block _ _ _ _ _ (show 1 < 8 by decide)]
  trace_state
  simp only [koord_basis (α := F) (k+3) 0 (8*b+1) (block_lt k b 1 hb (by decide))]
  trace_state
  sorry
end QSFormal.Kopienturm
