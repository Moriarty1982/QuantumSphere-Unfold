(* H397 k625b: unabhaengige Wolfram-Gegenprobe (exakt) zu k625: Auswahl (0,1,5,8), Gram, c, Symmetrie, B2-Matrizen. Symbole C, D, E, I, N, O, K vermieden. *)
conj[x_List] := Prepend[-Rest[x], First[x]];
mul[x_List, y_List] := If[Length[x] == 1, x y,
  With[{h = Length[x]/2}, Module[{a = x[[;; h]], b = x[[h + 1 ;;]], c1 = y[[;; h]], d1 = y[[h + 1 ;;]]},
    Join[mul[a, c1] - mul[conj[d1], b], mul[d1, a] + mul[b, conj[c1]]]]]];
fv = {{1, 0}, {-1/2, Sqrt[3]/2}, {-1/2, -Sqrt[3]/2}};
VS = Flatten[Table[Flatten[Outer[Times, fv[[i]], fv[[j]]]], {i, 3}, {j, 3}], 1];
sel = {0, 1, 5, 8} + 1;
V4 = VS[[sel]];
Print["Gram der v (4x4): ", MatrixForm[V4 . Transpose[V4]]];
cNull = NullSpace[Join[Transpose[V4], {{1, 1, 1, 1}}]];
Print["Nullraum [v;1]: ", cNull];
cv = First[cNull];
unit[n_, i_] := UnitVector[n, i];
embed[a_List, v_List] := Module[{x = ConstantArray[0, 32]}, Do[x[[8 k + 1 + Range[7]]] = v[[k + 1]] a, {k, 0, 3}]; x];
Bk[v_] := Join[{unit[32, 1]}, Table[embed[unit[7, i], v], {i, 7}]];
y0 = (unit[8, 1] + I unit[8, 8])/Sqrt[2];
iota[v_, y_] := Transpose[Bk[v]] . y;
X = Table[iota[V4[[k]], y0], {k, 4}];
Gl = Simplify[Conjugate[X] . Transpose[X]];
Print["Lepton-Gram (q=0, y=(e0+i e7)/sqrt2): ", MatrixForm[Gl]];
Print["Eigenwerte: ", Eigenvalues[Gl], " ; Gc = ", Simplify[Gl . cv]];
J4 = ConstantArray[1, {4, 4}]; id = IdentityMatrix[4];
sol = Solve[Flatten[Gl - a J4 - b id] == 0, {a, b}];
Print["G = a J4 + b 1 exakt loesbar? ", sol];
ls = LeastSquares[Transpose[{Flatten[J4], Flatten[id]}], Flatten[Gl]];
Print["Kleinste Quadrate (a,b) = ", ls, " ; Rest-Norm = ", Simplify[Norm[Flatten[Gl] - ls[[1]] Flatten[J4] - ls[[2]] Flatten[id]]]];
perms = Permutations[Range[4]];
pm[p_] := Table[If[p[[j]] == i, 1, 0], {i, 4}, {j, 4}];
grp = Select[perms, Simplify[pm[#] . Gl . Transpose[pm[#]] - Gl] == ConstantArray[0, {4, 4}] &];
Print["Permutationsgruppe Ordnung: ", Length[grp], " ; Elemente: ", grp];
Print["Vorzeichenmuster c: ", Sign /@ cv, " ; c = ", cv];
Print["Eigenvektor zum fuehrenden EW: ", Eigenvectors[Gl][[1]]];
(* Farb-Gram: y = Imaginaer e1 (q = 1/3 gleichwertig) *)
yc = unit[8, 2]; Xc = Table[iota[V4[[k]], yc], {k, 4}]; Gc = Simplify[Conjugate[Xc] . Transpose[Xc]];
Print["Farb-Gram: ", MatrixForm[Gc], " EW ", Eigenvalues[Gc]];
(* B2 *)
e8 = IdentityMatrix[8]; e16 = IdentityMatrix[16];
Lm8[i_] := Transpose[Table[mul[e8[[i]], e8[[k]]], {k, 8}]];
Rm8[i_] := Transpose[Table[mul[e8[[k]], e8[[i]]], {k, 8}]];
Lm16[i_] := Transpose[Table[mul[e16[[i]], e16[[k]]], {k, 16}]];
Q8 = 1/2 IdentityMatrix[8] - I/6 Lm8[8] - I/3 Rm8[8];
sub = {1, 8};
Qd = Q8[[sub, sub]];
Print["Q auf (e0,e7): ", MatrixForm[Qd]];
Ud[ph_] := FullSimplify[MatrixExp[I ph Qd]];
Print["exp(i phi Q) = ", MatrixForm[Simplify[ExpToTrig[Ud[phi]]]]];
Print["phi = Pi: ", Ud[Pi] // MatrixForm, " ; phi = Pi/2 auf e0: ", Simplify[Ud[Pi/2] . {1, 0}], " ; mit Phase Exp[-I Pi/4]: ", Simplify[Exp[-I Pi/4] Ud[Pi/2] . {1, 0}]];
T1 = DiagonalMatrix[{1, -1}]; L7 = Lm8[8][[sub, sub]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; L16 = Lm16[9];
JB = L16 . C16;
Print["Kern C|K = ", C16[[{1, 9}, {1, 9}]], " ; L8|K = ", L16[[{1, 9}, {1, 9}]], " ; J_B|K = ", JB[[{1, 9}, {1, 9}]]];
Print["T1 = C|K: ", T1 == C16[[{1, 9}, {1, 9}]], " ; L7 = L8|K: ", L7 == L16[[{1, 9}, {1, 9}]], " ; L7.T1 = J_B|K = sigma_x: ", L7 . T1 == JB[[{1, 9}, {1, 9}]] && L7 . T1 == PauliMatrix[1]];
Print["T1 Q T1 = 1 - Q: ", T1 . Qd . T1 == IdentityMatrix[2] - Qd, " ; Conjugate[Q] = 1 - Q: ", Conjugate[Qd] == IdentityMatrix[2] - Qd];
Print["exp(i Pi Q) . L7^-1 = ", Simplify[Ud[Pi] . Inverse[L7]]];
th = Symbol["th"];
Print["sigma_x-Fixpunkt (+1): ", Reduce[PauliMatrix[1] . {Cos[th], Sin[th]} == {Cos[th], Sin[th]} && 0 <= th < Pi, th]];
Print["Gruppe <T1,L7> Ordnung: ", Length[Union[Flatten[Table[MatrixPower[T1, i] . MatrixPower[L7, j], {i, 0, 1}, {j, 0, 3}], 1]]] (* Elemente bis auf Vorzeichen in D4 mit -1 = L7^2 *)];
Print["Koide K = 1/(3 Cos[Pi/4]^2) = ", Simplify[1/(3 Cos[Pi/4]^2)]];
