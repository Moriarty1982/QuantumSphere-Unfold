(* k462b (Test H245): exakte Gegenprobe in Wolfram Language, unabhaengig von k462. *)
l[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k,0,2}];
ords = Union[Table[Ordering[Abs[N[l[d]]]], {d, 10^-4, Pi/3 - 10^-4, Pi/3000}]];
Print["Sortierungen nach |l| auf (0, pi/3): ", ords];
bsq[d_, o_] := Module[{s = l[d][[o]]}, ((s[[2]] - s[[3]])^2 - (s[[1]] - 1)^2)/8];
Print["b^2 (Sortierung {2,3,1}) vereinfacht: ", FullSimplify[bsq[d, {2,3,1}]]];
Print["b^2 >= 0 auf [0, pi/3]: ", Reduce[FullSimplify[bsq[d, {2,3,1}]] >= 0 && 0 <= d <= Pi/3, d]];
Print["alle Wurzeln >= 0 auf [0, pi/3]: ", Reduce[And @@ Thread[l[d] >= 0] && 0 <= d <= Pi/3, d]];
Print["Wurzeln bei pi/12: ", FullSimplify[l[Pi/12]]];
Print["Spiegelung: l(d + pi/3) gegen 2 - l(d): ", FullSimplify[Sort[l[d + Pi/3]] - Sort[2 - l[d]] /. d -> 1/5], ";  symbolisch Menge: ", FullSimplify[(Times @@ (t - l[d + Pi/3])) - (Times @@ (t - (2 - l[d])))]];
Print["cos 3d: cos(3(pi/3 - d)) + cos(3d) = ", FullSimplify[Cos[3 (Pi/3 - d)] + Cos[3 d]], ";  unter J (d -> -d): ", FullSimplify[Cos[-3 d] - Cos[3 d]]];
Print["Produkt der Wurzeln: ", FullSimplify[TrigReduce[Times @@ l[d]]]];
Print["J-Klassen: Im Daten pi/12 - f -> -(pi/12 - f); Re Daten bei pi/4 - f: pi/6 - (pi/4 - f) = ", Simplify[Pi/6 - (Pi/4 - f)], " = -(pi/12 - f): ", Simplify[Pi/6 - (Pi/4 - f) + (Pi/12 - f)] == 0];
Print["J-Klassen anderer: Im pi/4 + f -> -(pi/4+f) + 2pi/3 = ", Simplify[-(Pi/4 + f) + 2 Pi/3], "; Re anderer bei pi/4 - f: pi/6 + pi/4 - f = ", Simplify[Pi/6 + Pi/4 - f], "; Klasse 2pi/3 - (5pi/12 - f) = ", Simplify[2 Pi/3 - (5 Pi/12 - f)]];
x = 0.0395773407`20;
kab[d_] := Module[{r = Abs[l[d]]}, Total[r^2]/Total[r]^2];
Print["Koide |r| verworfener Im-Zweig (pi/4 + x): ", N[kab[Pi/4 + x], 10], "; Datenzweig (pi/12 - x): ", N[kab[Pi/12 - x], 10]];
Print["b^2 Re Daten / anderer bei x: ", N[FullSimplify[bsq[d, {2,3,1}]] /. d -> Pi/6 - x, 10], " / ", N[bsq[Pi/6 + x, Ordering[Abs[N[l[Pi/6 + x]]]]], 10]];
