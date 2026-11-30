(* k526b: Wolfram-Gegenprobe der Einzelanpassungen aus k526 Teil 2 (Erkundung; keine Registeränderung). *)
gl[b_] := (1 + b^2)/(1 - b^2);
bW = b /. FindRoot[91.188 gl[b]/Sqrt[1 + gl[b]^2] == 80.3625, {b, 0.549}, WorkingPrecision -> 20];
sW = 0.0077/Abs[D[91.188 gl[b]/Sqrt[1 + gl[b]^2], b] /. b -> bW];
Print["W1 beta aus m_W allein: ", bW, " +- ", sW];
Print["W2 beta aus Omega_m allein: ", Sqrt[0.2975], " +- ", 0.0086/(2 Sqrt[0.2975])];
rat[t_?NumericQ, r2_?NumericQ] := Module[{s = Sort[Table[(1 + 2 Sqrt[r2] Cos[t + 2 Pi k/3])^2, {k, 0, 2}]]}, s/s[[2]]];
rat1[t_?NumericQ, r2_?NumericQ] := rat[t, r2][[1]];
me = 0.51099895; mmu = 105.6583755;
mt[K_?NumericQ] := Module[{r2 = (3 K - 1)/2, th}, th = tt /. FindRoot[rat1[tt, r2] == me/mmu, {tt, 0.222}]; rat[th, r2][[3]] mmu];
KK = K /. FindRoot[mt[K] - 1776.93, {K, 0.666660, 0.666667}];
dK = (mt[KK + 10^-7] - mt[KK - 10^-7])/(2 10^-7);
Print["W3 K aus m_tau (Koide) allein: ", NumberForm[KK, 10], " +- ", 0.09/Abs[dK], "; m_tau(2/3) = ", NumberForm[mt[2/3.], 10]];
