(* Erkundung Punkt 62, Gegenprobe Wolfram: Zahl der reinen Vorzeichen-Automorphismen der Sedenionen (Python: 16, Gruppe 168 * 16 = 2688) *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mult[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mult[a, c] - mult[conj[d], b], mult[d, a] + mult[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
tab = Table[mult[e[i], e[j]], {i, 0, 15}, {j, 0, 15}];
sg = Table[tab[[i + 1, j + 1, BitXor[i, j] + 1]], {i, 0, 15}, {j, 0, 15}];
isAut[s_] := And @@ Flatten[Table[s[[i + 1]] s[[j + 1]] sg[[i + 1, j + 1]] == sg[[i + 1, j + 1]] s[[BitXor[i, j] + 1]], {i, 0, 15}, {j, 0, 15}]];
signs = Select[Tuples[{1, -1}, 15], isAut[Prepend[#, 1]] &];
Print["reine Vorzeichen-Automorphismen der Sedenionen: ", Length[signs]];
Print["davon mit e8 -> -e8: ", Count[signs, s_ /; s[[8]] == -1]];
