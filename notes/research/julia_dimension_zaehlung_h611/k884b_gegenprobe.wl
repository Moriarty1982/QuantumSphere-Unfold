(* H611 (k884) Gegenprobe: Hyperbolie exakt, Druck-Schaetzer bei n = 13 -> 16 (Drei-Schritt) fuer zwei Startpunkte *)
h[w_] := 1/(w^2 - 1);
w1 = {Simplify[D[h[w], w]], Solve[D[h[w], w] == 0, w], h[0], Limit[h[w], w -> -1, Direction -> "FromAbove"], Limit[h[w], w -> Infinity],
      Simplify[Conjugate[h[Conjugate[h[x]]]] - h[h[x]], Element[x, Reals]]};
tree[y0_, n_] := Module[{z = {N[y0, 20]}, L = {0.`20}, r},
  Do[r = Sqrt[1 + 1/Conjugate[z]]; z = Join[r, -r]; L = Join[L, L] + Log[Abs[-2 z/(z^2 - 1)^2]], {n}]; L];
lZ[L_, t_] := Log[Total[Exp[-t L]]];
lv = Table[tree[0.37 + 0.21 I, k], {k, {13, 16}}];
d3 = t /. FindRoot[lZ[lv[[2]], t] - lZ[lv[[1]], t] == 0, {t, 1.3}];
lv2 = Table[tree[-0.6 + 0.9 I, k], {k, {13, 16}}];
d3b = t /. FindRoot[lZ[lv2[[2]], t] - lZ[lv2[[1]], t] == 0, {t, 1.3}];
Print[{w1, d3, d3b}]
