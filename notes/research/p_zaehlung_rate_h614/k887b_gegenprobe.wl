(* H614 k887b: Gegenprobe P-Zählung, Wolfram Language (MCP-Kernel) *)
js = Range[1, 3999]/2;
f[w_, g_?NumericQ] := Total[w /@ js * Exp[-2 Pi g Sqrt[js (js + 1)]]] - 1;
gT = Log[2]/(Pi Sqrt[3]);
gM = g /. FindRoot[f[2 &, g], {g, 0.2}, WorkingPrecision -> 30];
gP = g /. FindRoot[f[(2 # + 1) &, g], {g, 0.2}, WorkingPrecision -> 30];
Print["gamma_T = ", N[gT, 15], "  gamma_M = ", N[gM, 15], "  gamma_P = ", N[gP, 15]];
d[r_] := Module[{e = ArcCosh[r]/2}, {e, Tanh[e], Tanh[e]/2}];
Print["M/T: ", N[d[gM/gT], 12]];
Print["P/T: ", N[d[gP/gT], 12]];
Print["P/M: ", N[d[gP/gM], 12]];
