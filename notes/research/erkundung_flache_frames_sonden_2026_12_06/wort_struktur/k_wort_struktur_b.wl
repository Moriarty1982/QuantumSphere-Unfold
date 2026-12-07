(* Erkundung Punkt 60, Gegenprobe Wolfram: Mitte Q_L(z)Q_R(z) und ein Wort für ein unteres k *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
LL = Table[Transpose[Table[mult[e[k], e[j]], {j, 0, 15}]], {k, 0, 15}];
RR = Table[Transpose[Table[mult[e[j], e[k]], {j, 0, 15}]], {k, 0, 15}];
Lz[{i_, j_, s_}] := (LL[[i + 1]] + s LL[[j + 1]])/Sqrt[2]; Rz[{i_, j_, s_}] := (RR[[i + 1]] + s RR[[j + 1]])/Sqrt[2];
QL[z_] := MatrixExp[Pi/2 Lz[z]]; QR[z_] := MatrixExp[Pi/2 Rz[z]];
z = {1, 10, -1}; zv = (e[1] - e[10])/Sqrt[2];
Print["Eigenwerte von L(z)+R(z): ", Tally[Eigenvalues[Lz[z] + Rz[z]]]];
Print["Q_L(z)Q_R(z) == -1 auf (e0, z): ", Simplify[QL[z].QR[z]] == IdentityMatrix[16] - 2 Outer[Times, e[0], e[0]] - 2 Outer[Times, zv, zv]];
W[k_] := Module[{m = IdentityMatrix[16]}, m[[All, 1]] = 0; m[[All, k + 1]] = 0; m[[k + 1, 1]] = 1; m[[1, k + 1]] = -1; m];
a = {1, 10, -1}; b = {1, 11, -1}; c = {1, 10, 1};
w = QL[a].QL[b].QL[c].QR[c].QR[b].QR[a];
Print["k = 1: Wort (e1-e10)(e1-e11)(e1+e10) == W_1^-1 (e1 -> e0): ", Simplify[TrigExpand[w - Transpose[W[1]]]] == ConstantArray[0, {16, 16}]];
