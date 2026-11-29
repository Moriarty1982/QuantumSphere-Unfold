(* k509b: unabhaengige Gegenprobe zu k509 (H292) in Wolfram Language. Eigene Formeln, exakt wo moeglich. *)
x = 0.0395773; beta = 0.5494056410; gam = 1.8646997646;
w3[k_] := 2 Pi k/3;
amp[kap_, dl_] := Table[Cos[kap] + Cos[dl + w3[k]], {k, 0, 2}];
koide[a_] := Total[a^2]/Total[a]^2;
(* Auslese: phi und K aus drei Wurzeln *)
aus[a_, d0_] := Module[{bc = (2/3) Sum[a[[k + 1]] Exp[-I w3[k]], {k, 0, 2}]}, {d0 - Arg[bc], koide[a]}];
(* M1: Feldmittel; gew = Gewichte (bei M2 Amplituden), eps = Kernabweichungen, kappa = Pi/4 - eps *)
m1[eps_, gew_, m_, d0_] := aus[Sum[gew[[j]] amp[Pi/4 - eps[[j]], d0 - m eps[[j]]], {j, Length[eps]}], d0];
m3[eps_, gew_, m_, d0_, sg_] := aus[sg Sqrt[Sum[gew[[j]] amp[Pi/4 - eps[[j]], d0 - m eps[[j]]]^2, {j, Length[eps]}]], d0];
sgIm = Sign[amp[Pi/4, Pi/12 - x]];

Print["T1 symbolisch: Im[<e^{i m eps}>] fuer zwei Punkte +-s je 1/2: ", FullSimplify[Im[(Exp[I m s] + Exp[-I m s])/2], Element[{m, s}, Reals]]];
Print["T1 symbolisch, Dichte f gerade: Integral Sin[m e] f(e) de ueber symmetrisches Intervall = ", Integrate[Sin[m e] Sin[2 (Pi/4 - e)]^2, {e, -Pi/4, Pi/4}]];
Print["T2 symbolisch M1: K - 2/3 fuer +-s, Reihe: ", Series[1/3 + Cos[m s]^2/(6 (Cos[Pi/4] Cos[s])^2) - 2/3, {s, 0, 2}]];
Print["N1 symbolisch (m = 1, zwei Punkte p, q bei eps1): K - [1/3 + 1/(6 Cos[Pi/4 - phi]^2)] = ",
  FullSimplify[(1/3 + Abs[p + q Exp[-I e1]]^2/(6 (p Cos[Pi/4] + q Cos[Pi/4 - e1])^2)) - (1/3 + 1/(6 Cos[Pi/4 + Arg[p + q Exp[-I e1]]]^2)) /. {p -> 3/10, q -> 7/10, e1 -> 2/5}]];
Print["N1 Wert bei phi = x: ", N[1/3 + 1/(6 Cos[Pi/4 - x]^2), 10]];

Print["Kontrolle starre Familie: ", m1[{3 x}, {1}, 1/3, Pi/12]];
Print["Stichprobe C1 (phi, K):"];
Print[" 30 Grad, p = beta, m = 1/3, M1: ", m1[{0, Pi/4 - Pi/6}, {beta, 1 - beta}, 1/3, Pi/12]];
Print[" acos sqrt(2/3), p = beta^2, m = 1/3, M1: ", m1[{0, Pi/4 - ArcCos[Sqrt[2/3]]}, {beta^2, 1 - beta^2}, 1/3, Pi/12]];
Print[" asin beta, p = 9/10, m = 2, M1: ", m1[{0, Pi/4 - ArcSin[beta]}, {9/10, 1/10}, 2, Pi/12]];
Print[" atan 1/2, p = 3/4, m = 1/3, M2+: ", m1[{0, Pi/4 - ArcTan[1/2]}, {Sqrt[3/4], Sqrt[1/4]}, 1/3, Pi/12]];
Print[" 15 Grad, p = 3/4, m = 1/3, M2-: ", m1[{0, Pi/4 - Pi/12}, {Sqrt[3/4], -Sqrt[1/4]}, 1/3, Pi/12]];
Print[" 60 Grad, p = p+, m = 2, M3: ", m3[{0, Pi/4 - Pi/3}, {(1 + 1/gam)/2, 1 - (1 + 1/gam)/2}, 2, Pi/12, sgIm]];
Print[" asin 1/gamma, p = (1+beta)/2, m = 1/3, M3: ", m3[{0, Pi/4 - ArcSin[1/gam]}, {(1 + beta)/2, (1 - beta)/2}, 1/3, Pi/12, sgIm]];
Print[" 15 Grad, p = (1+beta)/2, m = 1/3, M1: ", m1[{0, Pi/4 - Pi/12}, {(1 + beta)/2, (1 - beta)/2}, 1/3, Pi/12]];
Print[" E4 gleichverteilt [0,90], m = 1, M1 (exakt): K = ",
  FullSimplify[1/3 + Abs[Integrate[Exp[-I (Pi/4 - k)], {k, 0, Pi/2}]]^2/(6 Integrate[Cos[k], {k, 0, Pi/2}]^2)]];

g1[q_?NumericQ, k1_?NumericQ, m_, i_] := m1[{0, Pi/4 - k1}, {1 - q, q}, m, Pi/12][[i]];
g3[q_?NumericQ, k1_?NumericQ, m_, i_] := m3[{0, Pi/4 - k1}, {1 - q, q}, m, Pi/12, sgIm][[i]];
Print["Rueckwaertssuche M1, m = 1/3 (q, kappa1 in Grad): ",
  Table[{q, k1/Degree} /. FindRoot[{g1[q, k1, 1/3, 1] == x, g1[q, k1, 1/3, 2] == 2/3}, {q, st[[1]]}, {k1, st[[2]]}], {st, {{0.07, -0.9}, {0.04, 1.7}}}]];
Print["Rueckwaertssuche M3, m = 2: ",
  {q, k1/Degree} /. FindRoot[{g3[q, k1, 2, 1] == x, g3[q, k1, 2, 2] == 2/3}, {q, 0.28}, {k1, 2.28}]];
Print["Teil R (beta), p = beta, m = 1/3, M1: kappa1 und K: ",
  Module[{s = FindRoot[g1[1 - beta, k1, 1/3, 1] == x, {k1, 0.5}]}, {k1/Degree /. s, g1[1 - beta, k1 /. s, 1/3, 2]}]];
Print["N3 Schranke M3 am Datenpunkt: (K - 2/3)/s^2 bei s = 10^-3: ",
  (koide[Sqrt[(amp[Pi/4 - s, Pi/12 - x]^2 + amp[Pi/4 + s, Pi/12 - x]^2)/2]] - 2/3)/s^2 /. s -> 0.001];
