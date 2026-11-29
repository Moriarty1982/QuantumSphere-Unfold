(* k515b (H298): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k515b_gegenprobe.wl > k515b_out.txt
   Ausgefuehrt am 29.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
com[a_, b_] := p[a, b] - p[b, a];
fld[d_, tr_] := Table[uu[2 Pi k/3 - d, tr[[k + 1]]], {k, 0, 2}];
tN = {ee[1], ee[2], ee[4]}; tG = {ee[1], ee[2], p[ee[1], ee[2]]};
zw[chi_] := {ee[1], ee[2], Cos[chi] p[ee[1], ee[2]] + Sin[chi] ee[4]};
kern[x_] := x[[{1, 9}]];
pr["k515b (H298): Gegenprobe Wolfram, exakt"];
(* A: Vorzeichen-Automorphismen und Paritaet *)
sg[c_] := Table[(-1)^Total[IntegerDigits[BitAnd[c, Mod[i, 8]], 2]], {i, 0, 15}];
isAut[s_] := And @@ Flatten[Table[(s[[i]] s[[j]] T[[i, j]]) == (s T[[i, j]]), {i, 16}, {j, 16}]];
pr["A1 acht Vorzeichenmuster s_i = (-1)^(c.i) sind Automorphismen von S: ", Table[isAut[sg[c]], {c, 0, 7}]];
pr["A1 Muster auf (e1, e2, e4 | e3, e6, e5 | e7) fuer c = 1, 2, 4, 7: ", Table[sg[c][[{2, 3, 5, 4, 7, 6, 8}]], {c, {1, 2, 4, 7}}]];
pr["A1 Gegenprobe: e1, e2, e3 alle -1 (sonst +1) ist kein Automorphismus: ", ! isAut[ReplacePart[ConstantArray[1, 16], {2 -> -1, 3 -> -1, 4 -> -1, 10 -> -1, 11 -> -1, 12 -> -1}]]];
sk = {ee[1], (3 ee[1] + 4 ee[2])/5, (3 ee[2] + 4 ee[4])/5};
pr["A2 schiefes Tripel e1, (3e1+4e2)/5, (3e2+4e4)/5: Paar-Skalarprodukte ", {sk[[1]] . sk[[2]], sk[[1]] . sk[[3]], sk[[2]] . sk[[3]]}, ", phi_3 = ", (com[sk[[1]], sk[[2]]]/2) . sk[[3]], ", P (c = 7) n_k = -n_k: ", And @@ Table[sg[7] n == -n, {n, sk}]];
(* B: ungerade Kernwoerter, symbolisch in delta (Grad 3, alle 54 Woerter) *)
words3[U_] := Join[Flatten[Table[p[p[U[[a]], U[[b]]], U[[c]]], {a, 3}, {b, 3}, {c, 3}], 2], Flatten[Table[p[U[[a]], p[U[[b]], U[[c]]]], {a, 3}, {b, 3}, {c, 3}], 2]];
Do[Module[{W = words3[fld[d, tr[[2]]]], k},
   k = Simplify[TrigReduce[Total[Flatten[(kern /@ W)^2]]]];
   pr["B Grad 3, ", tr[[1]], ": Summe der Quadrate aller Kernanteile (54 Woerter) = ", k]], {tr, {{"(N)", tN}, {"(G)", tG}, {"Zwischenlage chi", zw[chi]}, {"schief, phi_3 = 0", sk}}}];
pr["B (G): Kern von (U0U1)U2 = ", Simplify[TrigReduce[kern[p[p[#[[1]], #[[2]]], #[[3]]] &[fld[d, tG]]]]], ";  von U0(U1U2) = ", Simplify[TrigReduce[kern[p[#[[1]], p[#[[2]], #[[3]]]] &[fld[d, tG]]]]]];
(* C: Summenfeld mal Summenstrom; Abschluss in (G) *)
Do[Module[{U = fld[d, tr[[2]]], F, J},
   F = Total[U]; J = (com[U[[1]], U[[2]]] + com[U[[2]], U[[3]]] + com[U[[3]], U[[1]]])/2;
   pr["C ", tr[[1]], ": F J = ", Simplify[TrigReduce[p[F, J]]] /. {0 ..} -> "0 (alle 16 Komponenten)", ";  J F Norm^2 = ", Simplify[TrigReduce[p[J, F] . p[J, F]]]]], {tr, {{"(N)", tN}, {"(G)", tG}}}];
pr["C Zwischenlage chi: |F J|^2 = ", Simplify[TrigReduce[Module[{U = fld[d, zw[chi]], F, J}, F = Total[U]; J = (com[U[[1]], U[[2]]] + com[U[[2]], U[[3]]] + com[U[[3]], U[[1]]])/2; p[F, J] . p[F, J]]]]];
Module[{U = fld[d, tG], Y, B, Q, rest},
  Y = {com[U[[1]], U[[2]]], com[U[[2]], U[[3]]], com[U[[1]], U[[3]]]}/2; B = Join[{ee[0], ee[8]}, U, Y];
  Q = NullSpace[B /. d -> 1/7];
  pr["C (G), delta = 1/7: Spann von Kern, Feldern, Stroemen hat Rang ", MatrixRank[B /. d -> 1/7], "; alle 64 Produkte liegen im Spann: ",
   And @@ Flatten[Table[Chop[N[Q . (p[B[[i]], B[[j]]] /. d -> 1/7), 30], 10^-25] == ConstantArray[0, Length[Q]], {i, 8}, {j, 8}]]]];
Module[{U = fld[d, tN], Y, v},
  Y = com[U[[1]], U[[2]]]/2; v = Simplify[TrigReduce[p[Y, U[[3]]]]];
  pr["C (N): L(Y01) U2 hat Komponenten nur auf e7, e15: ", Simplify[Delete[v, {{8}, {16}}]] === ConstantArray[0, 14], "; Werte ", v[[{8, 16}]], ";  L(Y01) U0 - U1 = ", Simplify[TrigReduce[p[Y, U[[1]]] - U[[2]]]] /. {0 ..} -> "0"]];
(* D: Pruefgleichung in schiefer Lage, exakt *)
jm[a_, b_] := Module[{m = ConstantArray[0, {3, 3}]}, m[[a, b]] = I; m[[b, a]] = -I; m];
edges = {{1, 2}, {2, 3}, {1, 3}}; Jm = jm @@@ edges; pairs = Select[Tuples[Range[3], 2], #[[1]] != #[[2]] &];
cf = Association[Table[q -> Table[Tr[ConjugateTranspose[I Jm[[g]]] . (Jm[[q[[1]]]] . Jm[[q[[2]]]] - Jm[[q[[2]]]] . Jm[[q[[1]]]])]/2, {g, 3}], {q, pairs}]];
Lm = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Rm = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]]; Gm = -Lm/2 - Rm;
rest2[tr_] := Module[{U = fld[d, tr], Y, L, R},
   Y = (com[U[[#[[1]]]], U[[#[[2]]]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]]; R = Flatten[Table[Sum[cf[q][[g]] 2 Gm . Y[[g]], {g, 3}], {q, pairs}]];
   {Simplify[TrigReduce[1 - (L . R)^2/((L . L) (R . R))]], Simplify[TrigReduce[(L . R)/(R . R)]]}];
pr["D (N) orthonormal: Rest^2 = ", rest2[tN][[1]], ", sigma lambda = ", rest2[tN][[2]]];
Do[Module[{r = rest2[{ee[1], Cos[ps] ee[1] + Sin[ps] ee[2], ee[4]}], m},
   m = NMinimize[{r[[1]], 0 <= d <= 2 Pi}, d, Method -> {"DifferentialEvolution", "RandomSeed" -> 1}, WorkingPrecision -> 20];
   pr["D n0 = e1, n1 im Winkel ", ps/Degree, " Grad, n2 = e4: kleinster Rest = ", N[Sqrt[m[[1]]], 6], " bei delta = ", N[Mod[(d /. m[[2]])/Degree, 30], 6], " Grad (mod 30)"]], {ps, {85 Degree, 75 Degree, 60 Degree}}];
StringRiffle[out, "\n"]
