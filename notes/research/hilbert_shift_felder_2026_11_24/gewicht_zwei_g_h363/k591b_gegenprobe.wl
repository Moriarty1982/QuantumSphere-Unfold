(* k591b / H363: Gegenprobe in Wolfram Language, exakt. Wandprodukt (a,b)(c,d) = (ac + g conj(d) b, d a + b conj(c)). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
    a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c, in] + g*mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
lr[gs_] := Module[{dim = 2^Length[gs], id, e},
   id = IdentityMatrix[dim]; e = id[[dim/2 + 1]];
   {Transpose[Table[mul[e, id[[j]], gs], {j, dim}]], Transpose[Table[mul[id[[j]], e, gs], {j, dim}]]}];
gmat[gs_, a_, b_] := Module[{l, r}, {l, r} = lr[gs]; a*l + b*r];
(* Teil A: Spektrum von G = -1/2 L - R im Standardmuster *)
Do[Module[{g = gmat[ConstantArray[-1, n], -1/2, -1]},
   Print["Dimension ", 2^n, ": antisymmetrisch ", g + Transpose[g] === 0*g, ", Eigenwerte ", Tally[Eigenvalues[g]]]], {n, 2, 4}];
(* direkte Abzaehlung: Vektorfeld (G x).grad auf harmonischen Polynomen *)
direkt[g_, k_] := Module[{nn = Length[g], xs, mons, exps, c, p, lapEq, ns, basis, dmat, ev, mx},
   xs = Array[x, nn];
   mons = Union[Times @@@ Tuples[xs, k]];
   exps = Exponent[#, xs] & /@ mons;
   c = Array[cc, Length[mons]]; p = c . mons;
   lapEq = If[k >= 2, DeleteCases[Flatten[CoefficientList[Laplacian[p, xs], xs]], 0], {}];
   ns = If[lapEq === {}, IdentityMatrix[Length[mons]], NullSpace[D[lapEq, {c}]]];
   basis = ns . mons;
   dmat = Table[LinearSolve[Transpose[ns],
      Lookup[Association[CoefficientRules[Expand[(g . xs) . D[b, {xs}]], xs]], exps, 0]], {b, basis}];
   ev = Eigenvalues[N[Transpose[dmat], 30]];
   mx = Max[Abs[Im[ev]]];
   {Length[basis], Rationalize[mx, 10^-12], Count[Abs[Im[ev]], v_ /; Abs[v - mx] < 10^-10]}];
Do[Print["Dimension 4, k=", k, ": {dim, groesste Ladung, Vielfachheit} = ", direkt[gmat[{-1, -1}, -1/2, -1], k]], {k, 1, 4}];
Do[Print["Dimension 8, k=", k, ": {dim, groesste Ladung, Vielfachheit} = ", direkt[gmat[{-1, -1, -1}, -1/2, -1], k]], {k, 1, 2}];
(* Teil B: Ladungen fuer a L + b R *)
Do[Print["Dimension ", 2^n, ", (a,b) = ", ab, ": Eigenwerte ", Tally[Eigenvalues[gmat[ConstantArray[-1, n], ab[[1]], ab[[2]]]]]],
  {n, 2, 3}, {ab, {{1, 0}, {0, 1}, {1/2, 1}, {1, 1/2}, {1, 1}, {1/2, -1}, {1, -1}}}];
(* Kontrolle K: Muster *)
Do[Module[{ms = Tuples[{-1, 1}, n], anti},
   anti = Select[ms, (gmat[#, -1/2, -1] + Transpose[gmat[#, -1/2, -1]] === 0*IdentityMatrix[2^n]) &];
   Print["Dimension ", 2^n, ": antisymmetrisch in ", Length[anti], " von ", Length[ms], " Mustern; Spektren ",
    Union[Sort[Eigenvalues[gmat[#, -1/2, -1]]] & /@ anti] // Length, " verschieden; groesste Ladung einfach in allen: ",
    AllTrue[anti, Count[Abs[Eigenvalues[gmat[#, -1/2, -1]]], 3/2] == 2 &]]], {n, 2, 4}];
(* Teil C *)
loese[c_] := Module[{f, g}, f[gg_?NumericQ] := Sum[2*2^(-gg*c[k]), {k, 1, 800}] - 1;
   g /. FindRoot[f[g], {g, 1.5, 2.3}, WorkingPrecision -> 30, Method -> "Secant"]];
Do[Module[{g = loese[s[[2]]]}, Print[s[[1]], ": gamma = ", N[g, 10], ", beta = ", N[Sqrt[(g - 1)/(g + 1)], 10]]],
  {s, {{"S3", Sqrt[# (# + 2)/3] &}, {"S7", Sqrt[# (# + 6)/7] &}, {"S15", Sqrt[# (# + 14)/15] &}, {"c=k", # &}}}];
