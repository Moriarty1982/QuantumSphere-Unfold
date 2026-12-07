(* H527, Gegenprobe Wolfram: unabhängiges Cayley-Dickson-Produkt, Nullteiler, Spektren, Q = MatrixExp[Pi/2 M], Lie-Algebra, die sieben Wörter exakt *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
LL = Table[Transpose[Table[mult[e[k], e[j]], {j, 0, 15}]], {k, 0, 15}];
RR = Table[Transpose[Table[mult[e[j], e[k]], {j, 0, 15}]], {k, 0, 15}];
diags = Flatten[Table[{i, j, s}, {i, 1, 14}, {j, i + 1, 15}, {s, {1, -1}}], 2];
Lv[{i_, j_, s_}] := LL[[i + 1]] + s LL[[j + 1]];
zds = Select[diags, Function[d, AnyTrue[diags, (Lv[d].(e[#[[1]]] + #[[3]] e[#[[2]]]) == ConstantArray[0, 16]) &]]];
Print["Nullteiler-Diagonalen: ", Length[zds]];
Ms = Flatten[Table[{Lv[d]/Sqrt[2], (RR[[d[[1]] + 1]] + d[[3]] RR[[d[[2]] + 1]])/Sqrt[2]}, {d, zds}], 1];
Print["Spektren von -M^2 (Häufigkeit): ", Tally[Sort /@ (Eigenvalues[-#.#] & /@ Ms)]];
Print["Kern-Dimension 4 für alle: ", AllTrue[Ms, MatrixRank[#] == 12 &]];
M = (LL[[2]] + LL[[11]])/Sqrt[2]; Q = MatrixExp[Pi/2 M];
Print["Eigenwerte von Q (z = (e1+e10)/Sqrt2): ", Tally[FullSimplify[Eigenvalues[Q]]]];
Print["Q orthogonal: ", FullSimplify[Q.Transpose[Q]] == IdentityMatrix[16], "; Q^n = 1 für ein n <= 500: ", AnyTrue[Range[500], Max[Abs[N[MatrixPower[N[Q, 40], #], 40] - IdentityMatrix[16]]] < 10^-20 &]];
Mn = N[Ms]; comm = Flatten[Table[Mn[[a]].Mn[[b]] - Mn[[b]].Mn[[a]], {a, 1, Length[Mn], 7}, {b, 1, Length[Mn], 5}], 1];
Print["Spann der L(z), R(z): ", MatrixRank[Flatten /@ Mn], "; mit einer Kommutator-Stufe (Stichprobe): ", MatrixRank[Flatten /@ Join[Mn, comm]], " (so(16) = 120)"];
QL[{i_, j_, s_}] := MatrixExp[Pi/2 (LL[[i + 1]] + s LL[[j + 1]])/Sqrt[2]];
QR[{i_, j_, s_}] := MatrixExp[Pi/2 (RR[[i + 1]] + s RR[[j + 1]])/Sqrt[2]];
W[k_] := Module[{m = IdentityMatrix[16]}, m[[All, 1]] = 0; m[[All, k + 1]] = 0; m[[k + 1, 1]] = 1; m[[1, k + 1]] = -1; m];
words = {9 -> {{1, 10, -1}, {1, 10, 1}, {2, 11, 1}}, 10 -> {{1, 10, -1}, {1, 10, 1}, {1, 11, 1}}, 11 -> {{1, 10, -1}, {2, 11, -1}, {3, 10, -1}},
   12 -> {{1, 12, -1}, {1, 12, 1}, {1, 13, 1}}, 13 -> {{1, 12, -1}, {2, 11, -1}, {3, 10, -1}}, 14 -> {{1, 14, -1}, {1, 14, 1}, {1, 15, -1}}, 15 -> {{1, 14, -1}, {1, 15, -1}, {1, 15, 1}}};
Do[{k, zs} = List @@ r; m = QL[zs[[1]]].QL[zs[[2]]].QL[zs[[3]]].QR[zs[[3]]].QR[zs[[2]]].QR[zs[[1]]];
  Print["k = ", k, ": Wort == W_k exakt: ", Simplify[TrigExpand[m - W[k]]] == ConstantArray[0, {16, 16}]], {r, words}];
