(* H373 / k601, Hauptrechnung in Wolfram Language: eine Konstante c fuer Zaehlung und Wand zu M. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
km = 400; ks = Range[1, km];
area[c_?NumericQ] := Sqrt[(ks (ks + 2) + c)/(3 + c)];
gam[c_?NumericQ] := Module[{a = N[area[c], 30]}, x /. FindRoot[Total[2^(1 - x a)] - 1, {x, 1.9`30}, WorkingPrecision -> 30]];
betaB[g_] := Sqrt[(g - 1)/(g + 1)];
eta[g_] := ArcTanh[1/g];
rho[q2_, p_] := Which[q2 > 0, Tanh[Sqrt[q2] p]/Sqrt[q2], q2 == 0, p, True, Tan[Sqrt[-q2] p]/Sqrt[-q2]];
korr = {0.549074, 0.549784};
(* A *)
g0 = gam[0]; g1 = gam[1];
say["A: gamma(0) (Casimir), beta_B(0)", N[{g0, betaB[g0]}, 12]];
say["A: gamma(1) (glatt), beta_B(1)", N[{g1, betaB[g1]}, 12]];
(* B *)
row[c_] := Module[{g = gam[c]}, N[{c, g, betaB[g], eta[g], rho[c, eta[g]], rho[c, eta[g]] - betaB[g]}, 8]];
say["B: Gitter {c, gamma, beta_B, eta, rho, Delta = rho - beta_B}", Table[row[c], {c, -1, 2, 1/4}]];
delta[c_?NumericQ] := Module[{g = gam[c]}, rho[c, eta[g]] - betaB[g]];
grid = Table[{c, delta[c]}, {c, -1, 2, 1/20}];
sc = Select[Partition[grid, 2, 1], Sign[#[[1, 2]]] != Sign[#[[2, 2]]] &];
say["B: Vorzeichenwechsel von Delta auf dem Gitter (Schrittweite 1/20)", N[sc[[All, All, 1]], 6]];
roots = Table[cs /. FindRoot[delta[cs] == 0, {cs, Mean[N[p[[All, 1]]]]}, WorkingPrecision -> 25], {p, sc}];
say["B: Nullstellen c*", N[roots, 12]];
(* C *)
say["C: gemischte Lesart: beta_B(0), rho(q2 = 0, eta(1)) = eta(1), (1/2) ln 3, Differenz",
  N[{betaB[g0], rho[0, eta[g1]], Log[3]/2, betaB[g0] - rho[0, eta[g1]]}, 12]];
say["C: einheitlich c = 0: rho(0, eta(0)) = eta(0), -ln beta_B(0), beta_B(0)", N[{rho[0, eta[g0]], -Log[betaB[g0]], betaB[g0]}, 12]];
say["C: einheitlich c = 1: rho(1, eta(1)) = 1/gamma(1), beta_B(1)", N[{rho[1, eta[g1]], betaB[g1]}, 12]];
(* D *)
say["D: je c*: {c*, beta_B(c*), im Korridor?, Abstand zu 0, 1/4, 1}",
  Table[Module[{b = betaB[gam[r]]}, N[{r, b, korr[[1]] <= b <= korr[[2]], r, r - 1/4, r - 1}, 10]], {r, roots}]];
