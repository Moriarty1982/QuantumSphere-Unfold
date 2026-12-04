(* k649b (H419) Gegenprobe: Konjugations-Identitaet und Invarianz der Brannen-Menge. Definitionen aus k525_modell.py *)
T = {{0,0,1},{-1,0,0},{0,-1,0}}; T2 = T . T;
e[i_,j_] := Normal[SparseArray[{{i,j}->1},{3,3}]];
E1 = (I*(-e[1,2]+e[2,1]+e[2,3]-e[3,2])/Sqrt[2])/Sqrt[2];
E2 = I*(e[1,2]-e[2,1]+e[2,3]-e[3,2])/(2 Sqrt[3]) - I*(e[1,3]-e[3,1])/Sqrt[3];
Cmat[r_,d_] := IdentityMatrix[3] + r/Sqrt[2]*(Exp[I d] T + Exp[-I d] T2);
Print["E1, E2 hermitesch: ", HermitianMatrixQ[E1], " ", HermitianMatrixQ[E2], "; rein imaginaer: ", ComplexExpand[Re[E1]]==0*E1, " ", ComplexExpand[Re[E2]]==0*E2];
P[s_,k_,a_] := s k (Cos[a] E1 + Sin[a] E2);
chk[a_] := Simplify[ComplexExpand[Cmat[r,-d] + P[s,k,a] - Conjugate[Cmat[r,d] + P[-s,k,a]]], Assumptions -> {r,d,k,s,a} \[Element] Reals];
Print["(i)  Cmat(r,-d)+s k(cos a E1+sin a E2) - Conjugate[Cmat(r,d)+(-s) k(...)] = ", chk[a]];
Print["(i)  == 0 : ", chk[a] == ConstantArray[0,{3,3}]];
Print["(ii) mit a -> -a: ", Simplify[ComplexExpand[Cmat[r,-d] + P[s,k,-a] - Conjugate[Cmat[r,d] + P[-s,k,-a]]], Assumptions -> {r,d,k,s,a} \[Element] Reals]];
Print["(iii) Mengengleichheit {1+w cos(d+2 pi k/3)} = {1+w cos(-d+2 pi k/3)}: ",
  Simplify[Sort[Table[1+w Cos[dd+2 Pi j/3],{j,0,2}]] === Sort[Table[1+w Cos[-dd+2 Pi j/3],{j,0,2}]]] ];
Print["(iii) Permutation j -> -j mod 3: ", Simplify[Table[1+w Cos[-dd+2 Pi j/3],{j,0,2}] == Table[1+w Cos[dd+2 Pi Mod[-j,3]/3],{j,0,2}], Assumptions -> {w,dd} \[Element] Reals]];
Print["(iii) numerisch (w=Sqrt[2], d=0.2222): ", Sort[N[Table[1+Sqrt[2] Cos[0.2222+2 Pi j/3],{j,0,2}]]], " vs ", Sort[N[Table[1+Sqrt[2] Cos[-0.2222+2 Pi j/3],{j,0,2}]]]];
