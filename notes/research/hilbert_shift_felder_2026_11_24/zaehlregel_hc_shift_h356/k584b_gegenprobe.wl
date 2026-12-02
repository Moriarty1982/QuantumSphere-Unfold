(* k584b / H356: Gegenprobe in Wolfram Language. Summen abgeschnitten (kein NSum in FindRoot). *)
Print["A1: ", Simplify[Sum[2 x^(k + 1), {k, 1, Infinity}, Assumptions -> 0 < x < 1]], "  Loesung: ", Solve[2 x^2/(1 - x) == 1 && 0 < x < 1, x]];
a = (1 + m)/2; b = (1 - m)/2;
Print["A2: Rest = ", Simplify[Sum[a^(k + 1) + b^(k + 1), {k, 1, Infinity}, Assumptions -> 0 <= m < 1] - (4/(1 - m^2) - 3)],
  "  Summe = 1 fuer: ", Solve[4/(1 - m^2) - 3 == 1 && 0 <= m < 1, m]];
Print["A3: Terme bei x = 1/2: ", Table[2 (1/2)^(k + 1), {k, 1, 6}]];
Print["A4: ", Solve[2 q/(1 - q) == 1, q]];
c[k_] := Sqrt[k (k + 2)/3];
km = 400;
gL = g /. FindRoot[Sum[2*2^(-g c[k]), {k, 1, km}] == 1, {g, 186/100}, WorkingPrecision -> 30];
beta = Sqrt[(gL - 1)/(gL + 1)];
Print["gamma_L = ", N[gL, 13], "  beta_sym = ", N[beta, 13]];
p = Table[2*2^(-gL c[k]), {k, 1, km}];
Print["p_1..p_6 = ", N[p[[1 ;; 6]], 8], "  Summe = ", N[Total[p], 15]];
tv[q_] := Total[Abs[p - q]]/2;
ms = {0, beta, 2 beta/(1 + beta^2), 1/Sqrt[3], 1/2, 1/3};
erg = Flatten[Table[Module[{aa = (1 + mv)/2, bb = (1 - mv)/2, qa},
     qa = Table[aa^(k + 1) + bb^(k + 1), {k, 1, km}]; qa = qa/Total[qa];
     {{N[tv[qa], 6], N[mv, 6], "a"},
      {N[tv[Table[(aa bb^(k - 1) + bb aa^(k - 1))/2, {k, 1, km}]], 6], N[mv, 6], "b"},
      {N[tv[Table[aa^(k - 1) bb, {k, 1, km}]], 6], N[mv, 6], "c"},
      {N[tv[Table[bb^(k - 1) aa, {k, 1, km}]], 6], N[mv, 6], "d"}}], {mv, ms}], 1];
erg = Join[erg, Table[{N[tv[Table[(1 - qv) qv^(k - 1), {k, 1, km}]], 6], N[qv, 6], "e"}, {qv, {beta^2, 1/3}}]];
Print["B: sortiert (TV, m bzw. q, Typ): ", SortBy[erg, First][[1 ;; 8]]];
Print["B: kleinste TV = ", Min[erg[[All, 1]]], "  Schwelle 10^-3 erfuellt: ", Min[erg[[All, 1]]] <= 10^-3];
xs = x /. FindRoot[7 x + x^3 == 1, {x, 14/100}, WorkingPrecision -> 30];
gC = -2 Log[2, xs];
Print["C: x = ", N[xs, 12], "  gamma = ", N[gC, 12], "  beta = ", N[Sqrt[(gC - 1)/(gC + 1)], 12]];
Print["D: Tanh[Log[3]/2] = ", FullSimplify[Tanh[Log[3]/2]], "  1/2 + {1,-1} = ", 1/2 + {1, -1}];
