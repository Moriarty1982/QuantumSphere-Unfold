import QSFormal.Kopienturm.Gesamt
namespace QSFormal.Kopienturm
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
-- Zufallsvektoren (LCG)
def rnd (s i : Nat) : Q3 :=
  let a := ((s*7919 + i*104729 + 12345) * 1103515245 + 12345) / 65536 % 11
  let b := ((s*6101 + i*15485863 + 777) * 1103515245 + 12345) / 65536 % 7
  ⟨(a : Rat) - 5, (b : Rat) - 3⟩
def v (n s : Nat) : CD Q3 n := ofFn n (rnd s)
def im3 (s : Nat) : CD Q3 3 := imO (v 3 s)
def wt (a : Nat) : Nat := (List.range 20).countP (fun i => a.testBit i)
def all (l : List Bool) : Bool × Nat := (l.all id, l.length)
def paare (k : Nat) : List (Nat × Nat) := (List.range (2^k)).flatMap fun a => (List.range (2^k)).map fun b => (a,b)
def eq {α} [DecidableEq α] (n) (x y : CD α n) : Bool := decide (x = y)
-- A1: mul auf der Basis: e_x e_y = ± e_{x xor y}, Verdopplungsformel, |x|^2
#eval ("CD-Formel", all <| (List.range 5).map fun s => 
  let a := v 3 s; let b := v 3 (s+10); let c := v 3 (s+20); let d := v 3 (s+30)
  eq 4 (mul 4 (a,b) (c,d)) (sub 3 (mul 3 a c) (mul 3 (conj 3 d) b), add 3 (mul 3 d a) (mul 3 b (conj 3 c))))
-- A2: Vorzeichenformel M, mcMul auf Basis, dagger auf Basis
#eval ("M Basis k=0..5", all <| (List.range 6).flatMap fun k => (paare k).map fun (a,b) =>
  eq k (dirMul k (e k a) (e k b)) (smul k ((-1)^wt (a ||| b)) (e k (a ^^^ b))))
#eval ("mcMul Basis k=0..5", all <| (List.range 6).flatMap fun k => (paare k).map fun (a,b) =>
  eq k (mcMul k (e k a) (e k b)) (smul k ((-1)^wt (a &&& b)) (e k (a ^^^ b))))
#eval ("dagger Basis", all <| (List.range 6).flatMap fun k => (List.range (2^k)).map fun a =>
  eq k (dagger k (e k a)) (smul k ((-1)^wt a) (e k a)))
-- A3: chi auf Basis = Produkt der c_l, sigma: Komponente c, Bit l von c gesetzt => i_{l+2} -> -i
def ip : Nat → Cx Int | 0 => ⟨1,0⟩ | n+1 => ip n * ⟨0,1⟩
def chiSoll (j a c : Nat) : Cx Int :=
  let sgn := (List.range j).countP (fun l => a.testBit (l+1) && c.testBit l)
  Cx.skal ((-1)^sgn) (ip (wt a))
#eval ("chi Basis j=0..4", all <| (List.range 5).flatMap fun j => (List.range (2^(j+1))).map fun a =>
  eq j (chi j (e (j+1) a)) (ofFn j (chiSoll j a)))
-- A4: Struktur, K bilinear, Kreuzprodukt
#eval ("tensor Basis", all <| (List.range 4).flatMap fun k => (List.range (2^k)).flatMap fun a => (List.range 8).map fun i =>
  eq (k+3) (ef k i a) (e (k+3) (8*a+i)))
#eval ("Struktur mit 1/2(pq-qp) und -<p,q>", all <| (List.range 4).flatMap fun k => (List.range 6).map fun s =>
  let p := im3 s; let q := im3 (s+50); let x := v k (s+100); let y := v k (s+150)
  let kr := smul 3 hh (sub 3 (mul 3 p q) (mul 3 q p))
  eq (k+3) (mul (k+3) (tensor k p x) (tensor k q y))
   (add (k+3) (smul (k+3) (-(dot 3 p q)) (tensor k (basis 3 0) (kern k x y))) (tensor k kr (dirMul k x y))))
end QSFormal.Kopienturm
