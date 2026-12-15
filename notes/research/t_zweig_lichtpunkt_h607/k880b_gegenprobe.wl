(* H607 (k880b): Wolfram-Gegenprobe zu k880_test_h607.py. Ausgefuehrt ueber den Wolfram-MCP (WolframLanguageEvaluator), 15.12.2026. *)
bs = {0.5494056`20, Log[3]/2, 0.549417509080936`20};
w1 = {Simplify[(1 + t)/(1 - t) == Exp[2 ArcTanh[t]], 0 < t < 1], FullSimplify[ArcTanh[1/2] == Log[3]/2], Solve[t - 1 == 0, t]};
w2 = Table[{N[b, 12], N[ArcSin[1/(2 b)]/Degree, 12], N[ArcSin[b/2]/Degree, 12]}, {b, bs}];
w3 = Solve[1/(2 t) == Sqrt[1 - t^2/4] && t > 0, t];
w4 = With[{lam = 1/4}, ArcSin[1/(4 lam)]/Degree];
cp[lam_, th_] := (x^2 + 1)^2 - 16 lam^2 Sin[th]^2;
w5 = Table[x /. NSolve[cp[b/2, ArcSin[1/(2 b)]] == 0, x], {b, {0.5494056, N[Log[3]/2]}}];
Print[{w1, w2, w3, w4, w5}];
