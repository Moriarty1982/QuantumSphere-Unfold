(* k933b (H658): Wolfram-Gegenprobe, Lauf mit NDSolve statt RK4, Nullstellen mit FindRoot *)
mz = 91.1879; s2 = 0.23122; as = 0.1177; ainv = 127.930;
a = 1/ainv; aY = a/(1 - s2); a2 = a/s2;
inv0 = {1/(5/3 aY), 1/a2, 1/as};
b1 = {41/10, -19/6, -7}; b2 = {{199/50, 27/10, 44/5}, {9/10, 35/6, 12}, {11/10, 9/2, -26}};
sol[lp_] := NDSolveValue[{Table[y[i]'[t] == -b1[[i]]/(2 Pi) - If[lp == 2, Sum[b2[[i, j]]/y[j][t], {j, 3}]/(8 Pi^2), 0], {i, 3}],
     Table[y[i][0] == inv0[[i]], {i, 3}]}, {y[1], y[2], y[3]}, {t, -3, 40}, PrecisionGoal -> 12, AccuracyGoal -> 12];
rat[f_, t_] := With[{i1 = f[[1]][t], i2 = f[[2]][t], i3 = f[[3]][t]}, {(5/3 i1 + i2)/i2, i2/i3, (5/3 i1 + i2)/i3}];
out = {};
r0 = {1/s2, as/a2, as ainv};
AppendTo[out, "b_r1 = " <> ToString[NumberForm[r0[[1]], {8, 5}]]];
AppendTo[out, "b_r2 = " <> ToString[NumberForm[r0[[2]], {8, 5}]]];
AppendTo[out, "b_r3 = " <> ToString[NumberForm[r0[[3]], {8, 5}]]];
Do[With[{f = sol[lp]},
   Do[With[{tt = t /. FindRoot[rat[f, t][[w[[1]]]] == w[[2]], {t, w[[3]]}]},
     AppendTo[out, "b_" <> w[[4]] <> "_" <> ToString[lp] <> "schleife_ln = " <> ToString[NumberForm[tt, {8, 4}]]]],
    {w, {{1, 4, 3.5, "mu1"}, {2, 4, -1., "mu2"}, {3, 16, -0.4, "mu3"}}}]], {lp, 1, 2}];
AppendTo[out, "b_mW = " <> ToString[NumberForm[mz Sqrt[3]/2, {8, 4}]]];
AppendTo[out, "b_mW_sigma = " <> ToString[NumberForm[(mz Sqrt[3]/2 - 80.3625)/0.0077, {6, 1}]]];
be = 0.5494056; gl = (1 + be^2)/(1 - be^2);
AppendTo[out, "b_sin2_gammaL = " <> ToString[NumberForm[1/(1 + gl^2), {8, 6}]]];
lg = Log[{1/ainv, a2, as}] - 2 Log[{2, 4, 8}];
AppendTo[out, "b_rest_d2 = " <> ToString[NumberForm[Max[Abs[lg - Mean[lg]]], {6, 4}]]];
StringRiffle[out, "\n"]
