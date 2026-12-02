(* k577b (Gegenprobe H350, unabhaengig): Isometrie von J, Zusatzschub, Austauschstaerken, Schwellen. *)
B = 5494056/10^7; gL = (1 + B^2)/(1 - B^2);
J = {{0, -1}, {1, 0}};
Print["J unitaer: ", J . ConjugateTranspose[J] == IdentityMatrix[2], ", det ", Det[J]];
chord[w1_, w2_] := 2 Abs[w1 - w2]/Sqrt[(1 + Abs[w1]^2) (1 + Abs[w2]^2)];
SeedRandom[350]; pts = RandomComplex[{-3 - 3 I, 3 + 3 I}, {500, 2}];
Print["max Abweichung Sehnenabstand unter w -> -1/w (500 Paare): ", Max[Abs[chord[-1/#[[1]], -1/#[[2]]] - chord[#[[1]], #[[2]]]] & /@ pts]];
Print["eta = 1/4 Log gL = ", N[Log[gL]/4, 10], ";  1/2 ArcTanh[B^2] = ", N[ArcTanh[B^2]/2, 10]];
m0 = Sqrt[2 - gL]; mg = 2 Cosh[ArcTanh[B]];
Print["m0/omega = ", N[m0, 10], "; mgap/omega = ", N[mg, 10]];
g2 = Flatten[Table[Exp[-2 m f], {m, {m0, mg}}, {f, {1, Sqrt[gL], 1/Sqrt[gL]}}]];
Print["g^2 (m0: M, T-L1, T-L2; mgap: M, T-L1, T-L2): ", ScientificForm[N[g2], 5]];
Print["noetiges omega*eps: ", N[{Log[1/(34/10^6)]/(2 m0), Log[1/(86/10^28)]/(2 m0), Log[1/(34/10^6)]/(2 mg), Log[1/(86/10^28)]/(2 mg)}, 8], "; 4 Pi = ", N[4 Pi, 8]];
