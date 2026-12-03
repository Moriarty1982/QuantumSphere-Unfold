(* H398 k626b: exakte Gegenprobe fuer die Auswahl (0,1,5,8): Dublett, Hauptwinkel, E4-Matrizen. Cayley-Dickson wie k325 (Konvention: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))). *)
cj[x_] := Join[{First[x]}, -Rest[x]];
mu[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]]; h = n/2;
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mu[a, c] - mu[cj[d], b], mu[d, a] + mu[b, cj[c]]]];
bas[n_, i_] := UnitVector[n, i + 1];
Lop[a_] := Transpose[Table[mu[a, bas[32, j]], {j, 0, 31}]];
f = {{1, 0}, {-1/2, Sqrt[3]/2}, {-1/2, -Sqrt[3]/2}};
vs = Flatten[Table[KroneckerProduct[f[[i]], f[[j]]] // Flatten, {i, 3}, {j, 3}], 1];
sel = {1, 2, 6, 9};  (* Kopien 0,1,5,8, 1-basiert *)
V4 = vs[[sel]];
embv[i_, v_] := Module[{x = ConstantArray[0, 32]}, Do[x[[8 m + i + 1]] = v[[m + 1]], {m, 0, 3}]; x];
c = First[NullSpace[Append[Transpose[V4], {1, 1, 1, 1}]]];
Print["V4 = ", V4 // MatrixForm, "  null([V^T;1]) = ", c];
c = c/Max[Abs[c]]; Print["c = ", c];
place[cc_, comp_] := Flatten[Table[ReplacePart[ConstantArray[0, 8], comp + 1 -> cc[[k]]], {k, 4}]];
d0 = place[c, 0]; d7 = place[c, 7];
Phi[x_] := Sum[Module[{y = x[[8 (k - 1) + 1 ;; 8 k]]}, y[[1]] UnitVector[32, 1] + Sum[y[[i + 1]] embv[i, V4[[k]]], {i, 1, 7}]], {k, 4}];
Print["Phi d0 = ", Phi[d0] // Norm, "; Phi d7 = ", Phi[d7] // Norm, " (exakt, 0 erwartet)"];
(* Blk-Lesart: d als HS(5)-Vektor *)
n0 = d0/Norm[d0]; n7 = d7/Norm[d7];
S0 = {UnitVector[32, 1], UnitVector[32, 9]};
Mo = Table[S0[[i]].{n0, n7}[[j]], {i, 2}, {j, 2}];
Print["Hauptwinkel (Grad) Kern vs Dublett(Blk): ", ArcCos[SingularValueList[Mo]]*180/Pi // Simplify, "; Singulaerwerte ", SingularValueList[Mo]];
(* E4 *)
C32 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 31]]];
ops = <|"C32" -> C32, "L(e8)" -> Lop[UnitVector[32, 9]]|>;
Do[AssociateTo[ops, "L(emb(e7,v_" <> ToString[k] <> "))" -> Lop[embv[7, V4[[k]]]]], {k, 4}];
Do[Print[nm, ": Kern M = ", MatrixForm[Simplify[S0 . ops[nm] . Transpose[S0]]],
   " Leck = ", Simplify[Norm[ops[nm] . Transpose[S0] - Transpose[S0] . (S0 . ops[nm] . Transpose[S0])]],
   " | Dublett(Blk) M = ", MatrixForm[Simplify[{n0, n7} . ops[nm] . Transpose[{n0, n7}]]],
   " Leck = ", Simplify[Norm[ops[nm] . Transpose[{n0, n7}] - Transpose[{n0, n7}] . ({n0, n7} . ops[nm] . Transpose[{n0, n7}])]]], {nm, Keys[ops]}];
(* Lesart V: T1_V = (+)conj8, L_V = (+)L_e7 auf V; Intertwiner C32 Phi = Phi T1_V *)
PhiM = Transpose[Table[Phi[UnitVector[32, j]], {j, 32}]];
T1V = DiagonalMatrix[Flatten[Table[{1, -1, -1, -1, -1, -1, -1, -1}, 4]]];
L7 = Transpose[Table[mu[UnitVector[8, 8], UnitVector[8, j]], {j, 8}]];
LV = KroneckerProduct[IdentityMatrix[4], L7];
Print["C32.Phi - Phi.T1V = Nullmatrix: ", Simplify[C32 . PhiM - PhiM . T1V] === ConstantArray[0, {32, 32}]];
Print["Dublett(V): T1V-Matrix ", MatrixForm[{n0, n7} . T1V . Transpose[{n0, n7}]], "; LV-Matrix ", MatrixForm[{n0, n7} . LV . Transpose[{n0, n7}]],
  "; Leck T1V ", Norm[T1V . Transpose[{n0, n7}] - Transpose[{n0, n7}] . ({n0, n7} . T1V . Transpose[{n0, n7}])], ", LV ", Norm[LV . Transpose[{n0, n7}] - Transpose[{n0, n7}] . ({n0, n7} . LV . Transpose[{n0, n7}])]];
x = ReplacePart[ConstantArray[0, 32], {1 -> 1, 9 -> -1}];
Print["Abstieg L_V: |Phi x| = ", Norm[Phi[x]], ", |Phi L_V x| = ", Simplify[Norm[Phi[LV . x]]]];
(* E3: Loesungsraum U mit U Ckern = T1 U, U L8kern = L7 U *)
Ck = DiagonalMatrix[{1, -1}]; L8k = {{0, -1}, {1, 0}}; U = Array[u, {2, 2}];
Print["E3 Loesung: ", Solve[Flatten[{U . Ck == Ck . U, U . L8k == L8k . U}], Flatten[U]]];
