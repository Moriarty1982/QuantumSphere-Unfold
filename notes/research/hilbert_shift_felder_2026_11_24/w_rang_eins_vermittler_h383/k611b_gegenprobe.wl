(* k611b: Wolfram-Gegenprobe zu H383 (Kontrolle, P1, P2, Teil-C-Kommutator, Katalog i, iii, v) *)
$Assumptions = g > 0 && lam > 0 && Element[{a, b, w1, w2, w3, mu, Dl, z}, Reals];
r2 = Sqrt[2]; S = DiagonalMatrix[{1, 1, -1}]; v = {1, 1, r2}/2;
H = {{0, g, r2 g}, {g, 0, r2 g}, {r2 g, r2 g, g}};
Print["0 Kontrolle H-(-gI+4g vv^T): ", Simplify[H - (-g IdentityMatrix[3] + 4 g Outer[Times, v, v])], "  Eigenwerte: ", Eigenvalues[H], "  Gewichte: ", v^2, " Axial: ", Simplify[v^2 . {1, 1, -1}]];
w = {a, a, b}; Om = lam Outer[Times, w, w];
gg = Om[[1, 2]]; ch = Om[[1, 3]]; ee = Om[[3, 3]] - Om[[1, 1]];
Print["1 P1 g,chi,eps: ", {gg, ch, ee}];
Print["1 Kanalrest chi^2-g(3g-eps): ", Factor[ch^2 - gg (3 gg - ee)], "  Loesung b: ", Solve[ch^2 - gg (3 gg - ee) == 0, b]];
Print["1 eps=g und chi=Sqrt2 g: ", Solve[{ee == gg, ch == r2 gg}, {b}], "  (lam>0,a!=0)"];
Print["1 eps=g allein: ", Solve[ee == gg, b], "  chi=Sqrt2 g allein: ", Solve[ch == r2 gg, b]];
Print["2 P2 Axialtransfer: ", Simplify[w^2 . {1, 1, -1}], "  Loesung b: ", Solve[w^2 . {1, 1, -1} == 0, b]];
Print["2 w(b=Sqrt2 a)-2 a v: ", Simplify[(w /. b -> r2 a) - 2 a v], "  <v|(1,1,-Sqrt2)/2>: ", Simplify[v . {1, 1, -r2}/2]];
W = {w1, w2, w3}; OmW = lam Outer[Times, W, W];
comm = OmW . S - S . OmW;
Print["3 [Om,S]: ", comm, "  Rang-Null-Bedingung: ", Reduce[comm == ConstantArray[0, {3, 3}], {w1, w2, w3}]];
d2 = Simplify[-v . (OmW . (OmW . S - S . OmW) - (OmW . S - S . OmW) . OmW) . v];
Print["3 d2<S>/dt2(0), u0=v: ", Factor[d2 /. {w1 -> a, w2 -> a, w3 -> b}], "  Nullstellen b: ", Solve[(d2 /. {w1 -> a, w2 -> a, w3 -> b}) == 0, b]];
Print["3 Eigenvektor-Bedingung: Om.v - lam (w.v) w mit w=(a,a,b): ", Simplify[v . w], " ; v||w nur b=Sqrt2 a"];
(* numerisch: <S>(t) exakt via MatrixExp *)
SofT[wv_, t_] := Module[{O = Outer[Times, wv, wv], u}, u = MatrixExp[-I O t, N[v]]; Re[Conjugate[u] . S . u]];
Print["3 max|<S>| t in [0,20], u0=v: w=v: ", Max[Table[Abs[SofT[{1, 1, r2}, t]], {t, 0., 20., 0.05}]], "  w=(1,1,-Sqrt2): ", Max[Table[Abs[SofT[{1, 1, -r2}, t]], {t, 0., 20., 0.05}]], "  w=(1,1,1): ", Max[Table[Abs[SofT[{1., 1, 1}, t]], {t, 0., 20., 0.05}]], "  w=(1,1,0): ", Max[Table[Abs[SofT[{1., 1, 0}, t]], {t, 0., 20., 0.05}]]];
(* Katalog i: H147 gleiche Kopplung *)
Mi = lam Outer[Times, {1, 1, 1}, {1, 1, 1}];
Print["B(i) Rang ", MatrixRank[Mi], " Eigen ", Eigensystem[Mi], " Axial normiert ", Simplify[({1, 1, 1}/Sqrt[3])^2 . {1, 1, -1}], " Kanalrest chi^2-g(3g-eps)= ", Mi[[1, 3]]^2 - Mi[[1, 2]] (3 Mi[[1, 2]] - (Mi[[3, 3]] - Mi[[1, 1]]))];
(* Katalog iii: U_C7 *)
Pp = DiagonalMatrix[{1, 1, 0}];
Print["B(iii-a) lam(1-P): ", MatrixForm[lam (IdentityMatrix[3] - Pp)], " Rang ", MatrixRank[lam (IdentityMatrix[3] - Pp)]];
Pv = Outer[Times, v, v];
Print["B(iii-c) P=|v><v|: Rang(1-P) ", MatrixRank[IdentityMatrix[3] - Pv], "  [H,P]: ", Simplify[H . Pv - Pv . H], "  [H,Pprobe] Rang ", MatrixRank[H . Pp - Pp . H]];
(* Katalog v: Selektor *)
Cs = {{0, 1/4, 0}, {1/4, 0, 0}, {0, 0, 0}};
Print["B(v) C Rang ", MatrixRank[Cs], " Eigen ", Eigensystem[Cs], "  C^2 Rang ", MatrixRank[Cs . Cs], " ", Cs . Cs];
(* Katalog ii: einzelner Modus, b=(a,a,b) *)
Mii = -mu^2/(Dl - z) Outer[Times, {a, a, b}, {a, a, b}];
Print["B(ii) Rang ", MatrixRank[Mii], "  Kanalrest bei b=Sqrt2 a: ", Simplify[(Mii[[1, 3]]^2 - Mii[[1, 2]] (3 Mii[[1, 2]] - (Mii[[3, 3]] - Mii[[1, 1]]))) /. b -> r2 a]];
