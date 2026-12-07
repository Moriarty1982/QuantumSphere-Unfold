(* Erkundung Punkt 61, Gegenprobe Wolfram: W_8 braucht eine Strebe (e_i ± e_{i+8}), kein Nullteiler *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
LL = Table[Transpose[Table[mult[e[k], e[j]], {j, 0, 15}]], {k, 0, 15}];
RR = Table[Transpose[Table[mult[e[j], e[k]], {j, 0, 15}]], {k, 0, 15}];
Lz[{i_, j_, s_}] := (LL[[i + 1]] + s LL[[j + 1]])/Sqrt[2]; Rz[{i_, j_, s_}] := (RR[[i + 1]] + s RR[[j + 1]])/Sqrt[2];
QL[z_] := MatrixExp[Pi/2 Lz[z]]; QR[z_] := MatrixExp[Pi/2 Rz[z]];
W[k_] := Module[{m = IdentityMatrix[16]}, m[[All, 1]] = 0; m[[All, k + 1]] = 0; m[[k + 1, 1]] = 1; m[[1, k + 1]] = -1; m];
s = {1, 9, 1};
Print["Strebe (e1+e9)/Sqrt2 ist kein Nullteiler: Det L = ", Det[Lz[s]], ", Eigenwerte L: ", Tally[Eigenvalues[Lz[s]]]];
Print["Eigenwerte L+R der Strebe: ", Tally[Eigenvalues[Lz[s] + Rz[s]]]];
Print["e0, e8 im Frequenz-1-Raum aller 84 Nullteiler (L und R): ", And @@ Flatten[Table[If[Abs[i - j] != 8 && i < j, With[{zz = {i, j, sg}}, {Lz[zz].Lz[zz].e[0] == -e[0], Lz[zz].Lz[zz].e[8] == -e[8], Rz[zz].Rz[zz].e[0] == -e[0], Rz[zz].Rz[zz].e[8] == -e[8]}], True], {i, 1, 7}, {j, 9, 15}, {sg, {1, -1}}]]];
a = {1, 9, 1}; b = {2, 11, -1}; c = {2, 11, 1};
w = QL[a].QL[b].QL[c].QR[c].QR[b].QR[a];
Print["Wort Strebe(e1+e9) (e2-e11) (e2+e11) == W_8: ", Simplify[TrigExpand[w - W[8]]] == ConstantArray[0, {16, 16}], " | == W_8^-1: ", Simplify[TrigExpand[w - Transpose[W[8]]]] == ConstantArray[0, {16, 16}]];
a = {1, 10, -1}; b = {4, 15, 1}; c = {2, 9, 1};
w = QL[a].QL[b].QL[c].QR[c].QR[b].QR[a];
Print["Ohne Strebe (e1-e10)(e4+e15)(e2+e9): -1 auf (e0,e8): ", Simplify[TrigExpand[w - (IdentityMatrix[16] - 2 Outer[Times, e[0], e[0]] - 2 Outer[Times, e[8], e[8]])]] == ConstantArray[0, {16, 16}]];
