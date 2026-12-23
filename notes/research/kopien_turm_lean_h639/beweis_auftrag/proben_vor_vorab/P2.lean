import QSFormal.Kopienturm.Grund
namespace QSFormal.Kopienturm
open Lean Grind

-- Vorzeichenformel auf kleinen Stufen (k = 0..4) durch Auswerten
example : ∀ a ∈ List.range 1, ∀ b ∈ List.range 1,
    dirMul 0 (e 0 a) (e 0 b) = smul 0 ((-1 : Int) ^ bits 0 (a ||| b)) (e 0 (a ^^^ b)) := by decide +kernel
example : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    dirMul 3 (e 3 a) (e 3 b) = smul 3 ((-1 : Int) ^ bits 3 (a ||| b)) (e 3 (a ^^^ b)) := by decide +kernel
example : ∀ a ∈ List.range 16, ∀ b ∈ List.range 16,
    dirMul 4 (e 4 a) (e 4 b) = smul 4 ((-1 : Int) ^ bits 4 (a ||| b)) (e 4 (a ^^^ b)) := by decide +kernel
-- mcMul und dagger auf der Basis
example : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    mcMul 3 (e 3 a) (e 3 b) = smul 3 ((-1 : Int) ^ bits 3 (a &&& b)) (e 3 (a ^^^ b)) := by decide +kernel
example : ∀ a ∈ List.range 8, dagger 3 (e 3 a) = smul 3 ((-1 : Int) ^ bits 3 a) (e 3 a) := by decide +kernel
example : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    dirMul 3 (e 3 a) (e 3 b) = dagger 3 (mcMul 3 (e 3 a) (e 3 b)) := by decide +kernel
-- chi auf der Basis: Schlüsselidentität über Int
example : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8,
    chi 2 (dirMul 3 (e 3 a) (e 3 b)) = komp2 Cx.tw 2 (chi 2 (e 3 a)) (chi 2 (e 3 b)) := by decide +kernel
example : ∀ a ∈ List.range 16, ∀ b ∈ List.range 16,
    chi 3 (dirMul 4 (e 4 a) (e 4 b)) = komp2 Cx.tw 3 (chi 3 (e 4 a)) (chi 3 (e 4 b)) := by decide +kernel
-- Norm
example : ∀ a ∈ List.range 8, summe 2 (komp Cx.betragQ 2 (chi 2 (e 3 a))) = (2:Int)^2 * dot 3 (e 3 a) (e 3 a) := by decide +kernel
-- ef-Basis und kern
example : ∀ a ∈ List.range 16, ∀ i ∈ List.range 8, ef 4 i a = e 7 (8*a+i) := by decide +kernel
example : ∀ a ∈ List.range 8, kern 3 (e 3 a) (e 3 a) = smul 3 (dot 3 (e 3 a) (e 3 a)) (basis 3 0) := by decide +kernel
example : ∀ a ∈ List.range 8, ∀ b ∈ List.range 8, add 3 (kern 3 (e 3 a) (e 3 b)) (kern 3 (e 3 b) (e 3 a)) = smul 3 (2 * dot 3 (e 3 a) (e 3 b)) (basis 3 0) := by decide +kernel
-- Zählungen
example : (alle 0).length = 4 ∧ (alle 1).length = 16 ∧ (alle 2).length = 256 := by decide +kernel
example : ((alle 2).filter (fun t => anzahlNN 2 t = 2)).length = binom 4 2 * 3^2 := by decide +kernel
example : (alleNN 2).length = 81 := by decide +kernel
example : ((alle 2).erase (nullT 2)).length = 255 := by decide +kernel
example : binom 8 4 = 70 ∧ binom 4 2 = 6 ∧ binom 5 0 = 1 ∧ binom 3 5 = 0 := by decide

section
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

example {F : Type} [CommRing F] (v : CD F 1) : chi 0 v = (⟨a4 v, b4 v⟩ : Cx F) := rfl
example {F : Type} [CommRing F] (v : CD F 2) :
    chi 1 v = ((⟨a5 1 v, b5 1 v⟩ : Cx F), (⟨a5 (-1) v, b5 (-1) v⟩ : Cx F)) := by
  obtain ⟨⟨v0, v1⟩, ⟨v2, v3⟩⟩ := v
  simp only [chi, komp, add, sub, a5, b5, Cx.malI, HAdd.hAdd, HSub.hSub, Add.add, Sub.sub, Prod.mk.injEq, Cx.mk.injEq]
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> grind
end
end QSFormal.Kopienturm
