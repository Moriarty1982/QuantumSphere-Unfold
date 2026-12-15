(* H610 (k883) Wolfram-Gegenprobe, ausgefuehrt 15.12.2026 ueber WolframLanguageEvaluator (MCP). Ausgabe von Hand in k883b_out.txt. *)
dK = Log[4]/Log[3];
a[j_] := Sqrt[j (j + 1)];
moran[gf_, e_] := Module[{ae = Table[N[a[n/2]^e, 30], {n, 1, 600}], gg = Table[gf[n/2], {n, 1, 600}], x}, x /. FindRoot[Total[gg 2^(-ae/ae[[1]] x)] - 1, {x, 1.8}, WorkingPrecision -> 25]];
s[w_, d_] := Total[Table[w N[2^(-a[n/2]/a[1/2] d), 30], {n, 1, 600}]];
DM = moran[2 &, 1]; D3 = moran[3 &, 1]; DP = moran[(2 # + 1) &, dK]; DE = moran[2 &, dK];
{{"W1", FullSimplify[dK Log[2, 3]], FullSimplify[Log[2]/dK - Log[3]/2]},
 {"W2", N[DM, 12], N[D3, 12], N[D3 - (1 + dK), 8]},
 {"W3", N[s[2, 1 + dK], 10], N[s[3, 1 + dK], 10]},
 {"W4", N[DP, 12], N[Sqrt[(DP - 1)/(DP + 1)], 12], N[DE, 12]}}
