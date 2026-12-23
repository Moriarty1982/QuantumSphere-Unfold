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
def null0 : (j:Nat) → CD (Cx Q3) j → Nat := fun j z => summe (α := Nat) j (komp (fun z : Cx Q3 => if z = ⟨0, 0⟩ then 0 else 1) j z)
-- Zusatzaussagen numerisch
#eval ("kern bilinear", all <| (List.range 5).flatMap fun k => (List.range 5).flatMap fun s =>
  let a := v k s; let b := v k (s+40); let c := v k (s+80); let q := rnd s 99
  [eq k (kern k (add k a b) c) (add k (kern k a c) (kern k b c)), eq k (kern k c (add k a b)) (add k (kern k c a) (kern k c b)),
   eq k (kern k (smul k q a) c) (smul k q (kern k a c)), eq k (kern k a (smul k q c)) (smul k q (kern k a c))])
#eval ("kreuz_im", all <| (List.range 20).map fun s => let p := im3 s; let q := im3 (s+33)
  eq 3 (sub 3 (mul 3 p q) (mul 3 q p)) (smul 3 2 (imO (mul 3 p q))))
#eval ("kreuz_im ohne Voraussetzung reO", all <| (List.range 20).map fun s => let p := v 3 s; let q := v 3 (s+33)
  eq 3 (sub 3 (mul 3 p q) (mul 3 q p)) (smul 3 2 (imO (mul 3 p q))))
#eval ("el/einb linear", all <| (List.range 4).flatMap fun k => (List.range 5).flatMap fun s =>
  let u := v k s; let x := v 3 (s+7); let y := v 3 (s+70); let a := rnd s 1; let b := rnd s 2
  [eq (k+3) (add (k+3) (el k u a x) (el k u b y)) (el k u (a+b) (add 3 x y)), eq (k+3) (smul (k+3) b (el k u a x)) (el k u (b*a) (smul 3 b x)),
   eq (k+3) (einb k u (add 3 x y)) (add (k+3) (einb k u x) (einb k u y)), eq (k+3) (einb k u (smul 3 b x)) (smul (k+3) b (einb k u x))])
-- r: Komponenten ≠ 0 von chi(u) = anzahlNN t, idempotent, Norm, je r
#eval (List.range 3).map fun j => (all <| (alle j).map fun t => let u := loesung hh ww 1 j t
   null0 j (chi j u) == anzahlNN j t && eq (j+1) (dirMul (j+1) u u) u && decide (nat (2^j) * dot (j+1) u u = nat (anzahlNN j t)))
#eval (List.range 4).map fun j => (List.range (2^j+2)).map fun r => (((alle j).filter (fun t => anzahlNN j t = r)).length, binom (2^j) r * 3^r)
#eval (List.range 4).map fun j => ((loesungen hh ww 1 j).length, (oktonionische hh ww 1 j).length)
-- Bijektivitaet chi, Norm, tw
#eval ("chi", all <| (List.range 5).flatMap fun j => (List.range 4).flatMap fun s => let x := v (j+1) s; let y := v (j+1) (s+9)
  [eq (j+1) (chiInv hh j (chi j x)) x, decide (summe j (komp Cx.betragQ j (chi j x)) = nat (2^j) * dot (j+1) x x),
   eq j (chi j (dirMul (j+1) x y)) (komp2 (fun z w => Cx.quer (z*w)) j (chi j x) (chi j y)), eq (j+1) (dirMul (j+1) x y) (dagger (j+1) (mcMul (j+1) x y))])
-- wert gegen omega: omega^3=1, omega^2=quer omega, stern
def om : Cx Q3 := ⟨⟨-1/2,0⟩,⟨0,1/2⟩⟩
#eval (decide (wert hh ww 1 .om = om), decide (om*om*om = ⟨1,0⟩), decide (wert hh ww 1 .omq = om*om), decide (Cx.quer om = om*om))
#eval ("stern", all <| (alle 0).flatMap fun s => (alle 0).map fun t => decide (wert hh ww 1 (stern s t) = Cx.quer (wert hh ww 1 s * wert hh ww 1 t)))
-- wirklicher Abschluss: Tensorprodukte auf den Loesungen und Alternativitaet genau bei r=R (e1,e2)
#eval ("Abschluss im Produkt", all <| [0,1,2].flatMap fun j => (loesungen hh ww 1 j).map fun u =>
  let N := dot (j+1) u u; let a := rnd 3 1; let b := rnd 4 2; let p := im3 5; let q := im3 6; let m := mul 3 p q
  eq (j+4) (mul (j+4) (el (j+1) u a p) (el (j+1) u b q)) (el (j+1) u (a*b - N * dot 3 p q) (add 3 (add 3 (smul 3 a q) (smul 3 b p)) (imO m))))
#eval [0,1,2].map fun j => ((alle j).filter fun t => t != nullT j && (let u := loesung hh ww 1 j t; let x := tensor (j+1) (basis 3 1) u; let y := tensor (j+1) (basis 3 2) u;
   eq (j+4) (mul (j+4) (mul (j+4) x x) y) (mul (j+4) x (mul (j+4) x y)))).map (anzahlNN j) |>.foldl (fun (a : List (Nat×Nat)) r => if a.any (·.1==r) then a.map (fun p => if p.1==r then (r,p.2+1) else p) else a ++ [(r,1)]) []
-- Z3-Regel Stufe 4: u_a, a=0,1,2 = eins, om, omq
#eval ("Z3", all <| (List.range 3).flatMap fun a => (List.range 3).map fun b => let L := [T4.eins,T4.om,T4.omq]
  decide (stern (L.getD a .null) (L.getD b .null) = L.getD ((6-a-b)%3) .null))
end QSFormal.Kopienturm
