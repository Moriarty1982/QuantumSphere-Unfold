(* k907b (H632): Gegenprobe in Wolfram Language, ausgefuehrt ueber den Wolfram-Evaluator (MCP).  Eigene Implementierung von
   gamma_L, gamma_M, ratios_k224, Wurzelsuche (H102), m_W, z-Werten und chi2; Eingaben (Messwerte, beta) wie in der Vorab-Notiz/k527. *)
Block[{$MaxExtraPrecision = 200}, Module[{wp = 50, me, mmu, mZ, bz, bw, bs, gL, gM, ratios, mtau, mW, rows, zW, zT, zO, zS, s13, out = {}, add, chi, sets, a, rule, best, all, frac, names},
 me = 51099895`50/10^8; me = SetPrecision[51099895/10^8, wp]; mmu = SetPrecision[1056583755/10^7, wp]; mZ = SetPrecision[911880/10^4, wp];
 bz = SetPrecision[5494056410/10^10, wp]; bw = N[Log[3]/2, wp]; bs = SetPrecision[5494175091/10^10, wp]; s13 = SetPrecision[2248/10^5, wp];
 gL[b_] := (1 + b^2)/(1 - b^2); gM[b_] := gL[b] Log[2]/(Pi Sqrt[3]);
 ratios[r_?NumericQ, th_] := Module[{m}, m = (1 + 2 Sqrt[r] Cos[th + 2 Pi Range[0, 2]/3])^2; m = Sort[N[m, wp]]; m/m[[2]]];
 f[r_?NumericQ, th_] := First[ratios[r, th]] - me/mmu;
 mtau[b_] := Module[{th, r2}, th = N[(Pi/4 - gM[b]/2)/3, wp]; r2 = r /. FindRoot[f[r, th], {r, 45/100, 55/100}, Method -> "Brent", WorkingPrecision -> 40, PrecisionGoal -> 30, AccuracyGoal -> 30, MaxIterations -> 300]; ratios[r2, th][[3]] mmu];
 mW[b_] := mZ gL[b]/Sqrt[1 + gL[b]^2];
 zW[b_] := (mW[b] - 803625/10^4)/Sqrt[(77/10^4)^2 + (18/10^4)^2];
 zT[b_] := (mtau[b] - 177693/100)/(9/100);
 zO[b_] := (b^2 - 2975/10^4)/(86/10^4);
 zS[b_] := (b^2/(1 - s13) - 3036/10^4)/(64/10^4);
 add[n_, v_] := AppendTo[out, n <> " = " <> ToString[NumberForm[N[v, 20], {25, 12}, ExponentFunction -> (Null &)]]];
 Do[With[{n = p[[1]], b = p[[2]]}, add["mW_" <> n, mW[b]]; add["mtau_" <> n, mtau[b]]; add["z_mW_" <> n, zW[b]]; add["z_mtau_" <> n, zT[b]]], {p, {{"Z", bz}, {"W", bw}, {"S", bs}}}];
 a = <|"E_Z" -> {bz, bz}, "E_W" -> {bw, bw}, "S" -> {bz, bw}, "Sbar" -> {bw, bz}|>;
 KeyValueMap[add["chi2a_" <> #1, zW[#2[[1]]]^2 + zT[#2[[2]]]^2] &, a];
 add["diff_a", Min[zW[bz]^2 + zT[bz]^2, zW[bw]^2 + zT[bw]^2] - (zW[bz]^2 + zT[bw]^2)];
 add["val_Om_Z", bz^2]; add["val_Om_W", bw^2]; add["val_s12_Z", bz^2/(1 - s13)]; add["val_s12_W", bw^2/(1 - s13)];
 add["z_Om_Z", zO[bz]]; add["z_Om_W", zO[bw]]; add["z_s12_Z", zS[bz]]; add["z_s12_W", zS[bw]];
 (* Zeilen 1 mW, 2 mtau, 3 Om, 4 s12 *)
 rows = Table[With[{b = w}, {zW[b]^2, zT[b]^2, zO[b]^2, zS[b]^2}], {w, {bz, bw}}];
 chi[set_] := Total[Table[rows[[If[MemberQ[set, i], 2, 1], i]], {i, 4}]];
 add["chi2b_P_E_Z", chi[{}]]; add["chi2b_P_E_W", chi[{1, 2, 3, 4}]]; add["chi2b_P_R1", chi[{2}]]; add["chi2b_P_R2", chi[{2, 4}]]; add["chi2b_P_R3", chi[{}]]; add["chi2b_P_R3s", chi[{1, 2}]];
 all = Subsets[{1, 2, 3, 4}]; best = Min[chi[{2}], chi[{2, 4}], chi[{}]];
 add["anteil_c_P", Count[all, s_ /; chi[s] <= best (1 + 10^-12)]/16];
 add["dmW_MeV", 1000 (mW[bz] - mW[bw])]; add["dmtau_MeV", mtau[bz] - mtau[bw]];
 add["beta_req_mW", b /. FindRoot[mW[b] == 803625/10^4, {b, 549/1000}, WorkingPrecision -> 40]];
 add["beta_req_mtau", Module[{lo = SetPrecision[5485/10^4, 40], hi = SetPrecision[5500/10^4, 40], mid, flo}, flo = mtau[lo] - 177693/100; Do[mid = (lo + hi)/2; If[Sign[mtau[mid] - 177693/100] == Sign[flo], lo = mid, hi = mid], {50}]; (lo + hi)/2]];
 add["mW_half", mW[1/2]]; add["mW_eta", mW[ArcTanh[bz]]];
 StringRiffle[out, "\n"]]]
