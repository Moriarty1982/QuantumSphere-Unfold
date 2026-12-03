(* k624b: unabhaengige Gegenprobe der Kernzahlen von k624 (H396). Geschuetzte Symbole vermieden. *)
dec[m_] := Module[{n = Length[m], o, d},
  o = Simplify[(Total[m, 2] - Tr[m])/(n (n - 1))]; d = Simplify[Tr[m]/n];
  {n, o, Simplify[d - o], Simplify[m - o ConstantArray[1, {n, n}] - (d - o) IdentityMatrix[n]] === ConstantArray[0, {n, n}]}];
jj[n_] := ConstantArray[1, {n, n}];
Print["B1 N=4 {N,a,b,S4inv}: ", dec[gg (jj[4] - IdentityMatrix[4])]];
Print["B1 N=4 Spektrum: ", Eigenvalues[gg (jj[4] - IdentityMatrix[4])]];
Print["B2 N=4 {N,a,b,S4inv}: ", dec[la jj[4]]];
Print["B2 N=4 Spektrum: ", Eigenvalues[la jj[4]]];
sy = {{0, -I}, {I, 0}}; sx = {{0, 1}, {1, 0}}; cc = {{1, 0}, {0, -1}};
kp = MatrixExp[hh sy]/Sqrt[2 Cosh[2 hh]]; km = MatrixExp[-hh sy]/Sqrt[2 Cosh[2 hh]];
Print["B3 Faktoren {getrennt, Interferenz} fuer M=1,C,sx,sy:"];
Do[Print[Simplify[{ConjugateTranspose[kp].mm.kp + ConjugateTranspose[km].mm.km, ConjugateTranspose[kp].mm.km + ConjugateTranspose[km].mm.kp}, Element[hh, Reals]]],
  {mm, {IdentityMatrix[2], cc, sx, sy}}];
c4 = {{0, 3, 3, -3}, {3, 0, -1, -1}, {3, -1, 0, -1}, {-3, -1, -1, 0}};
Print["B4 Modenmatrix {N,a,b,S4inv}: ", dec[c4], "  Spektrum: ", Eigenvalues[c4], "  Kreuzblock Rang: ", MatrixRank[{{3, -3}, {-1, -1}}]];
sw[i_, j_] := Normal[SparseArray[Table[Module[{t = IntegerDigits[s, 2, 4], u}, u = t; u[[{i, j}]] = t[[{j, i}]]; {FromDigits[u, 2] + 1, s + 1} -> 1], {s, 0, 15}], {16, 16}]];
cs = {{1, 2, 3}, {1, 3, 3}, {1, 4, -3}, {2, 3, -1}, {2, 4, -1}, {3, 4, -1}};
hop = Total[#[[3]] sw[#[[1]], #[[2]]] & /@ cs];
Print["B4 Tauschoperator Spektrum H: ", Sort[Eigenvalues[hop]]];
Print["B4 Spektrum sum S_ij (koeff 1): ", Sort[Eigenvalues[Total[sw[#[[1]], #[[2]]] & /@ cs]]]];
Print["G1 Lepton {N,a,b,S4inv}: ", dec[{{1, 1/4, 5/8, 5/8}, {1/4, 1, 5/8, 5/8}, {5/8, 5/8, 1, 1/4}, {5/8, 5/8, 1/4, 1}}]];
Print["G1 Farbe {N,a,b,S4inv}: ", dec[{{1, -1/2, 1/4, 1/4}, {-1/2, 1, 1/4, 1/4}, {1/4, 1/4, 1, -1/2}, {1/4, 1/4, -1/2, 1}}]];
Print["G1 Spektren: ", Eigenvalues[{{1, 1/4, 5/8, 5/8}, {1/4, 1, 5/8, 5/8}, {5/8, 5/8, 1, 1/4}, {5/8, 5/8, 1/4, 1}}], Eigenvalues[{{1, -1/2, 1/4, 1/4}, {-1/2, 1, 1/4, 1/4}, {1/4, 1/4, 1, -1/2}, {1/4, 1/4, -1/2, 1}}]];
Print["G3 {N,a,b,S3inv}: ", dec[{{1, -1/2, -1/2}, {-1/2, 1, -1/2}, {-1/2, -1/2, 1}}], " G2 Lepton: ", dec[{{1, 1/4, 1/4}, {1/4, 1, 1/4}, {1/4, 1/4, 1}}]];
Print["G5 {N,a,b,inv}: ", dec[{{1, Sech[2 hh]}, {Sech[2 hh], 1}}]];
Print["G9 Spektrum: ", Eigenvalues[{{0, gg, gg}, {gg, 0, gg}, {gg, gg, ee}}], "  det(3g-H)= ", Factor[Det[3 gg IdentityMatrix[3] - {{0, gg, gg}, {gg, 0, gg}, {gg, gg, ee}}]]];
