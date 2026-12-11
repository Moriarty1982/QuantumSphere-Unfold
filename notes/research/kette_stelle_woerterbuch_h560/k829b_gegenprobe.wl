(* k829b — Wolfram-Gegenprobe zu H560; gelaufen ueber den Wolfram-MCP-Auswerter am 11.12.2026 *)
jj = {{1, 0}, {0, -1}}; ii = {{0, 1}, {-1, 0}}; kk = jj . ii;
u = dl/2 jj + es kk + ea ii;
Print["a1 k = ", kk];
Print["a3 u^2 = ", Simplify[u . u]];
d = Cos[th/2] IdentityMatrix[2] + Sin[th/2] ii; dinv = Cos[th/2] IdentityMatrix[2] - Sin[th/2] ii;
ur = FullSimplify[d . u . dinv];
Print["a4 Koeff j,k,i: ", FullSimplify[{(ur[[1, 1]] - ur[[2, 2]])/2, (ur[[1, 2]] + ur[[2, 1]])/2, (ur[[1, 2]] - ur[[2, 1]])/2}]];
Print["a5 theta=Pi: ", Simplify[(ur /. th -> Pi) - (-dl/2 jj - es kk + ea ii)]];
Print["a6 ", {kk . jj . kk == -jj, kk . ii . kk == -ii}];
tau0 = -2 ArcTan[3/Sqrt[2]]; c = tau0/(2 Pi);
f[e_, l_, un_, fq_] := Module[{g = Cosh[2 e], dlv = Sinh[2 e]^2, ww, b = Tanh[e]}, ww = Sqrt[(g^2 + 1)/2];
  (If[fq == 1, g, ww]) (l /. bb -> b) (If[un == 2, 1/Sqrt[dlv/2], 4 ww/dlv]) - tau0];
lens = {Pi, 2 Pi, Log[3]/2, 2 Pi/bb, 4 Pi/bb};
e1 = ArcTanh[54907/100000]; e2 = ArcTanh[54978/100000]; e4 = ArcTanh[2/(4 + c)];
res = Flatten[Table[Module[{f1 = N[f[e1, l, un, fq], 30], f2 = N[f[e2, l, un, fq], 30], lo, hi}, lo = Min[f1, f2]; hi = Max[f1, f2];
   {Ceiling[lo/(2 Pi)] 2 Pi <= hi, N[(hi - lo)/(2 Pi), 3], N[Min[Mod[f[e4, l, un, fq], 2 Pi], 2 Pi - Mod[f[e4, l, un, fq], 2 Pi]], 5]}], {l, lens}, {un, {2, 1}}, {fq, {1, 2}}], 2];
Print["b Treffer: ", Count[res[[All, 1]], True], " Summe Erwartung: ", Total[res[[All, 2]]]];
Print["b Abstaende bei beta4: ", res[[All, 3]]];
