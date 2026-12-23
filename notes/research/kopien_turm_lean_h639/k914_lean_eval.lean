import QSFormal.Kopienturm.Grund
import Std.Data.HashSet
/-!
# k914 (Test H639, Kriterium d): Kennzahlen aus den Lean-Definitionen selbst (`#eval`)

Aufruf aus dem Repository, sobald die Lean-Dateien unter `formal/QSFormal/Kopienturm/` liegen:
`cd formal && lake env lean ../notes/research/kopien_turm_lean_h639/k914_lean_eval.lean`
Die Ausgabe steht in `k914_lean_out.txt`. Ausgewertet werden `loesungen`, `oktonionische`, `alle`,
`dirMul`, `dot`, `toList`, `bits`, `e` über ℚ(√3) (Paare rationaler Zahlen) mit h = 1/2, w = √3, μ = 1.
Keine Beweise; diese Datei gehört nicht zum Bau.
-/
namespace QSFormal.Kopienturm.K914

/-- ℚ(√3) als Paare rationaler Zahlen. -/
structure Q3 where
  x : Rat
  y : Rat
  deriving DecidableEq
instance : Add Q3 := ⟨fun a b => ⟨a.x + b.x, a.y + b.y⟩⟩
instance : Sub Q3 := ⟨fun a b => ⟨a.x - b.x, a.y - b.y⟩⟩
instance : Neg Q3 := ⟨fun a => ⟨-a.x, -a.y⟩⟩
instance : Mul Q3 := ⟨fun a b => ⟨a.x * b.x + 3 * a.y * b.y, a.x * b.y + a.y * b.x⟩⟩
instance (n : Nat) : OfNat Q3 n := ⟨⟨(n : Rat), 0⟩⟩
instance : Hashable Q3 := ⟨fun a => mixHash (mixHash (hash a.x.num) (hash a.x.den)) (mixHash (hash a.y.num) (hash a.y.den))⟩

def hh : Q3 := ⟨1/2, 0⟩
def ww : Q3 := ⟨0, 1⟩

def verschiedene (j : Nat) (L : List (CD Q3 (j+1))) : Nat :=
  (L.foldl (fun (s : Std.HashSet (List Q3)) u => s.insert (toList (j+1) u)) {}).size

/-- Σ_i (i+1)^p u_i^p für p = 1, 2. -/
def gew (l : List Q3) : Q3 × Q3 :=
  let r := l.foldl (fun (acc : Nat × Q3 × Q3) a =>
    let c : Q3 := ⟨((acc.1 + 1 : Nat) : Rat), 0⟩
    (acc.1 + 1, acc.2.1 + c * a, acc.2.2 + c * c * (a * a))) (0, 0, 0)
  (r.2.1, r.2.2)

def pr (n : String) (v : String) : IO Unit := do
  IO.println s!"{n} = {v}"
  (← IO.getStdout).flush

def stufe (j : Nat) : IO Unit := do
  let R := 2 ^ j
  let L := loesungen hh ww 1 j
  pr s!"a_liste_laenge_j{j}" s!"{L.length}"
  pr s!"a_loesungen_j{j}" s!"{verschiedene j L}"
  let O := oktonionische hh ww 1 j
  pr s!"a_oktonionisch_liste_laenge_j{j}" s!"{O.length}"
  pr s!"a_oktonionisch_j{j}" s!"{verschiedene j O}"
  let tup := (alle j).erase (nullT j)
  if j ≥ 2 then
    for r in [1:R+1] do
      pr s!"b_anzahl_j{j}_r{r}" s!"{(tup.filter (fun t => anzahlNN j t == r)).length}"
  let mut badC := 0
  let mut badN := 0
  let mut F1 : Q3 := 0
  let mut F2 : Q3 := 0
  let mut F3 : Q3 := 0
  for t in tup do
    let u := loesung hh ww 1 j t
    if !decide (dirMul (j+1) u u = u) then badC := badC + 1
    if !decide ((⟨(R : Rat), 0⟩ : Q3) * dot (j+1) u u = ⟨(anzahlNN j t : Rat), 0⟩) then badN := badN + 1
    let (s1, s2) := gew (toList (j+1) u)
    F1 := F1 + s1
    F2 := F2 + s2
    F3 := F3 + s1 * s1 * s1
  -- dieselbe Liste in derselben Reihenfolge wie `loesungen`?
  pr s!"a_liste_gleich_tupelbild_j{j}" s!"{if decide (L.map (toList (j+1)) = tup.map (fun t => toList (j+1) (loesung hh ww 1 j t))) then 1 else 0}"
  pr s!"c_verletzt_j{j}" s!"{badC}"
  pr s!"d_norm_abw_j{j}" s!"{badN}"
  pr s!"F1_rat_j{j}" s!"{F1.x}"
  pr s!"F1_w3_j{j}" s!"{F1.y}"
  pr s!"F2_rat_j{j}" s!"{F2.x}"
  pr s!"F2_w3_j{j}" s!"{F2.y}"
  pr s!"F3_rat_j{j}" s!"{F3.x}"
  pr s!"F3_w3_j{j}" s!"{F3.y}"

def vorzeichen (k : Nat) : IO Unit := do
  let mut bad := 0
  for a in [0:2^k] do
    for b in [0:2^k] do
      if !decide (dirMul k (e k a) (e k b) = smul k ((-1 : Int) ^ bits k (a ||| b)) (e k (a ^^^ b))) then
        bad := bad + 1
  pr s!"e_vorzeichen_abw_k{k}" s!"{bad}"

#eval do
  for k in [0:6] do vorzeichen k
#eval stufe 0
#eval stufe 1
#eval stufe 2
#eval stufe 3

end QSFormal.Kopienturm.K914
