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

def checkLevel (j : Nat) (μ : Q3) : Bool :=
  let L := loesungen hh ww μ j
  let nul : CD Q3 (j+1) := null (j+1)
  -- Länge, keine Doppelten, Gleichung, ungleich null
  (L.length == 4 ^ (2 ^ j) - 1)
  && (L.eraseDups.length == L.length)
  && L.all (fun u => decide (u ≠ nul) && decide (dirMul (j+1) u u = smul (j+1) μ u))
  -- chi der Lösung ist das Tupel der Werte; Norm
  && ((alle j).all fun t =>
        decide (chi j (loesung hh ww μ j t) = komp (wert hh ww μ) j t)
        && decide ((2 : Q3) * (2:Q3) = 4)
        && decide (summe j (komp Cx.betragQ j (chi j (loesung hh ww μ j t)))
              = nat (2 ^ j) * dot (j+1) (loesung hh ww μ j t) (loesung hh ww μ j t))
        && decide (nat (2 ^ j) * dot (j+1) (loesung hh ww μ j t) (loesung hh ww μ j t)
              = nat (anzahlNN j t) * (μ * μ)))

#eval checkLevel 0 1
#eval checkLevel 1 1
#eval checkLevel 2 1
#eval checkLevel 1 ⟨3, 0⟩
#eval checkLevel 2 ⟨-2/5, 1/7⟩

-- Zählungen
#eval (List.range 4).map fun j => ((alle j).length, (alleNN j).length, ((alle j).erase (nullT j)).length)
#eval (List.range 5).map fun r => (((alle 2).filter (fun t => anzahlNN 2 t = r)).length, binom 4 r * 3 ^ r)
#eval (List.range 9).map fun r => (((alle 3).filter (fun t => anzahlNN 3 t = r)).length, binom 8 r * 3 ^ r)
#eval (alleNN 2).all (fun t => anzahlNN 2 t = 4) && ((alle 2).filter (fun t => anzahlNN 2 t = 4)).length == (alleNN 2).length
#eval ((alle 3).erase (nullT 3)).length
#eval (oktonionische hh ww 1 2).length

-- chiInv ∘ chi = id und chi ∘ chiInv = id auf Stichproben
def probe3 : CD Q3 3 := (((⟨1,2⟩, ⟨-3,1/2⟩), (⟨0,5⟩, ⟨7/3,-1⟩)), ((⟨2,2⟩, ⟨-1,0⟩), (⟨4,-1/3⟩, ⟨1/5,6⟩)))
def probe3b : CD Q3 3 := (((⟨-2,1⟩, ⟨1/3,3⟩), (⟨5,0⟩, ⟨-1,-1⟩)), ((⟨1/2,1/2⟩, ⟨3,-4⟩), (⟨0,0⟩, ⟨2,1/7⟩)))
#eval decide (chiInv hh 2 (chi 2 probe3) = probe3)
#eval decide (chi 2 (chiInv hh 2 (chi 2 probe3b)) = chi 2 probe3b)
#eval decide (chi 2 (dirMul 3 probe3 probe3b) = komp2 Cx.tw 2 (chi 2 probe3) (chi 2 probe3b))
#eval decide (chi 2 (mcMul 3 probe3 probe3b) = komp2 (fun z z' : Cx Q3 => z * z') 2 (chi 2 probe3) (chi 2 probe3b))
#eval decide (chi 2 (dagger 3 probe3) = komp Cx.quer 2 (chi 2 probe3))
#eval decide (dirMul 3 probe3 probe3b = dagger 3 (mcMul 3 probe3 probe3b))
#eval decide (dirMul 3 probe3 probe3b = dirMul 3 probe3b probe3)
#eval decide (kern 3 probe3 probe3 = smul 3 (dot 3 probe3 probe3) (basis 3 0))
#eval decide (add 3 (kern 3 probe3 probe3b) (kern 3 probe3b probe3) = smul 3 (2 * dot 3 probe3 probe3b) (basis 3 0))
#eval decide (summe 2 (komp Cx.betragQ 2 (chi 2 probe3)) = (4 : Q3) * dot 3 probe3 probe3)

-- Strukturformel allgemein, k = 2 und 3, mit imaginären Oktonionen p, q
def pO : CD Q3 3 := ((((⟨0,0⟩ : Q3), ⟨1,1⟩), (⟨-2,0⟩, ⟨1/2,3⟩)), ((⟨0,1⟩, ⟨5,-1⟩), (⟨2,2⟩, ⟨-1/3,0⟩)))
def qO : CD Q3 3 := ((((⟨0,0⟩ : Q3), ⟨-1,2⟩), (⟨3,1⟩, ⟨0,-2⟩)), ((⟨1,1⟩, ⟨-4,0⟩), (⟨1/2,0⟩, ⟨7,1⟩)))
def v2 : CD Q3 2 := ((⟨1,2⟩, ⟨-3,1/2⟩), (⟨0,5⟩, ⟨7/3,-1⟩))
def w2 : CD Q3 2 := ((⟨2,-1⟩, ⟨1,1⟩), (⟨-1/2,0⟩, ⟨3,2⟩))
#eval decide (reO (mul 3 pO qO) = -(dot 3 pO qO))
#eval decide (mul 5 (tensor 2 pO v2) (tensor 2 qO w2)
    = add 5 (tensor 2 (imO (mul 3 pO qO)) (dirMul 2 v2 w2)) (tensor 2 (reellO (reO (mul 3 pO qO))) (kern 2 v2 w2)))
#eval decide (mul 6 (tensor 3 pO probe3) (tensor 3 qO probe3b)
    = add 6 (tensor 3 (imO (mul 3 pO qO)) (dirMul 3 probe3 probe3b)) (tensor 3 (reellO (reO (mul 3 pO qO))) (kern 3 probe3 probe3b)))
-- Oktonionen alternativ
#eval decide (mul 3 (mul 3 pO pO) qO = mul 3 pO (mul 3 pO qO)) && decide (mul 3 (mul 3 qO pO) pO = mul 3 qO (mul 3 pO pO))
#eval decide (mul 3 (mul 3 probe3 probe3) probe3b = mul 3 probe3 (mul 3 probe3 probe3b)) && decide (mul 3 (mul 3 probe3b probe3) probe3 = mul 3 probe3b (mul 3 probe3 probe3))

-- produkt_form, alternator, einb an Lösungen der Stufen 5 und 6
def checkAlg (j : Nat) (μ : Q3) (a b : Q3) : Bool :=
  (loesungen hh ww μ j).all fun u =>
    decide (mul (j+1+3) (el (j+1) u a pO) (el (j+1) u b qO)
      = el (j+1) u (a * b + reO (mul 3 pO qO) * dot (j+1) u u)
          (add 3 (add 3 (smul 3 a qO) (smul 3 b pO)) (smul 3 μ (imO (mul 3 pO qO)))))
    && decide (sub (j+1+3)
        (mul (j+1+3) (mul (j+1+3) (tensor (j+1) (basis 3 1) u) (tensor (j+1) (basis 3 1) u)) (tensor (j+1) (basis 3 2) u))
        (mul (j+1+3) (tensor (j+1) (basis 3 1) u) (mul (j+1+3) (tensor (j+1) (basis 3 1) u) (tensor (j+1) (basis 3 2) u)))
      = smul (j+1+3) (μ * μ - dot (j+1) u u) (tensor (j+1) (basis 3 2) u))
#eval checkAlg 0 ⟨3,1⟩ ⟨2,0⟩ ⟨-1,1/2⟩
#eval checkAlg 1 ⟨3,1⟩ ⟨2,0⟩ ⟨-1,1/2⟩
#eval checkAlg 2 1 ⟨2,0⟩ ⟨-1,1/2⟩

def checkOkt (j : Nat) : Bool :=
  (oktonionische hh ww 1 j).all fun u =>
    decide (dirMul (j+1) u u = u) && decide (dot (j+1) u u = 1)
    && decide (einb (j+1) u (mul 3 probe3 probe3b) = mul (j+1+3) (einb (j+1) u probe3) (einb (j+1) u probe3b))
#eval checkOkt 0
#eval checkOkt 1
#eval checkOkt 2

-- Produktregel
#eval ((loesungen hh ww 1 1).all fun u => (loesungen hh ww 1 1).all fun u' =>
  decide (dirMul 2 (dirMul 2 u u') (dirMul 2 u u') = dirMul 2 u u'))
-- Stufen 4,5,6: chi gegen a4.., b4..
def v1 : CD Q3 1 := (⟨1,2⟩, ⟨-3,1/2⟩)
instance : DecidableEq (CD (Cx Q3) 0) := inferInstanceAs (DecidableEq (Cx Q3))
def c0 : CD (Cx Q3) 0 := (⟨a4 v1, b4 v1⟩ : Cx Q3)
def c1 : CD (Cx Q3) 1 := ((⟨a5 1 v2, b5 1 v2⟩ : Cx Q3), (⟨a5 (-1) v2, b5 (-1) v2⟩ : Cx Q3))
def c2 : CD (Cx Q3) 2 := (((⟨a6 1 1 probe3, b6 1 1 probe3⟩ : Cx Q3), (⟨a6 (-1) 1 probe3, b6 (-1) 1 probe3⟩ : Cx Q3)),
               ((⟨a6 1 (-1) probe3, b6 1 (-1) probe3⟩ : Cx Q3), (⟨a6 (-1) (-1) probe3, b6 (-1) (-1) probe3⟩ : Cx Q3)))
#eval decide (chi 0 v1 = c0)
#eval decide (chi 1 v2 = c1)
#eval decide (chi 2 probe3 = c2)
-- Idempotente: jede Gerade genau eines; Vielfache
#eval ((loesungen hh ww 1 1).all fun u => (loesungen hh ww 1 1).all fun u' =>
  [(⟨2,0⟩ : Q3), ⟨-1,0⟩, ⟨1/2,0⟩, ⟨-1/2, 1/2⟩, ⟨-1/2,-1/2⟩].all fun c => decide (u' ≠ smul 2 c u))
-- bits gegen popcount
#eval (List.range 9).all fun k => (List.range (2^k)).all fun a => bits k a == popcount a
-- Vorzeichenformel k = 5
#eval (List.range 32).all fun a => (List.range 32).all fun b =>
  decide (dirMul 5 (e 5 a) (e 5 b) = smul 5 ((-1 : Int) ^ bits 5 (a ||| b)) (e 5 (a ^^^ b)))
#eval (List.range 32).all fun a => (List.range 8).all fun i => decide (ef 5 i a = e 8 (8*a+i))
-- StrukturAk und StrukturC für k = 2
#eval (List.range 4).all fun a => (List.range 4).all fun b => imag.all fun i => imag.all fun j =>
  i == j || decide (StrukturAk 2 a b i j)
#eval (List.range 8).all fun a => (List.range 8).all fun b => decide (StrukturC 3 a b)
end QSFormal.Kopienturm
