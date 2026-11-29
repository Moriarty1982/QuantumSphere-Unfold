(* k486b (Gegenprobe H269): Kopien-Kommutator gegen Flavor-Algebra mit i = 2G, symbolisch in delta; Cayley-Dickson unabhaengig implementiert.
   Aufruf: wolframscript -file k486b_gegenprobe.wl > k486b_out.txt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
ml[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
e8 = UnitVector[16, 9]; G[x_] := -1/2 ml[e8, x] - ml[x, e8];
e1 = UnitVector[8, 2]; e2 = UnitVector[8, 3]; e3 = Take[ml[Join[e1, 0 e1], Join[e2, 0 e2]], 8];
Print["e1 e2 = ", e3];
Print["Drehung: G u(phi,n) = -1/2 d/dphi u(phi,n): ", Simplify[G[uu[ph, e1]] + 1/2 D[uu[ph, e1], ph]] // Union];
(* Kanten (01),(12),(02) -> Kopie 2, 0, 1; Flavor: [j01,j12] = i j02, [j12,j02] = i j01, [j02,j01] = i j12 (zyklisch, aus k486) *)
rel[trip_, s_, d_] := Module[{X, k = {2, 0, 1}},
   X = Table[uu[2 Pi k[[e]]/3 - d, trip[[k[[e]] + 1]]], {e, 3}];
   {ml[s X[[1]], s X[[2]]] - ml[s X[[2]], s X[[1]]] - 2 s 2 G[X[[3]]],
    ml[s X[[2]], s X[[3]]] - ml[s X[[3]], s X[[2]]] - 2 s 2 G[X[[1]]],
    ml[s X[[3]], s X[[1]]] - ml[s X[[1]], s X[[3]]] - 2 s 2 G[X[[2]]]}];
Do[{tn, trip} = tt; Do[
   r = Simplify[Total[Flatten[rel[trip, s, d]]^2]];
   Print["Tripel ", tn, ", sigma = ", s, ": Rest^2(delta) = ", r, ";  Nullstellen in [0, 2 Pi): ", Sort[delta /. Solve[(r /. d -> delta) == 0 && 0 <= delta < 2 Pi, delta]] 180/Pi, " Grad"],
   {s, {1, -1}}], {tt, {{"n2 = n0 n1", {e1, e2, e3}}, {"n2 = -n0 n1", {e1, e2, -e3}}}}];
