(* k932b (H657): Wolfram-Gegenprobe, eigene Cayley-Dickson-Konstruktion ueber Paare, exakt *)
cj[x_] := If[Length[x] == 1, x, Join[cj[x[[;; Length[x]/2]]], -x[[Length[x]/2 + 1 ;;]]]];
mu[x_, y_] := If[Length[x] == 1, x y,
   With[{h = Length[x]/2}, With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
     Join[mu[a, c] - mu[cj[d], b], mu[d, a] + mu[b, cj[c]]]]]];
ten[n_] := With[{d = 2^n}, Table[mu[UnitVector[d, i], UnitVector[d, j]], {i, d}, {j, d}]];
der[m_] := Module[{d = Length[m], v, dd, eq}, dd = Array[v, {d, d}];
   eq = Flatten[Table[dd . m[[i, j]] - Sum[dd[[k, i]] m[[k, j]], {k, d}] - Sum[dd[[k, j]] m[[i, k]], {k, d}], {i, d}, {j, d}]];
   {dd, NullSpace[Normal[CoefficientArrays[eq, Flatten[dd]][[2]]]]}];
derdim[m_] := Length[der[m][[2]]];
stab[m_] := Module[{d = Length[m], ns}, ns = der[m][[2]];
   If[ns === {}, 0, Length[ns] - MatrixRank[(Partition[#, d][[All, 2]]) & /@ ns]]];
cl[g_] := Module[{b = {}, add, ch = True},
   add[x_] := If[MatrixRank[Flatten /@ Append[b, x]] > Length[b], AppendTo[b, x]; True, False];
   Scan[add, g];
   While[ch, ch = False; Do[If[add[p[[1]] . p[[2]] - p[[2]] . p[[1]]], ch = True], {p, Subsets[b, {2}]}]]; b];
lm[m_] := Table[Transpose[m[[i]]], {i, 2, Length[m]}];
kil[b_] := Module[{n = Length[b], bm, f, ad, k, ev}, If[n == 0, Return[{0, 0}]];
   bm = Transpose[Flatten /@ b];
   f = Table[LinearSolve[bm, Flatten[b[[i]] . b[[j]] - b[[j]] . b[[i]]]], {i, n}, {j, n}];
   ad = Table[Transpose[f[[i]]], {i, n}];
   k = Table[Tr[ad[[i]] . ad[[j]]], {i, n}, {j, n}]; ev = Eigenvalues[N[k]];
   {Count[ev, _?(# > 10^-9 &)], Count[ev, _?(# < -10^-9 &)]}];
tp[ma_, mb_] := With[{a = Length[ma], b = Length[mb]},
   Table[Flatten[Outer[Times, ma[[i, j]], mb[[l, m]]]], {i, a}, {l, b}, {j, a}, {m, b}] // Flatten[#, {{1, 2}, {3, 4}}] &];
pc[ma_, mb_] := Module[{m = tp[ma, mb], a = Length[ma], b = Length[mb], im, co, g},
   im = Flatten[Table[Transpose[m[[(i - 1) b + j]]], {i, a}, {j, 2, b}], 1];
   co = Select[(#[[1]] . #[[2]] - #[[2]] . #[[1]]) & /@ Subsets[im, {2}], Max[Abs[#]] > 0 &];
   g = If[co === {}, {}, cl[co]]; {Length[g], kil[g]}];
al = <|"R" -> ten[0], "C" -> ten[1], "H" -> ten[2], "O" -> ten[3]|>;
out = {};
Do[AppendTo[out, "b_der_" <> n <> " = " <> ToString[derdim[al[n]]]];
   AppendTo[out, "b_links_" <> n <> " = " <> ToString[Length[cl[lm[al[n]]]]]], {n, {"R", "C", "H", "O"}}];
Do[AppendTo[out, "b_stab_e1_" <> n <> " = " <> ToString[stab[al[n]]]], {n, {"C", "H", "O"}}];
Do[With[{r = pc[al[p[[1]]], al[p[[2]]]]},
   AppendTo[out, "b_c_" <> p[[1]] <> "x" <> p[[2]] <> " = " <> ToString[r[[1]]] <> ", plus " <> ToString[r[[2, 1]]] <> ", minus " <> ToString[r[[2, 2]]]]],
  {p, {{"R", "R"}, {"R", "C"}, {"R", "H"}, {"C", "C"}, {"C", "H"}}}];
a0 = {1/127.95, 0.0338, 0.118}; dv = {2, 4, 8};
fit[a_, k_] := With[{l = Log[a] - k Log[dv]}, {Exp[Mean[l]], Max[Abs[l - Mean[l]]]}];
Do[AppendTo[out, "b_d1_k" <> ToString[k] <> "_rest = " <> ToString[NumberForm[fit[a0, k][[2]], {6, 4}]]], {k, 3}];
AppendTo[out, "b_d2_abstand_ln = " <> ToString[NumberForm[Abs[Log[fit[a0, 2][[1]]/(5.9*^-39)]], {7, 3}]]];
run[mu_] := Module[{t = Log[mu/91.1876]/(2 Pi), iy, i2, i3}, iy = 127.95 - 1/0.0338 - 41/6 t; i2 = 1/0.0338 + 19/6 t; i3 = 1/0.118 + 7 t;
   fit[{1/(iy + i2), 1/i2, 1/i3}, 2][[2]]];
AppendTo[out, "b_d3_1TeV_rest = " <> ToString[NumberForm[run[10^3], {6, 4}]]];
AppendTo[out, "b_d3_1e16GeV_rest = " <> ToString[NumberForm[run[10^16], {6, 4}]]];
StringRiffle[out, "\n"]
