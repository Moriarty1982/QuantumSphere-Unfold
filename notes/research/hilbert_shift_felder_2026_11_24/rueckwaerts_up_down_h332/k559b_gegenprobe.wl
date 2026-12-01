(* k559b: Gegenprobe zu k559 und k559c (Erkundung H332), Wolfram Language; Kennzahlen exakt aus den Massen (als Brueche), eigene Formeln *)
data = {{"Up PDG", {216/100000, 12730/10000, 1724/10}}, {"Down PDG", {470/100000, 935/10000, 4183/1000}},
   {"Up MZ", {704/100000000, 356/100000, 967/1000}}, {"Down MZ", {154/10000000, 306/1000000, 1630/100000}},
   {"Leptonen", {51099895/100000000000, 1056583755/10000000000, 177686/100000}}};
kz[m_, s1_] := Module[{w = Sqrt[Sort[m]] {s1, 1, 1}, ss, kk, r, c},
   ss = Total[w]; kk = Total[w^2]/ss^2; r = Sqrt[1/(6 (kk - 1/3))]; c = ss/(3 r);
   {kk, r, 2 r^2, ArcCos[w[[3]]/c - r]}];
Print["=== Teil A: {K, r, T, delta} ==="];
Do[Print["  ", d[[1]], ", kleinste Wurzel ", If[s == 1, "+", "-"], ": ", InputForm[N[kz[d[[2]], s], 7]]], {d, data}, {s, {1, -1}}];
(* Probe: die drei Wurzeln aus (r, delta) zurueckrechnen *)
Print["Probe Down MZ: Wurzeln aus r + cos(delta + 2 pi k/3), normiert auf die groesste, gegen sqrt(m): ",
  Module[{v = kz[data[[4, 2]], 1], a, w}, a = Sort[N[Table[v[[2]] + Cos[v[[4]] + 2 Pi k/3], {k, 0, 2}], 20]]; w = Sqrt[Sort[data[[4, 2]]]];   (* N vor Sort *)
   InputForm[N[{a/a[[3]], w/w[[3]]}, 7]]]];
Print["=== Teil B: Groessen der Lesart ++ bei M_Z ==="];
u = kz[data[[3, 2]], 1]; dd = kz[data[[4, 2]], 1];
Print["  K_Up*K_Down = ", InputForm[N[u[[1]] dd[[1]], 6]], "; (K-1/3)-Verhaeltnis = ", InputForm[N[(u[[1]] - 1/3)/(dd[[1]] - 1/3), 6]],
  "; (K-2/3)-Summe = ", InputForm[N[u[[1]] + dd[[1]] - 4/3, 6]], "; T_Up/T_Down = ", InputForm[N[u[[3]]/dd[[3]], 6]],
  "; T_Up+T_Down = ", InputForm[N[u[[3]] + dd[[3]], 6]], "; r_Up/r_Down = ", InputForm[N[u[[2]]/dd[[2]], 6]], "; r_Up = ", InputForm[N[u[[2]], 6]],
  "; delta_Up/delta_Down = ", InputForm[N[u[[4]]/dd[[4]], 6]]];
Print["=== k559c (1): exakt aus T_Up = 3/5, T_Down = 4/5 ==="];
kk[t_] := 1/3 + 1/(3 t);
Print["  K = ", {kk[3/5], kk[4/5]}, "; Produkt ", kk[3/5] kk[4/5], "; (K-1/3)-Verhaeltnis ", (kk[3/5] - 1/3)/(kk[4/5] - 1/3), "; (K-2/3)-Summe ", kk[3/5] + kk[4/5] - 4/3,
  "; r-Verhaeltnis ", InputForm[Sqrt[(3/5)/(4/5)]], "; r_Up ", InputForm[Sqrt[3/10]], " = ", InputForm[N[Sqrt[3/10], 6]]];
