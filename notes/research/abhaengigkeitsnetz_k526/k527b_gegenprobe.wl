(* k527b: Wolfram-Gegenprobe zu k527 (beta aus m_tau über H102, Planck, JUNO-Lesart H9). *)
gl[b_] := (1 + b^2)/(1 - b^2); gM[b_] := gl[b] Log[2]/(Pi Sqrt[3]);
rat[t_?NumericQ, r2_?NumericQ] := Module[{s = Sort[Table[(1 + 2 Sqrt[r2] Cos[t + 2 Pi k/3])^2, {k, 0, 2}]]}, s/s[[2]]];
rat1[t_?NumericQ, r2_?NumericQ] := rat[t, r2][[1]];
me = 0.51099895; mmu = 105.6583755;
mt102[b_?NumericQ] := Module[{t3 = (Pi/4 - gM[b]/2)/3, r}, r = r2 /. FindRoot[rat1[t3, r2] == me/mmu, {r2, 0.5, 0.45, 0.55}]; rat[t3, r][[3]] mmu];
bt = b /. FindRoot[mt102[b] - 1776.93, {b, 0.5492, 0.5494}];
d = (mt102[bt + 10^-7] - mt102[bt - 10^-7])/(2 10^-7);
Print["W4 beta aus m_tau (H102) allein: ", NumberForm[bt, 10], " +- ", 0.09/Abs[d]];
Print["W5 Planck: ", Sqrt[0.315], " +- ", 0.007/(2 Sqrt[0.315]), ";  JUNO (H9): ", Sqrt[0.3036 (1 - 0.02248)], " +- ", 0.0064 Sqrt[1 - 0.02248]/(2 Sqrt[0.3036])];
