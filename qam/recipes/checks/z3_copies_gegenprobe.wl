(* Independent Wolfram Language cross-check of qam/recipes/z3_copies.py (H241, H242, H245; round v4.10.0-r76).
   Product as in k457b/k458b (Cayley-Dickson (a,b)(c,d) = (ac - conj(d) b, da + b conj(c))).
   Run: wolframscript -file qam/recipes/checks/z3_copies_gegenprobe.wl > qam/recipes/checks/z3_copies_gegenprobe_out.txt *)
cj[x_] := Join[{First[x]}, -Rest[x]];
ml[x_, y_] := If[Length[x] == 1, x y,
  Module[{h = Length[x]/2, p, q, r, s},
   p = x[[;; h]]; q = x[[h + 1 ;;]]; r = y[[;; h]]; s = y[[h + 1 ;;]];
   Join[ml[p, r] - ml[cj[s], q], ml[s, p] + ml[q, cj[r]]]]];
e[k_] := UnitVector[8, k + 1];
uu[t_, x_] := Join[Cos[t] x, Sin[t] x];

(* 1. Product rule H241, symbolic in a, b and general imaginary p, q *)
pp = Join[{0}, Array[P, 7]]; qq = Join[{0}, Array[Q, 7]];
pq = ml[pp, qq]; dt = Rest[pp] . Rest[qq]; cr = ReplacePart[pq, 1 -> 0];
rest = Union[Simplify[TrigExpand[ml[uu[a, pp], uu[b, qq]] -
     (-dt (Cos[b - a] UnitVector[16, 1] + Sin[b - a] UnitVector[16, 9]) + uu[-(a + b), cr])]]];
Print["1. product rule residual (symbolic): ", rest];

(* copy table: copy g has phase 2 Pi g/3, copies are read mod Pi *)
copyOf[t_] := First[Select[{0, 1, 2}, Simplify[Sin[t - 2 Pi #/3]] == 0 &]];
tab = Table[{g1, g2, copyOf[-(2 Pi g1/3 + 2 Pi g2/3)]}, {g1, 0, 2}, {g2, 0, 2}];
Print["   copy table {g1, g2, g_product}: ", Flatten[tab, 1]];
Print["   charge g1+g2+g3 = 0 mod 3 for all: ", AllTrue[Flatten[tab, 1], Mod[Total[#], 3] == 0 &]];
Print["   e8 parts sin(beta-alpha) for copies: ", Union[Flatten[Table[Sin[2 Pi (g2 - g1)/3], {g1, 0, 2}, {g2, 0, 2}]]]];

(* 2. Copy closure H242: exact residue of span{1, K1, K2, K3}, K_k = u_(a_k)(e_k), e3 = e1 e2 *)
Print["2. e1 e2 = e3: ", ml[e[1], e[2]] == e[3]];
residExact[al_List] := Module[{S, Pm, vals},
   S = {UnitVector[16, 1], uu[al[[1]], e[1]], uu[al[[2]], e[2]], uu[al[[3]], e[3]]};
   Pm = Transpose[S] . S;
   vals = Union[Flatten[Table[With[{z = ml[S[[i]], S[[j]]]}, FullSimplify[(z - Pm . z) . (z - Pm . z)]], {i, 4}, {j, 4}]]];
   Last[SortBy[vals, N]]];
rows = Table[{g, residExact[2 Pi g/3]}, {g, Tuples[{0, 1, 2}, 3]}];
closed = Select[rows, #[[2]] == 0 &][[All, 1]];
Print["   closing assignments: ", closed];
Print["   count: ", Length[closed], " of 27; equal to g1+g2+g3 = 0 mod 3: ",
  closed == Select[Tuples[{0, 1, 2}, 3], Mod[Total[#], 3] == 0 &]];
Print["   squared residues of the open assignments: ", Union[Select[rows, #[[2]] =!= 0 &][[All, 2]]]];
Print["   residue^2 for phases {Pi/6, 0, 0}: ", residExact[{Pi/6, 0, 0}], ";  sin^2(Pi/6) = ", Sin[Pi/6]^2];
Print["   common phase Pi/3 closes: ", residExact[{Pi/3, Pi/3, Pi/3}] == 0];
Print["   general: residue^2 - sin^2(sum) at {Pi/6, -Pi/2, 2Pi/3}: ", FullSimplify[residExact[{Pi/6, -Pi/2, 2 Pi/3}] - Sin[Pi/6 - Pi/2 + 2 Pi/3]^2]];

(* 3. H245: reflection and validity ranges on the fundamental domain [0, Pi/3] *)
roots[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
b2[d_] := Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2;
Print["3. cos 3(Pi/3 - d) + cos 3d = ", Simplify[Cos[3 (Pi/3 - d)] + Cos[3 d]]];
Print["   roots(d + Pi/3) vs 2 - roots(d), sorted at d = 1/5: ",
  Sort[N[roots[1/5 + Pi/3], 20]] - Sort[N[2 - roots[1/5], 20]]];
Print["   all roots >= 0 on [0, Pi/3]: ", Reduce[And @@ (# >= 0 & /@ roots[d]) && 0 <= d <= Pi/3, d]];
Print["   b^2 >= 0 on [0, Pi/3]: ", Reduce[b2[d] >= 0 && 0 <= d <= Pi/3, d]];
Print["   roots at Pi/12: ", Simplify[roots[Pi/12]]];
Print["   product of roots - (-1/2 + cos3d/sqrt2): ", FullSimplify[TrigExpand[Times @@ roots[d] - (-1/2 + Cos[3 d]/Sqrt[2])]]];
fund[d_] := Module[{x = Mod[d, 2 Pi/3]}, If[x > Pi/3, 2 Pi/3 - x, x]];
cases = {{Pi/12, "Im"}, {Pi/6, "Im"}, {Pi/6, "Re"}, {Pi/4, "Re"}, {-Pi/12, "Im"}, {0, "Re"}};
Do[Module[{d = fund[c[[1]]], m, ok},
   m = Pi/3 - d;
   ok[x_] := If[c[[2]] == "Im", AllTrue[roots[x], FullSimplify[# >= 0] &], FullSimplify[b2[x] >= 0]];
   Print["   delta = ", c[[1]], " (", c[[2]], "): fundamental ", d, ", mirror ", m, ", sign cos3d ", Sign[Cos[3 d]],
     ", mirror sign ", Sign[Cos[3 m]], ", given admissible ", ok[d], ", mirror admissible ", ok[m]]], {c, cases}];
