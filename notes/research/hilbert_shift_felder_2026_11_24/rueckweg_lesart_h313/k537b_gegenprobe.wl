(* k537b: Gegenprobe zu k537 (Test H313), Wolfram Language. Fluss t' = 1 + r t^2 von R aus, Tiefe p0 = Log[3]/2. *)
p0 = Log[3]/2; beta = 5494056410/10^10;
fl[r_, s_] := Which[r == 0, s, r > 0, Tan[Sqrt[r] s]/Sqrt[r], True, Tanh[Sqrt[-r] s]/Sqrt[-r]];
exact = Simplify[DSolveValue[{t'[s] == 1 + r t[s]^2, t[0] == 0}, t[s], s]];
ka = Table[{sg, pw, b /. FindRoot[fl[sg b^pw, p0] == b, {b, 55/100}, WorkingPrecision -> 25]}, {sg, {-1, 1}}, {pw, {2, 1}}];
kb = Table[{sg, pw, N[fl[sg (1/3)^(pw/2), p0], 12]}, {sg, {-1, 1}}, {pw, {2, 1}}];
tie[r_, t_] := If[r > 0, ArcTan[Sqrt[r] t]/Sqrt[r], ArcTanh[Sqrt[-r] t]/Sqrt[-r]];
tb = Table[N[{sg x^(pw/2), tie[sg x^(pw/2), beta], tie[sg x^(pw/2), 1]}, 10], {x, {beta^2, 1/3}}, {sg, {-1, 1}}, {pw, {2, 1}}];
dicht = Table[With[{b = fl[sg base^n, p0]}, Boole[549074/10^6 <= b <= 549784/10^6]], {x, {beta^2, 1/3}}, {base, {x, Sqrt[x]}}, {sg, {1, -1}}, {n, 1, 8}];
rz = r /. FindRoot[fl[r, p0] == beta, {r, 2/1000}, WorkingPrecision -> 25];
Print[{"exakt" -> exact, "Ka (sg, Potenz, beta)" -> N[ka, 10], "Kb" -> kb, "Tiefen {B/A, s_M, s_P}" -> tb, "K1 Rand t*" -> N[{1/Sqrt[beta^2], 1/beta}, 10],
  "Treffer Dichte" -> {Total[Flatten[dicht]], Length[Flatten[dicht]]}, "ZP Rueckweg" -> N[rz, 8], "n" -> N[{Log[rz]/Log[beta^2], Log[rz]/Log[1/3]}, 8], "bekannt" -> N[{fl[-1, p0], fl[1, p0]}, 10]}]
