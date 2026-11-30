(* k532b (H308): Gegenprobe in Wolfram Language.
   1. beta-abhaengige Zeilen unabhaengig aus beta: Omega_m = beta^2, m_W = m_Z gamma/Sqrt[1+gamma^2], gamma = (1+beta^2)/(1-beta^2).
   2. chi^2 aller Varianten aus den Vorhersagen (17 Stellen aus k532_out.txt) und den Messwerten; p-Werte (8 FG).
   Vergleich mit k532_out.txt (Schranke 1e-8). *)
bC = 5494056410/10^10; bR = Log[3]/2; mZ = 911880/10^4;
g[b_] := (1 + b^2)/(1 - b^2); mW[b_] := mZ g[b]/Sqrt[1 + g[b]^2];
Print["1. Omega_m: ", N[{bC^2, bR^2}, 13], "  m_W: ", N[{mW[bC], mW[bR]}, 13]];
predC = <|"mW" -> mW[bC], "OmD" -> bC^2, "OmP" -> bC^2, "tauK" -> 1776.9690270830163, "tau102" -> 1777.1341554977207, "R" -> 0.030839398440495144,
   "s12" -> 0.30404559297907352, "s12H9" -> 0.30868390690046621, "s13" -> 0.021796672609080185, "s23" -> 0.49448759868830466, "dH" -> 258.48936280126918, "dA" -> 101.51063719873081|>;
predR = <|"mW" -> mW[bR], "OmD" -> bR^2, "OmP" -> bR^2, "tauK" -> 1776.9690270830163, "tau102" -> 1776.9972601188563, "R" -> 0.030839398440495144,
   "s12" -> 0.30404559297907352, "s12H9" -> 0.30857211249490774, "s13" -> 0.021796672609080185, "s23" -> 0.49448759868830466, "dH" -> 258.48936280126918, "dA" -> 101.51063719873081|>;
rd = 7.537*^-5/2.511*^-3; rs = rd Sqrt[(0.097/7.537)^2 + (0.0205/2.511)^2];
meas = <|"mW" -> {80.3625, Sqrt[0.0077^2 + 0.0018^2]}, "OmD" -> {0.2975, 0.0086}, "OmP" -> {0.315, 0.007}, "tauK" -> {1776.93, 0.09},
   "tau102" -> {1776.93, 0.09}, "R" -> {rd, rs}, "s12" -> {0.3036, 0.0064}, "s12H9" -> {0.3036, 0.0064}, "s13" -> {0.02248, 0.00056},
   "s23" -> {0.470, 0.017}, "dH" -> {212., 34.}, "dA" -> {212., 34.}|>;
z2[pred_, k_] := ((N[pred[k], 20] - meas[k][[1]])/meas[k][[2]])^2;
core = {"mW", "OmD", "tauK", "R", "s12", "s13", "s23", "dH"};
vars = <|"Kernsatz" -> core, "H102 statt Koide" -> (core /. "tauK" -> "tau102"), "Planck statt DESI" -> (core /. "OmD" -> "OmP"),
   "delta 101,5" -> (core /. "dH" -> "dA"), "H9 statt voll" -> (core /. "s12" -> "s12H9")|>;
ref = <|"Kernsatz" -> {9.138413856931, 9.564069918989}, "H102 statt Koide" -> {14.095988429870, 9.934540336248},
   "Planck statt DESI" -> {12.413848885166, 12.911126506508}, "delta 101,5" -> {17.829277558109, 18.254933620167},
   "H9 statt voll" -> {9.764574898669, 10.162784507832}|>;
dev = 0;
Do[With[{c1 = Total[z2[predC, #] & /@ vars[v]], c2 = Total[z2[predR, #] & /@ vars[v]]},
   dev = Max[dev, Abs[c1 - ref[v][[1]]], Abs[c2 - ref[v][[2]]]];
   Print["2. ", v, ": chi^2 Zaehlp. ", NumberForm[c1, 11], " p ", NumberForm[1 - CDF[ChiSquareDistribution[8], c1], 5],
    " | 1/2 ln 3 ", NumberForm[c2, 11], " p ", NumberForm[1 - CDF[ChiSquareDistribution[8], c2], 5], " | Delta ", NumberForm[c2 - c1, 6]]], {v, Keys[vars]}];
Print["   groesste Abweichung zu k532_out.txt: ", ScientificForm[dev, 3]];
