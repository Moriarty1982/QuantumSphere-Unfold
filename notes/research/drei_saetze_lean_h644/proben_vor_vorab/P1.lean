import QSFormal.Turmsaetze.Basis
namespace QSFormal.Kopienturm
#eval (sortenZahl 0, sortenZahl 1, sortenZahl 2)
#eval (alleSig 2).length
-- Probe über Rat mit w als Atom geht nicht; eigener Körper Q(√3)
structure Q where (x : Rat) (y : Rat) deriving DecidableEq, Repr
instance (n : Nat) : OfNat Q n := ⟨⟨(n : Rat), 0⟩⟩
instance : Add Q := ⟨fun a b => ⟨a.x + b.x, a.y + b.y⟩⟩
instance : Sub Q := ⟨fun a b => ⟨a.x - b.x, a.y - b.y⟩⟩
instance : Neg Q := ⟨fun a => ⟨-a.x, -a.y⟩⟩
instance : Mul Q := ⟨fun a b => ⟨a.x * b.x + 3 * (a.y * b.y), a.x * b.y + a.y * b.x⟩⟩
def hh : Q := ⟨1/2, 0⟩
def ww : Q := ⟨0, 1⟩
def qGl : (n : Nat) → CD Q n → CD Q n → Bool
  | 0, a, b => decide ((a : Q) = b)
  | n+1, a, b => qGl n a.1 b.1 && qGl n a.2 b.2
def xs : List (CD Q 3) := [ofFn 3 (fun c => ⟨(c:Rat)+1, 0⟩), ofFn 3 (fun c => ⟨(c*c:Nat) - 3, (c:Rat)/2⟩)]
-- Brücke: Erzeuger auf Kopien = Erzeuger auf Tupeln
def brE (j i : Nat) : Bool := (alle j).all fun t => xs.all fun x =>
  qGl (j+1+3) (epsAuf (i+4) (j+1+3) (einb (j+1) (loesung hh ww 1 j t) x))
              (einb (j+1) (loesung hh ww 1 j (tEps j i t)) x)
def brP (j i : Nat) : Bool := (alle j).all fun t => xs.all fun x =>
  qGl (j+1+3) (psiAuf hh ww (i+4) (j+1+3) (einb (j+1) (loesung hh ww 1 j t) x))
              (einb (j+1) (loesung hh ww 1 j (tPsi j i t)) x)
#eval (brE 0 0, brP 0 0, brE 1 0, brE 1 1, brP 1 0, brP 1 1)
#eval (brE 2 0, brE 2 1, brE 2 2, brP 2 0, brP 2 1, brP 2 2)
end QSFormal.Kopienturm
