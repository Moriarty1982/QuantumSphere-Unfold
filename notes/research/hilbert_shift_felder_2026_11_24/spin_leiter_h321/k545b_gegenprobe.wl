(* k545b: Gegenprobe zu H321 (k545), Wolfram Language, unabhaengig. *)
S[g_, ks_] := Total[2^(1 - g Sqrt[# (# + 2)/3]) & /@ ks];
cg[ks_] := g /. FindRoot[S[g, ks] == 1, {g, 1.6}, WorkingPrecision -> 30];
bt[g_] := Sqrt[(g - 1)/(g + 1)];
gs = Table[cg[Range[k]], {k, 2, 16}]; bs = bt /@ gs;
Print["L1 gamma_L(2..8): ", N[gs[[1 ;; 7]], 12]];
Print["L1 beta(2..16): ", N[bs, 11]];
d = Differences[Join[{0}, bs]];
Print["L1 Verhaeltnis der Zuwaechse (k = 4..16): ", N[Rest[d]/Most[d], 5][[2 ;;]]];
ginf = cg[Range[400]]; Print["L1 volle Regel: ", N[{ginf, bt[ginf], 2^(-ginf/Sqrt[3]), 2^(1 - ginf)}, 12]];
Print["L1 Gewichte p_1..p_5: ", N[Table[2^(1 - ginf Sqrt[k (k + 2)/3]), {k, 5}], 8]];
Print["L2 erstes k_max mit beta >= 0.549074: ", 1 + First[FirstPosition[bs, _?(# >= 0.549074 &)]], "; k_max mit beta in [0.549126, 0.549388]: ", 1 + Flatten[Position[bs, _?(0.549126 <= # <= 0.549388 &)]]];
Print["L3 Regel nur k = 1,3,7,15,31,63 und nur k = 1,2,4,...,64: ", N[{bt[cg[{1, 3, 7, 15, 31, 63}]], bt[cg[{1, 2, 4, 8, 16, 32, 64}]]}, 9]];
Print["L4 -gamma_L aus beta -> 1/beta: ", N[(1 + bt[ginf]^-2)/(1 - bt[ginf]^-2), 10]];
Print["L5 beta(3) gegen Pi/6, gamma_L(2) gegen Sqrt[5/2], gamma_L(3) gegen 7/4 (relativ): ", N[{(Pi/6)/bs[[2]] - 1, Sqrt[5/2]/gs[[1]] - 1, (7/4)/gs[[2]] - 1}, 4]];
Print["L6 beta(k) - 1/2 ln 3 fuer k = 8..13: ", N[bs[[7 ;; 12]] - Log[3]/2, 4]];
