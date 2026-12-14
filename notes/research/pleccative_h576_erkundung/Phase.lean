-- For a nonzero XOR index the coefficient sum is 1 mod 3.
-- Cases (core,core), (core,other), (other,core), (same), (distinct).
theorem step (a b : Int) :
    ((a % 3 = 0 ? b % 3 = 0)  (a+b)%3 = 0) ?
    ((a % 3 = 0 ? b % 3 = 1)  (-a+b)%3 = 1) ?
    ((a % 3 = 1 ? b % 3 = 0)  (a+b)%3 = 1) ?
    ((a % 3 = 1 ? b % 3 = 1)  (-a+b)%3 = 0 ? (-a-b)%3 = 1) := by
  omega

theorem core (a b c : Int) (h : (a+b+c)%3 = 0) :
    ? m : Int, 2*a + 2*b + 2*c = 6*m ?
      (2*(2*b+4*c) - (b+2*c))%3 = 0 := by
  exact ?(a+b+c)/3, by omega?

theorem cycle (a b c : Int) (h : (a+b+c)%3 = 0) :
    (a+2*b)%3 = (b+2*c)%3 := by omega

-- (w^a-1)/(w-1) has residue 0,1,2.
def divResidue (a : Fin 3) : Nat := [0,1,2][a.val]!
theorem edge : ? a b : Fin 3,
    (divResidue a + 3 - divResidue b)%3 = (a.val+3-b.val)%3 := by decide
