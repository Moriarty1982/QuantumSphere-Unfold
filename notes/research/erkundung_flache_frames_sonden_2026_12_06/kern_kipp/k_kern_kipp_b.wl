(* Punkt 70 Gegenprobe: Kreuzterm B-Spalte / e8-Spalte nach einem Takt W_k, führende Ordnung ohne C/t^3, exakt *)
Si = {{0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1, -1, -1, 1}, {1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 1, 1, 1, 1, -1, -1}, {1, -1, 1, 0, -1, 1, -1, 1, -1, 1, -1, 1, 1, -1, 1, -1}, {1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1, 1, 1, 1, 1}, {1, -1, 1, -1, 1, 0, 1, -1, -1, 1, -1, 1, -1, 1, -1, 1}, {1, -1, -1, 1, 1, -1, 0, 1, -1, 1, 1, -1, -1, 1, 1, -1}, {1, 1, -1, -1, 1, 1, -1, 0, -1, -1, 1, 1, -1, -1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1}, {1, -1, 1, -1, 1, -1, -1, 1, 1, 0, 1, -1, 1, -1, -1, 1}, {1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1, 1, 1, -1, -1}, {1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, -1, 0, 1, 1, 1}, {1, 1, -1, 1, -1, -1, -1, 1, 1, 1, -1, 1, -1, 0, -1, 1}, {1, 1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, 0, -1}, {1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, -1, 1, 0}};
tau = {0, 1, 1, 1, 1, 1, 1, 1, 0, -1, -1, -1, -1, -1, -1, -1};
A = Si/Sqrt[15]; Cm = DiagonalMatrix[tau]/4;
Print["A.A == -1: ", A.A == -IdentityMatrix[16]];
R[s_] := Cos[s] IdentityMatrix[16] + Sin[s] A;
e[j_] := UnitVector[16, j + 1];
W[k_] := Module[{w = IdentityMatrix[16]}, w[[1, 1]] = 0; w[[k + 1, k + 1]] = 0; w[[k + 1, 1]] = 1; w[[1, k + 1]] = -1; w];
cross[k_, b_, kick_] := Module[{vB = A.e[b], v8 = A.e[8]}, If[kick, vB = W[k].vB; v8 = W[k].v8]; FullSimplify[TrigReduce[(R[s].vB).Cm.(R[s].v8)]]];
Print["ohne Takt (k=9, B=10): ", cross[9, 10, False]];
res = Table[{k, b, Si[[k + 1, b + 1]], cross[k, b, True]}, {k, 9, 15}, {b, Complement[Range[9, 15], {k}]}];
Print["mit Takt, S_B = +1: ", Union[Select[Flatten[res, 1], #[[3]] == 1 &][[All, 4]]]];
Print["mit Takt, S_B = -1: ", Union[Select[Flatten[res, 1], #[[3]] == -1 &][[All, 4]]]];
Lm = Union[Select[Flatten[res, 1], #[[3]] == -1 &][[All, 4]]][[1]];
Print["S_B = -1: Maximum über s: ", N[MaxValue[Lm, s]], ", Minimum: ", N[MinValue[Lm, s]]];
