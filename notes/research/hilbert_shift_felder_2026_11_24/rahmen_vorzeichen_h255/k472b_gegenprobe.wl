(* k472b (Gegenprobe H255): Rahmenmetrik, Delta o, Kantenformen unter d4/O+/O-, Lagen und Staerken exakt in x.
   Eigener Aufbau ohne Sedenionen: Kantenwerte z_k = -I Sqrt[2] (o_k(vac) - o_k(Baum)) (Kernanteil-Formel aus k471b exakt bestaetigt).
   Aufruf: wolframscript -file k472b_gegenprobe.wl > k472b_out.txt *)
o[d_, k_] := Cos[d + 2 Pi k/3];
g = Table[Cos[2 Pi (k - l)/3], {k, 0, 2}, {l, 0, 2}];
Print["Rahmenmetrik g = ", g, ", Eigenwerte ", Eigenvalues[g], ", g+ auf Bild: ", Simplify[PseudoInverse[g].g.PseudoInverse[g] - PseudoInverse[g]] // Flatten // Union, ", 3/2 g+ - Projektor: ", Simplify[3/2 PseudoInverse[g] - g.PseudoInverse[g]] // Flatten // Union];
dov = Table[o[Pi/6 - y, k] - o[Pi/6, k], {k, 0, 2}];
Print["Delta o (Reihe bis y^2): ", Normal[Series[dov, {y, 0, 2}]], ";  Summe: ", Simplify[Total[dov]]];
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]];
jj[a_, b_] := I (E2[a, b] - E2[b, a]);
ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
orient = <|"d4" -> {{1, 2}, {0, 2}, {0, 1}}, "O+" -> {{1, 2}, {2, 0}, {0, 1}}, "O-" -> {{2, 1}, {0, 2}, {1, 0}}|>;
place[zs_, or_] := Sum[With[{ij = orient[or][[k]]}, zs[[k]] E2 @@ ij + Conjugate[zs[[k]]] E2 @@ Reverse[ij]], {k, 3}];
res[P_] := Module[{R = P - ip[um, P]/ip[um, um] um, c1, c2}, c1 = ip[e1, R]; c2 = ip[e2, R]; {c1, c2, ip[um, P]/ip[um, um]}];
zW2D = -I Sqrt[2] dov; zF3 = {0, 0, -I Sqrt[2] dov[[3]]};
xx = 0.0395773407`30;
Do[Module[{c = res[place[zs[[2]], or]], cn},
   cn = c /. y -> xx;
   Print[zs[[1]], " | ", or, ": a = ", N[ArcTan[cn[[1]], cn[[2]]]/Degree, 10], " Grad, kappa = ", N[Sqrt[cn[[1]]^2 + cn[[2]]^2], 10], ", Umlauf ", N[cn[[3]], 6],
     ";  kappa(x) = ", FullSimplify[Sqrt[c[[1]]^2 + c[[2]]^2], 0 < y < 1/10]]],
  {zs, {{"W2D", zW2D}, {"F1=2/3 W2D", 2/3 zW2D}, {"F3", zF3}}}, {or, {"d4", "O+", "O-"}}];
kF3 = Sqrt[Total[res[place[zF3, "O-"]][[;; 2]]^2]];
Print["F3 / Regel (iii) bei -30 Grad: ", FullSimplify[kF3/(Sqrt[2] Tan[y]/Cos[Pi/6]), 0 < y < 1/10], ";  bei x = phi: ", N[(kF3/(Sqrt[2] Tan[y]/Cos[Pi/6])) /. y -> xx, 10]];
(* F1-Konsistenz: N^ mit Nebendiagonale x s *)
Nh[d_, s_] := Module[{ov = Table[o[d, k], {k, 0, 2}], b, c}, c = Sqrt[2] ov[[2]]; b = Sqrt[-ov[[1]] ov[[3]]]; IdentityMatrix[3] + s {{0, b, c}, {b, 0, -b}, {c, -b, 0}}];
Do[Module[{r = SortBy[Eigenvalues[N[Nh[Pi/6 - xx, s], 20]], Abs], m2},
   m2 = r^4; Print["N^ x ", s, ": Wurzeln ", N[r, 7], ", Dm21/Dm31 = ", N[(m2[[2]] - m2[[1]])/(m2[[3]] - m2[[1]]), 6], " (Daten 7.42e-5/2.511e-3 = ", N[7.42*^-5/2.511*^-3, 6], ")"]],
  {s, {1, 2/3}}];
Print["Ende k472b."];
