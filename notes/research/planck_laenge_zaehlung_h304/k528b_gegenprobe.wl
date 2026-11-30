(* k528b: unabhängige Gegenprobe zu k528 (H304) in Wolfram Language.
   1. gamma_min exakt, gamma_BI per FindRoot (Spins bis j = 2000), gamma_L, beta_sym.
   2. ln N_M(x) asymptotisch aus dem dominanten Pol der Laplace-Transformierten
      Nhat(s) = 1/(s (1 - Sum 2 Exp[-s a_j])): ln N_M ~ s0 x + ln(1/(s0 F'(s0))), F(s) = Sum 2 a_j Exp[-s a_j].
   3. Exponent e der Lesart L1 aus dieser Asymptotik bei x = 34, 50, 100, 150 (Vergleich mit Python-Gitter).
   4. Exponenten symbolisch: L1 +1/2, L2 -1/2; thm:planck-photon -3/2 zum Vergleich. *)
a[j_] := Sqrt[j (j + 1)];
gmin = Log[2]/(Pi Sqrt[3]);
f[g_?NumericQ] := Sum[2 Exp[-2 Pi g a[k/2]], {k, 1, 4000}] - 1;
gbi = g /. FindRoot[f[g] == 0, {g, 0.2375}, WorkingPrecision -> 30];
gL = gbi/gmin; beta = Sqrt[(gL - 1)/(gL + 1)];
Print["gamma_min = ", N[gmin, 12], ", gamma_BI = ", N[gbi, 12], ", gamma_L = ", N[gL, 12], ", beta_sym = ", N[beta, 10]];
s0 = 2 Pi gbi;
Fp = Sum[2 a[k/2] Exp[-s0 a[k/2]], {k, 1, 4000}];
c0 = Log[1/(s0 Fp)];
Print["Asymptotik: ln N_M ~ ", N[s0, 10], " x + ", N[c0, 8]];
ah = a[1/2];
lnNT[x_] := Log[2^(Floor[x/ah] + 1) - 1];
Do[Module[{lm = s0 x + c0, lt = lnNT[x]},
   Print["x = ", x, ": ln N_M (Asympt.) = ", N[lm, 7], ", ln N_T = ", N[lt, 7], ", e(L1) = ", N[Log[lm/lt]/(2 Log[gL]), 5]]],
  {x, {34, 50, 100, 150}}];
Print["Verhältnis der Steigungen s0/(2 Pi gamma_min) - gamma_L = ", N[s0/(2 Pi gmin) - gL, 5]];
Print["L1: l_T/l_M = gamma_L^(1/2) = ", N[Sqrt[gL], 8], ";  L2: l_T/l_M = gamma_L^(-1/2) = ", N[1/Sqrt[gL], 8], ";  thm:planck-photon gamma_L^(-3/2) = ", N[gL^(-3/2), 8]];
