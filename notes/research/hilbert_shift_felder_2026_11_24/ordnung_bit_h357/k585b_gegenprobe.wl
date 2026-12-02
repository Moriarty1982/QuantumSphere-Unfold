(* k585b: Gegenprobe zu k585 (Test H357), Wolfram Language. Grenzen der Ordnung exakt/40 Stellen, Nhat symbolisch. *)
out = {}; pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
r[d_, k_] := 1 + Sqrt[2] Cos[d + 2 Pi k/3];
d0 = 50 Degree; vals = N[Table[r[d0, k]^2, {k, 0, 2}]]; ord = Ordering[vals];
pr["Reihenfolge der Massen bei 50 Grad (k-Indizes aufsteigend): ", ord - 1, " ; Werte ", vals];
m[d_] := Table[r[d, k]^2, {k, 0, 2}][[ord]];
gap[d_] := (m[d][[3]]^2 - m[d][[2]]^2) - (m[d][[2]]^2 - m[d][[1]]^2);
sol = FindRoot[gap[d] == 0, {d, 53 Degree}, WorkingPrecision -> 40];
ds = d /. sol;
pr["delta* = ", N[ds/Degree, 20], " Grad ; 60 Grad - delta* = ", N[60 - ds/Degree, 20]];
pr["Spiegelgrenze 120 Grad - delta* = ", N[120 - ds/Degree, 12]];
pr["cos delta* = ", N[Cos[ds], 20]];
pr["gap(d) exakt: ", FullSimplify[TrigReduce[Simplify[TrigExpand[gap[d]]]]]];
pr["Vorzeichen gap bei 30, 15, 55, 60 Grad: ", Sign[N[gap /@ ({30, 15, 55, 60} Degree)]]];
Clear[b, cc, x, l1, l2, l3];
nh = {{1, b, cc}, {b, 1, -b}, {cc, -b, 1}};
cp = Expand[Det[x IdentityMatrix[3] - nh]];
pr["char. Polynom Nhat: ", cp];
tgt = Expand[(x - l1) (x - l2) (x - l3)];
rule = {cc -> l1 - 1, b^2 -> ((l2 - l3)^2 - (l1 - 1)^2)/8};
pr["char. Polynom minus Produkt (mit l1+l2+l3 = 3): ", Simplify[(cp /. rule) - tgt /. l3 -> 3 - l1 - l2]];
pr["Eigenwerte Nhat allgemein: ", Simplify[Eigenvalues[nh]]];
b2[d_] := Module[{l = SortBy[N[Table[r[d, k], {k, 0, 2}]], Abs]}, ((l[[2]] - l[[3]])^2 - (l[[1]] - 1)^2)/8];
pr["b^2 bei 53.2, 55, 60, 65, 66.8 Grad: ", b2 /@ ({53.2, 55, 60, 65, 66.8} Degree)];
tab = Table[{dd, Sign[b2[dd Degree]]}, {dd, 0.5, 359.5, 1.}];
pr["Bereiche mit b^2 >= 0 (Grad, auf 1 Grad): ", Split[Select[tab, #[[2]] >= 0 &][[All, 1]], #2 - #1 < 1.5 &] /. l_List /; VectorQ[l, NumericQ] :> {First[l] - 0.5, Last[l] + 0.5}];
StringRiffle[out, "\n"] <> "\nMeldungen: " <> ToString[$MessageList]
