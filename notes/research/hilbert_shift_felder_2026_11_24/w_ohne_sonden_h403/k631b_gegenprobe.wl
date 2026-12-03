(* H403 k631b: Wolfram-Gegenprobe (exakt) zu k631_test_h403.py, Teil C. Lesart (II): M_L = L8.G, M_R = R8.G auf S = Kern + 3 Richtungsebenen (Lage N).
   Sedenionen wie k630b. Aufruf: ueber den MCP-Evaluator (zustandslos), Ausgabe in k631b_out.txt. N steht vor Sort. *)
conj[x_] := Join[{x[[1]]}, -x[[2 ;;]]];
mulr[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y,
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]]];
bs[i_] := UnitVector[16, i + 1];
Lmat[x_] := Transpose[Table[mulr[x, bs[i]], {i, 0, 15}]];
Rmat[x_] := Transpose[Table[mulr[bs[i], x], {i, 0, 15}]];
L8 = Lmat[bs[8]]; R8 = Rmat[bs[8]]; G = -L8/2 - R8;
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . Cm;
idxS = Join[{1, 9}, Flatten[Table[{n + 1, n + 9}, {n, {1, 2, 4}}]]];
sub[M_] := M[[idxS, idxS]];
ML = sub[L8 . G]; MR = sub[R8 . G];
KI = {1, 2}; DI = Range[3, 8];
Print["=== Spektren ==="];
Print["M_L symmetrisch: ", ML == Transpose[ML], "; Eigenwerte (absteigend): ", Sort[Eigenvalues[ML], Greater]];
Print["M_R symmetrisch: ", MR == Transpose[MR], "; Eigenwerte (absteigend): ", Sort[Eigenvalues[MR], Greater]];
Print["M_L|Kern = ", ML[[KI, KI]], "; M_L|Richtungen = -1/2 Einheit: ", ML[[DI, DI]] == -IdentityMatrix[6]/2, "; Mischblock Null: ", ML[[KI, DI]] == ConstantArray[0, {2, 6}]];
Print["M_R|Kern = ", MR[[KI, KI]], "; M_R|Richtungen = +1/2 Einheit: ", MR[[DI, DI]] == IdentityMatrix[6]/2, "; Mischblock Null: ", MR[[KI, DI]] == ConstantArray[0, {2, 6}]];
Print["=== C1/C3: Blockspuren, Quotienten ==="];
Print["L: Spur Kern ", Tr[ML[[KI, KI]]], ", Spur Richtungen ", Tr[ML[[DI, DI]]], ", Gesamtspur ", Tr[ML], "; signierter Quotient ", ML[[1, 1]]/ML[[3, 3]], ", unsigniert ", Abs[ML[[1, 1]]/ML[[3, 3]]]];
Print["R: Spur Kern ", Tr[MR[[KI, KI]]], ", Spur Richtungen ", Tr[MR[[DI, DI]]], ", Gesamtspur ", Tr[MR], "; signierter Quotient ", MR[[1, 1]]/MR[[3, 3]], ", unsigniert ", Abs[MR[[1, 1]]/MR[[3, 3]]]];
Print["Singulaerwerte M_L (exakt): ", Sort[SingularValueList[ML], Greater], "; M_R: ", Sort[SingularValueList[MR], Greater]];
Print["Kernrichtung phi: <v|M_L|v> = ", FullSimplify[{Cos[phi], Sin[phi], 0, 0, 0, 0, 0, 0} . ML . {Cos[phi], Sin[phi], 0, 0, 0, 0, 0, 0}], " (unabhaengig von phi); Eigenvektorrest ", FullSimplify[ML . {Cos[phi], Sin[phi], 0, 0, 0, 0, 0, 0} - 3/2 {Cos[phi], Sin[phi], 0, 0, 0, 0, 0, 0}]];
Print["=== C2: Gewichte ==="];
u = UnitVector[8, 1]; gs = {UnitVector[8, 3], UnitVector[8, 5], UnitVector[8, 7]};
Bv = Join[{u}, gs]; Mv = Bv . ML . Transpose[Bv];
Print["M_L auf (u,g1,g2,g3): ", Mv];
c = Total[Bv]/2;
Print["Gleichvektor c: Gewichte ", (Bv . c)^2, "; <c|M_L|c> = ", c . ML . c, "; Kernanteil ", c[[1]]^2 + c[[2]]^2];
lam = {3/2, -1/2, -1/2, -1/2};
sets = <|"Dimensionsanteil" -> {1, 1, 1, 1}/4, "|lambda|" -> Abs[lam]/Total[Abs[lam]], "lambda^2" -> lam^2/Total[lam^2]|>;
Do[Print[k, ": ", sets[k], "; Kern : Summe Richtungen = ", sets[k][[1]], " : ", Total[sets[k][[2 ;;]]],
   "; Paarzusammenlegungen mit Multimenge {1/4,1/4,1/2}: ",
   Count[Subsets[Range[4], {2}], p_ /; Sort[Join[{Total[sets[k][[p]]]}, sets[k][[Complement[Range[4], p]]]]] == {1/4, 1/4, 1/2}], " von 6"], {k, Keys[sets]}];
Print["=== C4: Schur-Term ==="];
Hkd = ML[[KI, DI]]; Hd = ML[[DI, DI]];
Print["Schur-Term bei z = 3, 3/2, 2: ", Table[Hkd . Inverse[z IdentityMatrix[6] - Hd] . Transpose[Hkd], {z, {3, 3/2, 2}}]];
Print["Mischblock von L8, R8, G, C, J_B, M_L, M_R auf S (Frobenius): ", Table[Norm[T[[KI, DI]], "Frobenius"] + Norm[T[[DI, KI]], "Frobenius"], {T, {sub[L8], sub[R8], sub[G], sub[Cm], sub[JB], ML, MR}}]];
Print["Dreisonden-Vergleich (Erkundung): Det[3g 1 - H] = ", Factor[Det[3 g IdentityMatrix[3] - {{0, g, g}, {g, 0, g}, {g, g, e}}]], " (Null genau bei e = 2g); Schur-Zweikanal diag(g + v^2/(z-e), -g) bei v^2/(z-e) = 2g: ", {g + 2 g, -g}];
Print["Kreuzblock M = {{3,-3},{-1,-1}}: Singulaerwerte ", SingularValueList[{{3, -3}, {-1, -1}}], ", Verhaeltnis ", SingularValueList[{{3, -3}, {-1, -1}}][[1]]/SingularValueList[{{3, -3}, {-1, -1}}][[2]]];
