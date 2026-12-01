(* k512b (H295): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k512b_gegenprobe.wl > k512b_out.txt
   Ausgefuehrt am 29.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
Lm = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Rm = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -Lm/2 - Rm;
com[a_, b_] := p[a, b] - p[b, a];
alg[n_] := Module[{edges, J, pairs, cf},
   edges = Flatten[Table[{a, b}, {a, 0, n - 1}, {b, a + 1, n - 1}], 1];
   J = Table[Module[{m = ConstantArray[0, {n, n}]}, m[[e[[1]] + 1, e[[2]] + 1]] = I; m[[e[[2]] + 1, e[[1]] + 1]] = -I; m], {e, edges}];
   pairs = Select[Tuples[Range[Length[J]], 2], #[[1]] != #[[2]] &];
   cf = Association[Table[q -> Table[Tr[ConjugateTranspose[I J[[g]]] . (J[[q[[1]]]] . J[[q[[2]]]] - J[[q[[2]]]] . J[[q[[1]]]])]/2, {g, Length[J]}], {q, pairs}]];
   {edges, pairs, cf}];
LR[U_, Iop_] := Module[{edges, pairs, cf, Y, L, R}, {edges, pairs, cf} = alg[Length[U]];
   Y = (com[U[[#[[1]] + 1]], U[[#[[2]] + 1]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]];
   R = Flatten[Table[Sum[cf[q][[g]] Iop . Y[[g]], {g, Length[Y]}], {q, pairs}]]; {L, R, Y}];
e12 = p[ee[1], ee[2]]; tN = {ee[1], ee[2], ee[4]}; tG = {ee[1], ee[2], e12};
dirs = Complement[Range[16], {1, 9}];
pr["k512b (H295): Gegenprobe Wolfram, exakt"];
pr["Vorpruefung auf den 14 Richtungen: L(e8) = 2G: ", (Lm - 2 Gm)[[dirs, dirs]] == ConstantArray[0, {14, 14}], "; R(e8) = -2G: ", (Rm + 2 Gm)[[dirs, dirs]] == ConstantArray[0, {14, 14}]];
(* T1 *)
Do[Module[{U0, U, L, R, Y, lam, r2},
   U0 = Table[uu[2 Pi k/3, tr[[2, k + 1]]], {k, 0, 2}];
   U = (Cos[d] # + Sin[d] iph[[2]] . #) & /@ U0;
   {L, R, Y} = LR[U, ial[[2]]];
   lam = FullSimplify[(L . R)/(R . R)]; r2 = FullSimplify[1 - (L . R)^2/((L . L) (R . R))];
   pr["T1 ", tr[[1]], ", Phase mit ", iph[[1]], ", Algebra mit ", ial[[1]], ": Rest^2 = ", InputForm[r2], "; sigma*lambda = ", InputForm[lam], "; bei Pi/12: ", lam /. d -> Pi/12]],
  {tr, {"(N)" -> tN, "(G)" -> tG}}, {iph, {"L(e8)" -> Lm, "R(e8)" -> Rm}}, {ial, {"L(e8)" -> Lm, "R(e8)" -> Rm}}];
(* T2 *)
Do[Module[{res}, res = Table[Module[{U, L, R, Y}, U = Table[uu[2 Pi pi[[k + 1]]/3 - d, tr[[2, k + 1]]], {k, 0, 2}]; {L, R, Y} = LR[U, 2 Gm];
      FullSimplify[(L . R)/(R . R)]], {pi, Permutations[{0, 1, 2}]}];
   pr["T2 ", tr[[1]], ": sigma*lambda fuer die 6 Bijektionen: ", InputForm[res]]], {tr, {"(N)" -> tN, "(G)" -> tG}}];
(* T3 *)
Do[Module[{U, K, co, rest},
   U = Table[uu[2 Pi k/3 - d, tr[[2, k + 1]]], {k, 0, 2}];
   K = {com[U[[2]], U[[3]]]/2, com[U[[1]], U[[3]]]/2, com[U[[1]], U[[2]]]/2};
   co = Table[FullSimplify[p[K[[c[[1]]]], K[[c[[2]]]]] . (2 Gm . K[[c[[3]]]])], {c, {{1, 2, 3}, {2, 3, 1}, {3, 1, 2}}}];
   rest = Union[Flatten[Table[FullSimplify[(p[K[[c[[1]]]], K[[c[[2]]]]] - (co[[1]] /. d -> Pi/12) 2 Gm . K[[c[[3]]]]) /. d -> Pi/12], {c, {{1, 2, 3}, {2, 3, 1}, {3, 1, 2}}}]]];
   pr["T3 ", tr[[1]], ": Koeffizient von K_a K_b an (2G)K_c (zyklisch): ", InputForm[co], "; Anteil an K_c: ", InputForm[FullSimplify[p[K[[1]], K[[2]]] . K[[3]]]], "; am Baum Rest von K_a K_b - Koeff (2G)K_c: ", rest]], {tr, {"(N)" -> tN, "(G)" -> tG}}];
(* T4 *)
n3 = p[p[ee[1], ee[2]], ee[4]];
Module[{U, L, R, Y, r2}, U = Join[Table[uu[2 Pi k/3 - Pi/12, tN[[k + 1]]], {k, 0, 2}], {uu[a3, n3]}]; {L, R, Y} = LR[U, 2 Gm];
  r2 = FullSimplify[1 - (L . R)^2/((L . L) (R . R))];
  pr["T4 n3 = Einheit Nr. ", Position[n3, 1 | -1][[1, 1]] - 1, " (Vorzeichen ", Total[n3], "); so(4)-Rest^2 als Funktion von alpha3: ", InputForm[r2], " = ", N[r2 /. a3 -> 0.3, 8], "; Rest = ", N[Sqrt[r2 /. a3 -> 0.3], 8]]];
Module[{U, L, R, Y, r2, lam}, U = Table[uu[a, q], {q, {ee[1], ee[2], ee[4], n3}}]; {L, R, Y} = LR[U, 2 Gm];
  r2 = FullSimplify[1 - (L . R)^2/((L . L) (R . R))]; lam = FullSimplify[(L . R)/(R . R)];
  pr["T4 Vergleich, vier Felder mit gleicher Phase a: Rest^2 = ", InputForm[r2], "; sigma*lambda = ", InputForm[lam]]];
StringRiffle[out, "\n"]
