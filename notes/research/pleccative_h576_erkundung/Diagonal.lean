theorem decomposition (a b c : Int) (h : (a+b+c)%3 = 0) :
    ∃ m u v : Int, a=m+u ∧ b=m-u+v ∧ c=m-v := by
  let m := (a+b+c)/3
  exact ⟨m,a-m,m-c,by unfold m; omega⟩

theorem uniqueHeight (m u v n x y : Int)
    (h : m+u=n+x) (k : m-u+v=n-x+y) (l : m-v=n-y) :
    m=n ∧ u=x ∧ v=y := by omega

theorem angleTree (r s m n : Int) (a : 0 ≤ r) (b : r < 3)
    (c : 0 ≤ s) (d : s < 3) :
    (2*r-3*m)%6 = (2*s-3*n)%6 ↔ r=s ∧ m%2=n%2 := by omega
