import QSFormal.Kopienturm.Grund
namespace QSFormal.Kopienturm

/-- ℚ(√3) als Paare rationaler Zahlen, nur für Stichproben. -/
structure Q3 where
  x : Rat
  y : Rat
  deriving DecidableEq, Repr
instance : Add Q3 := ⟨fun a b => ⟨a.x + b.x, a.y + b.y⟩⟩
instance : Sub Q3 := ⟨fun a b => ⟨a.x - b.x, a.y - b.y⟩⟩
instance : Neg Q3 := ⟨fun a => ⟨-a.x, -a.y⟩⟩
instance : Mul Q3 := ⟨fun a b => ⟨a.x * b.x + 3 * a.y * b.y, a.x * b.y + a.y * b.x⟩⟩
instance (n : Nat) : OfNat Q3 n := ⟨⟨(n : Rat), 0⟩⟩
def hh : Q3 := ⟨1/2, 0⟩
def ww : Q3 := ⟨0, 1⟩
def nat (n : Nat) : Q3 := ⟨(n : Rat), 0⟩


-- produkt_tupel: M(u_s, u_t) = u_{s ⋆ t}
#eval (alle 0).all fun s => (alle 0).all fun t =>
  decide (dirMul 1 (loesung hh ww 1 0 s) (loesung hh ww 1 0 t) = loesung hh ww 1 0 (komp2 stern 0 s t))
#eval (alle 1).all fun s => (alle 1).all fun t =>
  decide (dirMul 2 (loesung hh ww 1 1 s) (loesung hh ww 1 1 t) = loesung hh ww 1 1 (komp2 stern 1 s t))
#eval ((alle 2).take 40).all fun s => ((alle 2).drop 200).all fun t =>
  decide (dirMul 3 (loesung hh ww 1 2 s) (loesung hh ww 1 2 t) = loesung hh ww 1 2 (komp2 stern 2 s t))
-- eins_mul, Bilinearität des Produkts auf Stichproben (Stufe 5)
def x5 : CD Q3 5 := tensor 2 ((((⟨1,0⟩ : Q3), ⟨1,1⟩), (⟨-2,0⟩, ⟨1/2,3⟩)), ((⟨0,1⟩, ⟨5,-1⟩), (⟨2,2⟩, ⟨-1/3,0⟩))) ((⟨1,2⟩, ⟨-3,1/2⟩), (⟨0,5⟩, ⟨7/3,-1⟩))
def y5 : CD Q3 5 := tensor 2 ((((⟨2,1⟩ : Q3), ⟨-1,2⟩), (⟨3,1⟩, ⟨0,-2⟩)), ((⟨1,1⟩, ⟨-4,0⟩), (⟨1/2,0⟩, ⟨7,1⟩))) ((⟨2,-1⟩, ⟨1,1⟩), (⟨-1/2,0⟩, ⟨3,2⟩))
def z5 : CD Q3 5 := add 5 (mul 5 x5 y5) (basis 5 7)
#eval decide (mul 5 (basis 5 0) x5 = x5) && decide (mul 5 x5 (basis 5 0) = x5)
#eval decide (mul 5 (add 5 x5 y5) z5 = add 5 (mul 5 x5 z5) (mul 5 y5 z5))
#eval decide (mul 5 x5 (add 5 y5 z5) = add 5 (mul 5 x5 y5) (mul 5 x5 z5))
-- koord gegen toList
#eval (List.range 32).map (fun i => koord 5 z5 i) == toList 5 z5
#eval (List.range 32).all (fun i => koord 5 (basis (α := Q3) 5 9) i == (if i = 9 then (1 : Q3) else 0))
-- Alternator-Vorzeichen und X₀(X₀Y₀) = −Y₀ in O_u mit μ = 1 (Stufe 5, alle Lösungen)
#eval (loesungen hh ww 1 1).all fun u =>
  let X := tensor 2 (basis 3 1) u
  let Y := tensor 2 (basis 3 2) u
  decide (mul 5 X (mul 5 X Y) = neg 5 Y)
    && decide (mul 5 X X = smul 5 (-(dot 2 u u)) (basis 5 0))
    && decide (add 5 (mul 5 X Y) (mul 5 Y X) = null 5)
-- alternativ genau für r = R (Stufe 5: e₁⊗u, e₂⊗u als Zeugen)
#eval (alle 1).all fun t =>
  let u := loesung hh ww 1 1 t
  let X := tensor 2 (basis 3 1) u
  let Y := tensor 2 (basis 3 2) u
  (t == nullT 1) || (decide (mul 5 (mul 5 X X) Y = mul 5 X (mul 5 X Y)) == (anzahlNN 1 t == 2))

end QSFormal.Kopienturm
