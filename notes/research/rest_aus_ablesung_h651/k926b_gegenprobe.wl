(* k926b (H651): unabhaengige Gegenprobe in Wolfram Language: K0, alle 200 Werte aus b, rho1*, rho2*, die 12 Werte aus d. *)
wp = 30;
out[name_, v_] := Print[name <> " = " <> ToString[DecimalForm[N[v, 22], 22]]];
bis[g_, lo_, hi_] := x /. FindRoot[g[x] == 0, {x, lo, hi}, Method -> "Brent", WorkingPrecision -> wp, AccuracyGoal -> 24, PrecisionGoal -> 24, MaxIterations -> 200];
mean["mi", a_, b_] := Min[a, b]; mean["pi", a_, b_] := Max[a, b]; mean["0", a_, b_] := Sqrt[a b];
mean["m1", a_, b_] := 2 a b/(a + b); mean["1", a_, b_] := (a + b)/2; mean["2", a_, b_] := Sqrt[(a^2 + b^2)/2];
zsum[cs_, g_?NumericQ] := Total[2^(1 - g cs)] - 1;
tsum[ms_, e_?NumericQ] := Total[2 Exp[-2 e ms]] - 1;
dz = Association[]; dt = Association[];
Do[Module[{ms, cs, g},
   ms = N[Table[mean[r, k, k + 2], {k, 1, 500}], 40];
   cs = ms/N[mean[r, 1, 3], 40];
   g = bis[zsum[cs, #] &, 105/100, 8];
   dz[r] = Tanh[ArcCosh[g]/2];
   dt[r] = bis[tsum[ms, #] &, 15/100, 5]], {r, {"mi", "m1", "0", "1", "2", "pi"}}];
betaSym = dz["0"]; halb = Log[3]/2;
out["beta_sym", betaSym]; out["halfln3_kette", dt["mi"]];
Do[out["D_Z_" <> r, dz[r]]; out["D_T_" <> r, dt[r]], {r, {"mi", "m1", "0", "1", "2", "pi"}}];
(* c *)
gW = Cosh[2 ArcTanh[Log[3]/2]];
c3 = N[Table[Sqrt[k (k + 2)/3], {k, 1, 500}], 40];
w = N[2 2^(-N[gW, 40] c3), 40]; ks = Range[500];
rsum[r_?NumericQ] := Total[w r^ks] - 1;
rho1 = bis[rsum, 9/10, 11/10];
rho2 = Exp[2 (betaSym - halb)];
out["RHO1", rho1]; out["RHO2", rho2];
(* b *)
ex = {"k" -> (# &), "k1" -> (# + 1 &), "k2" -> (# + 2 &), "w" -> (Sqrt[# (# + 2)] &), "w3" -> (Sqrt[# (# + 2)/3] &)};
qsum[es_, n_, p_, q_?NumericQ] := n Total[Exp[p es Log[q]]] - 1;
qs = Association[];
Do[Module[{es = N[Table[(en /. ex)[k], {k, 1, 600}], 40]},
   qs[{n, pp[[1]], en}] = bis[qsum[es, n, pp[[2]], #] &, 1/1000, 85/100]],
  {n, {1, 2}}, {pp, {{"12", 1/2}, {"1", 1}}}, {en, {"k", "k1", "k2", "w", "w3"}}];
qf = {1/(1 + #^2) &, #^2/(1 + #^2) &, 4 #^2/(1 + #^2)^2 &, ((1 - #^2)/(1 + #^2))^2 &, (1 + #)^2/(2 (1 + #^2)) &,
   (1 - #)^2/(2 (1 + #^2)) &, 1 - #^2 &, #^2 &, Sech[#]^2 &, Tanh[#]^2 &};
res = Reap[Do[Module[{f = qf[[i]], q = qs[key], a0, a1, beta},
      a0 = f[0]; a1 = f[1];
      If[N[Min[a0, a1], wp] < q < N[Max[a0, a1], wp],
       beta = x /. FindRoot[f[x] == q, {x, 0, 1}, Method -> "Brent", WorkingPrecision -> wp, AccuracyGoal -> 24, PrecisionGoal -> 24, MaxIterations -> 200];
       Sow[{"B_Q" <> ToString[i] <> "_N" <> ToString[key[[1]]] <> "_p" <> key[[2]] <> "_" <> key[[3]], beta}]]],
     {i, 10}, {key, Keys[qs]}]][[2, 1]];
Print["ANZAHL_LOESUNGEN = ", Length[res]];
Print["ANZAHL_FENSTER = ", Count[res, {_, b_} /; 549074/10^6 <= b <= 549784/10^6]];
Print["STRENG_SYM = ", Select[res, Abs[#[[2]] - betaSym] <= 2 10^-5 &][[All, 1]]];
Print["STRENG_LN3 = ", Select[res, Abs[#[[2]] - halb] <= 2 10^-5 &][[All, 1]]];
(* kompakte Ausgabe: gleiche Werte zusammengefasst *)
grp = GroupBy[res, ToString[DecimalForm[N[#[[2]], 22], 22]] &, #[[All, 1]] &];
KeyValueMap[Print[#1, " : ", StringRiffle[StringDrop[#2, 2], " "]] &, grp];
