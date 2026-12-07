(* k757b (H525): Gegenprobe; ausgefuehrt ueber den Wolfram-MCP-Evaluator, 07.12.2026 *)
M = {{0, -I, 0}, {I, 0, 0}, {0, 0, 0}}; Cm = DiagonalMatrix[{1, -1, 0}]/4;
u0 = {2, -1 + I, 0}/Sqrt[6];
ex = Module[{Hm = M + Cm/(1/2)^3, ud, udd, J, Jd, Jdd},
  ud = -I Hm . u0; udd = -I ((-3 Cm/(1/2)^4) . u0 + Hm . ud);
  J = Re[Conjugate[u0] . Cm . u0]; Jd = 2 Re[Conjugate[u0] . Cm . ud]; Jdd = 2 Re[Conjugate[ud] . Cm . ud + Conjugate[u0] . Cm . udd];
  Simplify[{J, Jd, Jdd, (Jd/J - 2)/3, (Jdd/J - (Jd/J)^2 + 4)/3, Re[Conjugate[u0] . M . u0], Re[Conjugate[u0] . (8 Cm) . u0]}]];
sol = NDSolveValue[{I u'[t] == (M + Cm/t^3) . u[t], u[1/2] == u0}, u, {t, 1/2, 12/10}, WorkingPrecision -> 30, PrecisionGoal -> 20, AccuracyGoal -> 20];
obs[t_?NumericQ] := Module[{u = sol[t], Hm = M + Cm/t^3, ud, udd, J, Jd, Jdd, H, Hd},
  ud = -I Hm . u; udd = -I ((-3 Cm/t^4) . u + Hm . ud);
  J = Re[Conjugate[u] . Cm . u]; Jd = 2 Re[Conjugate[u] . Cm . ud]; Jdd = 2 Re[Conjugate[ud] . Cm . ud + Conjugate[u] . Cm . udd];
  H = (Jd/J - 1/t)/3; Hd = (Jdd/J - (Jd/J)^2 + 1/t^2)/3; {H, -2 Hd/(3 H^2)}];
om[t_?NumericQ] := obs[t][[2]]; hh[t_?NumericQ] := obs[t][[1]];
c3 = 3 Sqrt[3]/2; mu = 7500907/10^7;
t1 = t /. FindRoot[c3 om[t] == mu, {t, 502/1000, 504/1000}, WorkingPrecision -> 20];
t2 = t /. FindRoot[c3 om[t] Sqrt[1 - om[t]] == mu, {t, 503/1000, 5045/10000}, WorkingPrecision -> 20];
t3 = t /. FindRoot[c3 om[t] Sqrt[1 - om[t]] == mu, {t, 509/1000, 5099/10000}, WorkingPrecision -> 20];
ta = t /. FindRoot[om[t] == 2/3, {t, 506/1000, 508/1000}, WorkingPrecision -> 20];
tw = t /. FindRoot[om[t] == 1, {t, 510/1000, 512/1000}, WorkingPrecision -> 20];
th = t /. FindRoot[hh[t] == 0, {t, 88/100, 89/100}, WorkingPrecision -> 20];
Print[{ex, N[{t1, t2, t3, ta, tw, th}, 10]}]
