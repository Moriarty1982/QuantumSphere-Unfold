(* H389 k617b: Wolfram-Gegenprobe, exakt (ganze/rationale Zahlen). Reelle 16x16-Matrizen auf R^16, reelles Skalarprodukt.
   Cayley-Dickson wie k616b: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)); e8 = Einheit Nr. 8 (0-basiert). C16 = diag(1^8,-1^8), J_B = L8.C16, J_L = L8^-1.R8, G = -L8/2 - R8. *)
conj[x_List] := Join[{First[x]}, -Rest[x]];
cd[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]];
n = 16; e[i_] := UnitVector[n, i + 1];
L[i_] := Transpose[Table[cd[e[i], e[k]], {k, 0, n - 1}]];
R[i_] := Transpose[Table[cd[e[k], e[i]], {k, 0, n - 1}]];
L8 = L[8]; R8 = R[8]; Id = IdentityMatrix[n];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; JL = Inverse[L8] . R8; G = -L8/2 - R8;
CB = (Id + JB)/2; CL = (Id + JL)/2;
Pker = DiagonalMatrix[Table[If[i == 0 || i == 8, 1, 0], {i, 0, 15}]];
zero[M_] := (M === ConstantArray[0, Dimensions[M]]);
Print["W0 Konstruktion exakt: L8^2+1 = 0: ", zero[L8 . L8 + Id], "; JB^2 = 1: ", zero[JB . JB - Id], "; JL^2 = 1: ", zero[JL . JL - Id], "; JB sym: ", zero[JB - Transpose[JB]], "; JL sym: ", zero[JL - Transpose[JL]]];
Print["W0b Kernbloecke: JB = ", JB[[{1, 9}, {1, 9}]], "; JL = ", JL[[{1, 9}, {1, 9}]], "; G = ", G[[{1, 9}, {1, 9}]]];
cnt[M_] := Module[{ev = Eigenvalues[M]}, {Count[ev, 1], Count[ev, -1], Length[ev] - Count[ev, 1] - Count[ev, -1]}];
Print["A Eigenwerte (+1,-1,andere): J_B ", cnt[JB], "; J_L ", cnt[JL], " | Spur J_B = ", Tr[JB], ", Spur J_L = ", Tr[JL]];
Print["A [J,L8]=0: J_B ", zero[JB . L8 - L8 . JB], ", J_L ", zero[JL . L8 - L8 . JL], " | {J,L8}=0: J_B ", zero[JB . L8 + L8 . JB], ", J_L ", zero[JL . L8 + L8 . JL]];
X = JB . JL; Y = JL . JB;
Print["B1 [J_B,J_L] = 0: ", zero[X - Y], " ; Norm = ", Norm[X - Y, "Frobenius"]];
Print["B1 X^2 = 1: ", zero[X . X - Id], "; X symmetrisch: ", zero[X - Transpose[X]], "; Eigenwerte X (+1,-1,andere): ", cnt[X], "; Spur X = ", Tr[X]];
Print["B1 [X,L8] = 0: ", zero[X . L8 - L8 . X], "; {X,L8} = 0: ", zero[X . L8 + L8 . X]];
cands = <|"1" -> Id, "C16" -> C16, "L8" -> L8, "L8^-1" -> Inverse[L8], "R8" -> R8, "R8^-1" -> Inverse[R8], "L8.R8" -> L8 . R8, "L8^-1.R8" -> JL,
  "R8.C16" -> R8 . C16, "C16.R8" -> C16 . R8, "R8^-1.C16" -> Inverse[R8] . C16, "L8^-1.C16" -> Inverse[L8] . C16, "L8.C16" -> JB, "C16.L8" -> C16 . L8,
  "2G/3" -> 2 G/3, "(2G/3)^2" -> (2 G/3) . (2 G/3), "(2G/3).C16" -> (2 G/3) . C16, "C16.(2G/3)" -> C16 . (2 G/3), "Pker" -> Pker, "J_B.Pker" -> JB . Pker|>;
Print["B1 Identitaet X = s*M (s = +-1) fuer M in Bestand: ", Flatten[Table[If[zero[X - s cands[k]], {k, s}, Nothing], {k, Keys[cands]}, {s, {1, -1}}], 1]];
Print["B1 R8 . C16 = -C16 . R8: ", zero[R8 . C16 + C16 . R8], "; R8^2 = -1: ", zero[R8 . R8 + Id]];
(* Gruppe *)
grp = {Id}; frontier = {Id};
While[frontier =!= {} && Length[grp] < 5000,
  new = {};
  Do[B = A . g; If[! MemberQ[grp, B], AppendTo[grp, B]; AppendTo[new, B]], {A, frontier}, {g, {JB, JL}}];
  frontier = new];
Print["B1 Ordnung der von J_B, J_L erzeugten Gruppe: ", Length[grp], "; abelsch: ", And @@ Flatten[Table[zero[A . B - B . A], {A, grp}, {B, grp}]], "; -1 enthalten: ", MemberQ[grp, -Id]];
ordM[M_] := Module[{P = M, k = 1}, While[P =!= Id && k < 100, P = P . M; k++]; k];
Print["B1 Ordnung X = ", ordM[X], ", J_B = ", ordM[JB], ", J_L = ", ordM[JL]];
(* B2 exakt *)
p45 = (e[0] + e[8])/Sqrt[2]; pm45 = (e[0] - e[8])/Sqrt[2];
wt[M_, p_] := Simplify[p . M . p];
Print["B2 Kern-45: <C_B> = ", wt[CB, p45], ", <C_L> = ", wt[CL, p45], "; C_B p - C_L p = ", Simplify[CB . p45 - CL . p45] === ConstantArray[0, 16], "; <J_B> = ", wt[JB, p45], ", <J_L> = ", wt[JL, p45]];
Print["B2 Kern-(-45): <C_B> = ", wt[CB, pm45], ", <C_L> = ", wt[CL, pm45], "; ||C_B p - C_L p|| = ", Simplify[Norm[CB . pm45 - CL . pm45]]];
Print["B2 e0: <C_B>, <C_L> = ", wt[CB, e[0]], ", ", wt[CL, e[0]], "; ||dC|| = ", Norm[CB . e[0] - CL . e[0]], " | e8: ", wt[CB, e[8]], ", ", wt[CL, e[8]], "; ||dC|| = ", Norm[CB . e[8] - CL . e[8]]];
Print["B2 Richtungen e_i (i != 0,8): <C_B> alle = ", Union[Table[wt[CB, e[i]], {i, Complement[Range[0, 15], {0, 8}]}]], "; <C_L> alle = ", Union[Table[wt[CL, e[i]], {i, Complement[Range[0, 15], {0, 8}]}]], "; ||dC|| alle = ", Union[Table[Norm[CB . e[i] - CL . e[i]], {i, Complement[Range[0, 15], {0, 8}]}]]];
Print["B2 G auf Kern: ", G[[{1, 9}, {1, 9}]], "; G^2 auf Kern: ", (G . G)[[{1, 9}, {1, 9}]], "; Eigenwerte G|Kern: ", Eigenvalues[G[[{1, 9}, {1, 9}]]], " (keine reellen Eigenvektoren)"];
Print["B2 Kern-Zustaende Re/Im der G-Eigenvektoren: (e0+-?) = e0 und e8: siehe e0, e8 oben (komplexer Eigenvektor (1, +-i)/Sqrt2: Re = e0/Sqrt2, Im = e8/Sqrt2)"];
Print["B2 T-feste Zustaende: C_B-C_L auf span(e0..e7) hat Matrix-Norm: ", Norm[((CB - CL) . DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[0, 8]]]), 2], " (exakt, Operatornorm von (C_B-C_L) eingeschraenkt auf T-fest)"];
Print["B2 max Gewichtsdifferenz auf T-festen Zuständen = max Eigenwert-Betrag von (C_B-C_L) restringiert auf span(e0..e7): ", Max[Abs[Eigenvalues[(CB - CL)[[1 ;; 8, 1 ;; 8]]]]]];
(* B3 *)
P45 = Outer[Times, p45, p45]; Pm45 = Outer[Times, pm45, pm45];
PHC = Pker . (Id + JB) . Pker/2; PHCm = Pker . (Id - JB) . Pker/2;
Plist = <|"Pker" -> Pker, "C_B" -> CB, "C_L" -> CL, "Port (1+C16)/2" -> (Id + C16)/2, "Port (1-C16)/2" -> (Id - C16)/2, "P45" -> P45, "P-45" -> Pm45, "HC (1+j)/2, j=sx auf Kern" -> PHC, "HC (1-j)/2" -> PHCm|>;
Do[P = Plist[k]; d = Simplify[P . CB . P - P . CL . P]; Print["B3 P = ", k, ": Rang ", MatrixRank[P], "; P C_B P == P C_L P: ", zero[d], "; Norm = ", Simplify[Norm[d, "Frobenius"]]], {k, Keys[Plist]}];
Print["B3 P45 == HC(1+j)/2: ", zero[P45 - PHC], "; span{psi45, L8 psi45}: Rang ", MatrixRank[{p45, L8 . p45}], ", orthogonal: ", Simplify[p45 . L8 . p45] === 0, " (Strahl-Paar spannt den Kern)"];
(* C *)
t = Symbol["t"];
zv = {Cos[t], Sin[t]};
Do[M = nm[[2]]; V = -(zv . M . zv)^2; Print["C Kanal ", nm[[1]], ": V(45) = ", Simplify[V /. t -> Pi/4], "; V' = ", Simplify[D[V, t] /. t -> Pi/4], "; V'' = ", Simplify[D[V, {t, 2}] /. t -> Pi/4], "; ||M||_HS^2 = ", Tr[Transpose[M] . M]],
  {nm, {{"J_B", JB[[{1, 9}, {1, 9}]]}, {"J_L", JL[[{1, 9}, {1, 9}]]}, {"C_B", CB[[{1, 9}, {1, 9}]]}, {"C_L", CL[[{1, 9}, {1, 9}]]}}}];
Print["FERTIG"];
