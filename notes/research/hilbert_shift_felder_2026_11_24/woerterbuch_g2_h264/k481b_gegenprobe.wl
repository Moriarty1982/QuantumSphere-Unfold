(* k481b (Gegenprobe H264): Kommutator zweier G2-Kopien exakt (ganzzahlige imaginaere Oktonionen, Cayley-Dickson unabhaengig implementiert).
   Aufruf: wolframscript -file k481b_gegenprobe.wl > k481b_out.txt *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
ml[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[ml[a, c] - ml[cj[d], b], ml[d, a] + ml[b, cj[c]]]]];
uu[th_, q_] := Join[Cos[th] q, Sin[th] q];
crs[p_, q_] := ReplacePart[ml[p, q], 1 -> 0];
e8v = UnitVector[16, 9]; th = {0, 2 Pi/3, 4 Pi/3};
SeedRandom[481];
res = Flatten[Table[If[a == b, {}, Module[{p = Join[{0}, RandomInteger[{-5, 5}, 7]], q = Join[{0}, RandomInteger[{-5, 5}, 7]], c = 6 - a - b},
     Simplify[ml[uu[th[[a]], p], uu[th[[b]], q]] - ml[uu[th[[b]], q], uu[th[[a]], p]] - (2 uu[th[[c]], crs[p, q]] - 2 (p.q) Sin[th[[b]] - th[[a]]] e8v)]]],
   {a, 3}, {b, 3}, {rep, 5}]];
Print["E4: exakte Reste [u_a(p),u_b(q)] - (2 u_c(p x q) - 2 (p.q) sin(th_b - th_a) e8) fuer a != b (ganzzahlige p, q, 5 je geordnetem Paar, 30 Faelle): ", Union[res]];
Print["E4: sin(th_b - th_a) fuer (a,b) = (0,1),(1,2),(0,2), Winkel 2 pi k/3: ", Sin[th[[2]] - th[[1]]], ", ", Sin[th[[3]] - th[[2]]], ", ", Sin[th[[3]] - th[[1]]]];
