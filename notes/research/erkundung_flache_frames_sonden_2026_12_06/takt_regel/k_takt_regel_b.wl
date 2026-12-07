(* Punkt 66 Gegenprobe: Automorphismen von S (Index-Raum) unter GL(3,2) × Vorzeichen, mit Kern-Paar fest; Bahnen des Stabilisators von e_9 *)
Si = {{0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1, -1, -1, 1}, {1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1, 1, -1, -1}, {1, -1, 1, 0, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, 1, -1}, {1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1, 1, 1, 1, 1}, {1, -1, 1, -1, 1, 0, 1, -1, -1, 1, -1, 1, -1, 1, -1, 1}, {1, -1, -1, 1, 1, -1, 0, 1, -1, 1, 1, -1, -1, 1, 1, -1}, {1, 1, -1, -1, 1, 1, -1, 0, -1, -1, 1, 1, -1, -1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1}, {1, -1, 1, -1, 1, -1, -1, 1, 1, 0, 1, -1, 1, -1, -1, 1}, {1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1, 1, 1, -1, -1}, {1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, -1, 0, 1, 1, 1}, {1, 1, -1, 1, -1, -1, -1, 1, 1, 1, -1, 1, -1, 0, -1, 1}, {1, 1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, 0, -1}, {1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, -1, 1, 0}};
tau = {0, 1, 1, 1, 1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1};
vec[i_] := IntegerDigits[i, 2, 3]; idx[v_] := FromDigits[Mod[v, 2], 2];
gl = Select[Tuples[{0, 1}, {3, 3}], Mod[Det[#], 2] == 1 &];
perm[g_] := Join[Table[idx[g . vec[i]], {i, 0, 7}], Table[8 + idx[g . vec[i]], {i, 0, 7}]];
(* Vorzeichen aus Zeile 0 bestimmt: s_j = S[0,j] / S[0,p_j]; dann Gleichung prüfen *)
autQ[p_, s8_] := Module[{s = Table[If[j == 0, 1, If[j == 8, s8, Si[[1, j + 1]]/Si[[1, p[[j + 1]] + 1]]]], {j, 0, 15}]},
   And @@ Flatten[Table[s[[i + 1]] s[[j + 1]] Si[[p[[i + 1]] + 1, p[[j + 1]] + 1]] == Si[[i + 1, j + 1]], {i, 0, 15}, {j, 0, 15}]]];
auts = Select[Flatten[Table[{perm[g], s8}, {g, gl}, {s8, {1, -1}}], 1], autQ @@ # &];
Print["|GL(3,2)| = ", Length[gl], "; Automorphismen von S mit e0 fest (Indizes linear, Kern e8 = ±e8): ", Length[auts]];
Print["transitiv auf 9..15: ", Union[#[[1, 10]] & /@ auts] == Range[9, 15]];
stab9 = Select[auts, #[[1, 10]] == 9 &];
Print["Stabilisator von e9: ", Length[stab9], "; Bahnen: ", Union[Table[Union[#[[1, j + 1]] & /@ stab9], {j, 0, 15}]]];
Print["S[e9, j] auf den Bahnen: ", Table[o -> Union[Si[[10, # + 1]] & /@ o], {o, Select[Union[Table[Union[#[[1, j + 1]] & /@ stab9], {j, 0, 15}]], Length[#] > 1 &]}]];
