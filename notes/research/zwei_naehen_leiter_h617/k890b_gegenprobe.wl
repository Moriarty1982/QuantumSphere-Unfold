(* H617 (k890) Gegenprobe: gamma_s der Familie g_s(j) = 2^(1-s)(2j+1)^s, Casimir-Flaeche *)
a[n_] := Sqrt[n/2 (n/2 + 1)];
f[s_, g_?NumericQ] := Sum[2^(1 - s) (n + 1)^s Exp[-2 Pi g a[n]], {n, 1, 600}] - 1;
gam[s_] := g /. FindRoot[f[s, g], {g, 0.25}, WorkingPrecision -> 30];
gT = Log[2]/(Pi Sqrt[3]); gM = gam[0]; DM = gM/gT; b = Sqrt[(DM - 1)/(DM + 1)];
Print["gamma_M = ", N[gM, 20], "  gamma_P = ", N[gam[1], 20], "  beta = ", N[b, 20]];
Do[Print["s = ", s, ": gamma_s = ", N[gam[s], 15], "  delta = ", N[Abs[gam[s]/(b/2 (Sqrt[3]/2)^(1 - s)) - 1], 6]], {s, {2, 1/2, -1}}];
