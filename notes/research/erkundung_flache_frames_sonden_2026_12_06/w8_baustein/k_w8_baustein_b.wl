(* Erkundung Punkt 63, Gegenprobe Wolfram: Wort der Länge 18 aus Nullteiler-Vierteldrehungen = W_8 exakt *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
LL = Table[Transpose[Table[mult[e[k], e[j]], {j, 0, 15}]], {k, 0, 15}];
RR = Table[Transpose[Table[mult[e[j], e[k]], {j, 0, 15}]], {k, 0, 15}];
Lz[{i_, j_, s_}] := (LL[[i + 1]] + s LL[[j + 1]])/Sqrt[2]; Rz[{i_, j_, s_}] := (RR[[i + 1]] + s RR[[j + 1]])/Sqrt[2];
Q["L", z_, ex_] := MatrixExp[ex Pi/2 Lz[z]]; Q["R", z_, ex_] := MatrixExp[ex Pi/2 Rz[z]];
W[k_] := Module[{m = IdentityMatrix[16]}, m[[All, 1]] = 0; m[[All, k + 1]] = 0; m[[k + 1, 1]] = 1; m[[1, k + 1]] = -1; m];
c = {{"L", {1, 10, -1}, 1}, {"L", {1, 11, -1}, 1}, {"L", {2, 9, -1}, 1}, {"R", {2, 9, -1}, 1}, {"R", {1, 11, -1}, 1}, {"R", {1, 10, -1}, 1}};
w9 = {{"L", {1, 10, -1}, 1}, {"L", {1, 10, 1}, 1}, {"L", {2, 11, 1}, 1}, {"R", {2, 11, 1}, 1}, {"R", {1, 10, 1}, 1}, {"R", {1, 10, -1}, 1}};
inv[w_] := Reverse[{#[[1]], #[[2]], -#[[3]]} & /@ w];
ev[w_] := Simplify[TrigExpand[Dot @@ (Q @@ # & /@ w)]];
cm = ev[c];
Print["Baustein c ganzzahlig: ", AllTrue[Flatten[cm], IntegerQ], " | c e0 = ", cm.e[0] == -e[0] || cm.e[0] == e[0], " | c e9 = ±e8: ", cm.e[9] == e[8] || cm.e[9] == -e[8]];
Print["W_9-Wort (H527) == W_9: ", ev[w9] == W[9]];
Print["c W_9 c^-1 == W_8 (Länge 18): ", Simplify[cm.W[9].Transpose[cm]] == W[8]];
