import QSFormal.Turmsaetze.Basis
namespace QSFormal.Kopienturm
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
def v (n s : Nat) : CD Q n := ofFn n (fun c => ⟨((c*c*s + 3*c + s) % 7 : Nat) - 3, ((c + s) % 3 : Nat)⟩)
def s6 : List S3D := [(false, 0), (false, 1), (false, 2), (true, 0), (true, 1), (true, 2)]
-- psi multiplikativ, Stufe 4 und 5
#eval [3,4].all fun n => qGl (n+1) (psi hh ww n (mul (n+1) (v (n+1) 1) (v (n+1) 2))) (mul (n+1) (psi hh ww n (v (n+1) 1)) (psi hh ww n (v (n+1) 2)))
-- Produktregel in S3
#eval s6.all fun s => s6.all fun t => qGl 5 (s3Wirk hh ww 4 s (s3Wirk hh ww 4 t (v 5 1))) (s3Wirk hh ww 4 (s3Mul s t) (v 5 1))
-- sig_produkt, k = 2 (Stufe 5)
#eval (alleSig 2).all fun l => (alleSig 2).all fun l' => qGl 5 (sigWirk hh ww 5 l (sigWirk hh ww 5 l' (v 5 2))) (sigWirk hh ww 5 (List.zipWith s3Mul l l') (v 5 2))
-- tWirk_produkt, j = 1
#eval (alleSig 2).all fun l => (alleSig 2).all fun l' => (alle 1).all fun t => t4Gleich 1 (tWirk 1 l (tWirk 1 l' t)) (tWirk 1 (List.zipWith s3Mul l l') t)
-- treu, j = 1 und 2: keine zwei verschiedenen Listen wirken gleich
#eval [1,2].all fun j => (alleSig (j+1)).all fun l => (alleSig (j+1)).all fun l' => (l == l') || !((alle j).all fun t => t4Gleich j (tWirk j l t) (tWirk j l' t))
-- hebeAuf vertauscht mit sigWirk (g = eps auf Stufe 3 ist ein Automorphismus der Oktonionen)
#eval (alleSig 2).all fun l => qGl 5 (sigWirk hh ww 5 l (hebeAuf (eps 2) 2 (v 5 3))) (hebeAuf (eps 2) 2 (sigWirk hh ww 5 l (v 5 3)))
end QSFormal.Kopienturm
