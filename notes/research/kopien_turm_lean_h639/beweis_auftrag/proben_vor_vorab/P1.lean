import QSFormal.Kopienturm.Grund
namespace QSFormal.Kopienturm
open Lean Grind

section
set_option allowUnsafeReducibility true in
attribute [local reducible] CD

-- F1: Alternativität der Oktonionen über jedem kommutativen Ring
theorem okt_alt_links {F : Type} [CommRing F] (x y : CD F 3) :
    mul 3 (mul 3 x x) y = mul 3 x (mul 3 x y) := by
  obtain ⟨⟨⟨x0, x1⟩, ⟨x2, x3⟩⟩, ⟨⟨x4, x5⟩, ⟨x6, x7⟩⟩⟩ := x
  obtain ⟨⟨⟨y0, y1⟩, ⟨y2, y3⟩⟩, ⟨⟨y4, y5⟩, ⟨y6, y7⟩⟩⟩ := y
  simp only [mul, add, sub, neg, conj, Prod.mk.injEq]
  refine ⟨⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩, ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩⟩ <;> grind

end
end QSFormal.Kopienturm
