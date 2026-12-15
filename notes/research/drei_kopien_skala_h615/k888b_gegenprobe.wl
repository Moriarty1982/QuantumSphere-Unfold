(* H615 k888b: Gegenprobe D_w, beta, t *)
a[j_] := Sqrt[j (j + 1)]; rr[n_] := 2^(-a[n/2]/a[1/2]);
f[w_, x_?NumericQ] := Sum[w rr[n]^x, {n, 1, 400}] - 1;
dw = Table[x /. FindRoot[f[w, x], {x, 2}, WorkingPrecision -> 30], {w, 1, 5}];
g[x_?NumericQ] := Sum[(n + 1) rr[n]^x, {n, 1, 400}] - 1;
dp = x /. FindRoot[g[x], {x, 2}, WorkingPrecision -> 30];
d3 = dw[[3]];
Print["D_w = ", N[dw, 15]]; Print["D_P = ", N[dp, 15]];
Print["beta = ", N[Sqrt[(d3 - 1)/(d3 + 1)], 15]];
Print["t/M = ", N[Tanh[ArcCosh[d3/dw[[2]]]/2], 15], "  t/P = ", N[Tanh[ArcCosh[d3/dp]/2], 15]];
Print["Identitaet tanh(arcosh(q)/2) - Sqrt[(q-1)/(q+1)] = ", FullSimplify[Tanh[ArcCosh[q]/2] - Sqrt[(q - 1)/(q + 1)], q > 1]];
