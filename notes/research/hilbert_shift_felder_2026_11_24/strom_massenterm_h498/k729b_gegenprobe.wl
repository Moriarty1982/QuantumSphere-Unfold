(* k729b: unabhaengige Gegenprobe zu K1, K2, K3 (H498), Wolfram Language. Keine Bausteine aus Python; Definitionen nach Vorab_H498.md / k525. *)
prec = 40; phi = SetPrecision[0.0395773407, prec]; lam = 2/3; a0 = 30;
me = SetPrecision[0.51099895, prec]; mmu = SetPrecision[105.6583755, prec]; mtau = SetPrecision[1776.93, prec];
Em[i_, j_] := SparseArray[{i + 1, j + 1} -> 1, {3, 3}] // Normal;
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
jab[a_, b_] := I (Em[a, b] - Em[b, a]);
j01 = jab[0, 1]; j12 = jab[1, 2]; j02 = jab[0, 2];
E1 = (-j01 + j12)/2; E2 = (j01 + j12)/(2 Sqrt[3]) - j02/Sqrt[3];
Cm[rho_, d_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] Tm + Exp[-I d] Tm.Tm);
kap = lam 6 Sqrt[2/3] Sin[phi/2]; aa = -a0 Degree - phi/2;
P = kap (Cos[aa] E1 + Sin[aa] E2);
Print["K1 Spuren <A,P> fuer A = 1, T, T^2 (symbolisch in s,kappa,a): ",
  Simplify[{Tr[ConjugateTranspose[IdentityMatrix[3]].(s kk (Cos[aaa] E1 + Sin[aaa] E2))], Tr[ConjugateTranspose[Tm].(s kk (Cos[aaa] E1 + Sin[aaa] E2))], Tr[ConjugateTranspose[Tm.Tm].(s kk (Cos[aaa] E1 + Sin[aaa] E2))]}]];
d0 = 2 Pi/3 + Pi/12 - phi; C0 = Cm[1, d0];
{ev, vecs} = Eigensystem[N[C0, prec]]; (* Zeilen = Eigenvektoren *)
vecs = Table[Normalize[vecs[[k]]], {k, 3}];
V = Transpose[vecs]; (* Spalten *)
Pt = ConjugateTranspose[V].N[P, prec].V;
Print["K1 Diagonale von P in Eigenbasis von C0: ", Max[Abs[Diagonal[Pt]]] // N];
Xt = Table[If[m == n, 0, -I Pt[[m, n]]/(ev[[n]] - ev[[m]])], {m, 3}, {n, 3}];
X = V.Xt.ConjugateTranspose[V];
Print["K1 Probe i[X,C0]-P: ", Max[Abs[I (X.C0 - C0.X) - P]] // N, "; X hermitesch: ", Max[Abs[X - ConjugateTranspose[X]]] // N];
Print["K1 ||X|| = ", N[Sqrt[Tr[ConjugateTranspose[X].X]], 12], "; ||P|| = ", N[Sqrt[Tr[ConjugateTranspose[P].P]], 12]];
Ut[Xm_] := MatrixExp[I Xm];
Do[Pq = t P; Xq = V.Table[If[m == n, 0, -I (ConjugateTranspose[V].(t N[P, prec]).V)[[m, n]]/(ev[[n]] - ev[[m]])], {m, 3}, {n, 3}].ConjugateTranspose[V];
  MDq = Ut[Xq].C0.Ut[-Xq]; (* e^{iX} C0 e^{-iX} *)
  Print["K1 t=", t, ": ||M_D - C0 - P_t|| / (t kappa)^2 = ", N[Sqrt[Tr[ConjugateTranspose[MDq - C0 - Pq].(MDq - C0 - Pq)]]/(t kap)^2, 10]], {t, {1, 1/2, 1/4}}];
MD = Ut[X].C0.Ut[-X];
Print["K1 Spektrum M_D: ", Sort[N[Eigenvalues[MD], 12]], "; C0: ", Sort[N[ev, 12]], "; K = ", N[Tr[MD.MD]/Tr[MD]^2, 14]];
(* K2 *)
hs[A_, B_] := Tr[ConjugateTranspose[A].B];
xab = Table[Re[hs[j, X]]/2, {j, {j01, j12, j02}}];
Xanti = xab[[1]] j01 + xab[[2]] j12 + xab[[3]] j02;
Print["K2 x_ab = ", N[xab, 10]];
symB = {Em[0, 1] + Em[1, 0], Em[0, 2] + Em[2, 0], Em[1, 2] + Em[2, 1], DiagonalMatrix[{1, -1, 0}], DiagonalMatrix[{1, 1, -2}]};
circS = Tm + Tm.Tm;
gs = Orthogonalize[Flatten /@ Prepend[symB, circS]] ;
(* Gram-Schmidt mit Skalarprodukt Tr(A^+B) auf reellen Vektoren (alle reell) *)
gsm = Map[Partition[#, 3] &, gs];
Xsym = Total[Table[hs[g, X] g, {g, Rest[gsm]}]];
Xcs = hs[First[gsm], X] First[gsm];
Xrest = X - Xanti - Xsym - Xcs;
nx = Re[hs[X, X]];
Print["K2 Bruchteile: G_anti ", N[Re[hs[Xanti, Xanti]]/nx, 14], "; G_sym ", N[Re[hs[Xsym, Xsym]]/nx, 14], "; zirk-sym ", N[Re[hs[Xcs, Xcs]]/nx, 6], "; Rest ", N[Re[hs[Xrest, Xrest]]/nx, 6], "; dim G_sym = ", Length[gsm] - 1];
(* K3 *)
brannen[dl_] := Table[1 + Sqrt[2] Cos[dl + 2 Pi k/3], {k, 0, 2}];
Nhat[dnu_] := Module[{l = SortBy[brannen[dnu], Abs], c, b2, b},
  c = l[[1]] - 1; b2 = ((l[[2]] - l[[3]])^2 - c^2)/8; b = Sqrt[b2];
  {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
eigU[M_] := Module[{v, w}, {v, w} = Eigensystem[M]; w = Map[Normalize, w]; Transpose[w[[Ordering[Abs[v]]]]]];
angles[Vm_] := Module[{p = Abs[Vm]^2, s13, s12, s23, J, c12, c23, cd, sd},
  s13 = p[[1, 3]]; s12 = p[[1, 2]]/(1 - s13); s23 = p[[2, 3]]/(1 - s13);
  J = Im[Vm[[1, 1]] Vm[[2, 2]] Conjugate[Vm[[1, 2]]] Conjugate[Vm[[2, 1]]]];
  c12 = Sqrt[1 - s12]; c23 = Sqrt[1 - s23];
  cd = (p[[2, 1]] - s12 c23^2 - c12^2 s23 s13)/(2 Sqrt[s12 c12^2 s23 c23^2 s13]);
  sd = J/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
  {s12, s13, s23, Mod[ArcTan[cd, sd]/Degree, 360], sd, p[[1, 1]]}];
Un = eigU[Nhat[Pi/6 - phi]];
mix[M_] := angles[ConjugateTranspose[eigU[M]].Un];
Print["K3 Reihenfolge {s12,s13,s23,dCP,sin d,|Ue1|^2}"];
Print["K3 C0 allein : ", N[mix[N[C0, prec]], 10]];
Print["K3 M_D       : ", N[mix[N[MD, prec]], 10]];
XA = Xanti; Print["K3 M(X_anti) : ", N[mix[N[MatrixExp[I XA].C0.MatrixExp[-I XA], prec]], 10]];
copt = Re[hs[P, I (XA.C0 - C0.XA)]]/hs[I (XA.C0 - C0.XA), I (XA.C0 - C0.XA)] // Re;
Xp = copt XA; Print["K3 c = ", N[copt, 10], "; M(X') : ", N[mix[N[MatrixExp[I Xp].C0.MatrixExp[-I Xp], prec]], 10]];
(* additive Seed-Form *)
th = Pi/12 - phi; lamSeed = Table[1 + Sqrt[2] Cos[th + 2 Pi k/3], {k, 0, 2}];
rho = Sqrt[1 - kap^2/3];
dE = d /. FindRoot[Re[Det[Cm[rho, d] + P]] == Times @@ lamSeed, {d, 132.6375 Degree}, WorkingPrecision -> 30];
Print["K0 rho = ", N[rho, 12], "; delta_e = ", N[dE/Degree, 12], " Grad; Mischung M_A: ", N[mix[N[Cm[rho, dE] + P, prec]], 10]];
