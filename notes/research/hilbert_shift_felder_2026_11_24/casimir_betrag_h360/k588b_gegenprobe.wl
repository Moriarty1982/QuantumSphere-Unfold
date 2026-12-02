(* k588b / H360: Gegenprobe in Wolfram Language (Summen bis k = 600). *)
Print["A1: ", Simplify[(j + 1/2)^2 - 1/4 - j (j + 1)]];
Print["A2: ", FullSimplify[{Sqrt[j (j + 1)] Sinh[ArcTanh[1/(2 j + 1)]] - 1/2, Sqrt[j (j + 1)] Cosh[ArcTanh[1/(2 j + 1)]] - (j + 1/2)}, j > 0]];
Print["A2: ", FullSimplify[ArcTanh[1/(k + 1)] - Log[(k + 2)/k]/2, k > 0], "  A3: ", FullSimplify[ArcTanh[1/2] - Log[3]/2]];
jm = {{1, 0}, {0, -1}}; g = (1/2) IdentityMatrix[2] + (j + 1/2) jm; gb = MatrixExp[p jm] . g;
Print["A4: ", FullSimplify[((gb[[1, 1]] - gb[[2, 2]])/2)^2 - ((gb[[1, 1]] + gb[[2, 2]])/2)^2 - j (j + 1)]];
bet[ar_] := Module[{gg}, gg = g0 /. FindRoot[Sum[2*2^(-g0 ar[k]), {k, 1, 600}] == 1, {g0, 18/10}, WorkingPrecision -> 30]; {N[gg, 10], N[Sqrt[(gg - 1)/(gg + 1)], 10]}];
Print["B1: ", bet[(2 # + 1)/3 &], "  B2: ", bet[# &], "  B3: ", bet[Sqrt[# (# + 2)/3] &], "  B4: ", bet[Sqrt[(2 # + 1)/3] &], "  glatt: ", bet[(# + 1)/2 &]];
p0 = Log[3]/2; Print["B5: Summe bei gamma = 40: ", N[Sum[2*2^(-40 ((k + 1)/2)/Cosh[k p0] Cosh[p0]), {k, 1, 600}], 6], "  bei gamma = 400: ", N[Sum[2*2^(-400 ((k + 1)/2)/Cosh[k p0] Cosh[p0]), {k, 1, 600}], 6]];
gL = g0 /. FindRoot[Sum[2*2^(-g0 Sqrt[k (k + 2)/3]), {k, 1, 600}] == 1, {g0, 18/10}, WorkingPrecision -> 30];
pk = Table[2*2^(-gL Sqrt[k (k + 2)/3]), {k, 1, 600}]; et = Table[Log[(k + 2)/k]/2, {k, 1, 600}];
aa = Table[(k + 1)/2, {k, 1, 600}]; ff = Table[Sqrt[k (k + 2)]/2, {k, 1, 600}];
Print["C: eps = ", N[ArcTanh[Sqrt[(gL - 1)/(gL + 1)]], 10], "  (i)-(vi): ", N[{pk . et, ArcTanh[pk . Tanh[et]], ArcCosh[(pk . aa)/(pk . ff)], ArcCosh[pk . (aa/ff)], pk . (Range[600] et), et[[1]] + pk . et}, 10]];
