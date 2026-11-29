(* k505b (Test H288): Gegenprobe, exakt. Wandprodukt (a,b)(c,d) = (ac + g conj(d) b, d a + b conj(c)), Vorzeichenfolge innen zuerst. *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_, gs_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
    a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, c, in] + g*mul[cj[d], b, in], mul[d, a, in] + mul[b, cj[c], in]]]];
ops[gs_] := Module[{n = 2^Length[gs], e},
   e = IdentityMatrix[n];
   {Table[Transpose[Table[mul[e[[i]], e[[k]], gs], {k, n}]], {i, n}],
    Table[Transpose[Table[mul[e[[k]], e[[i]], gs], {k, n}]], {i, n}]}];
cm[a_, b_] := a . b - b . a;

(* Teil A: Sedenionen *)
{l, r} = ops[{-1, -1, -1, -1}]; id = IdentityMatrix[16];
l8 = l[[9]]; r8 = r[[9]]; jj = Inverse[l8] . r8; gg = -l8/2 - r8; g1 = id/2 + jj; p0 = ArcTanh[1/2];
ex = Cosh[p0]*id + Sinh[p0]*jj;
pr["A  J^2 = 1: ", jj . jj === id, "; [J, L(e8)] = 0: ", cm[jj, l8] === 0*id, "; G = -L(e8)(1/2 + J): ", gg === -l8 . g1,
   "; J = -G^2 - 5/4: ", jj === -gg . gg - 5/4*id];
pr["A  exp(p0 J) = cosh p0 + J sinh p0 (J^2 = 1); g - (Sqrt[3]/2) J exp(p0 J) = 0: ",
   Simplify[g1 - Sqrt[3]/2*jj . ex] === 0*id, "; J g = 1 + J/2: ", jj . g1 === id + jj/2];
pr["A  p0 = ArcTanh[1/2] = Log[3]/2: ", FullSimplify[p0 - Log[3]/2] === 0, "; Tanh, Sech, Exp[-p0], Cosh[2p0], Sinh[2p0] = ",
   FullSimplify[{Tanh[p0], Sech[p0], Exp[-p0], Cosh[2 p0], Sinh[2 p0]}], "; Gudermann = ", FullSimplify[ArcSin[Tanh[p0]]],
   "; Tan[Pi/12] - Tanh[p0/2] = ", FullSimplify[Tan[Pi/12] - Tanh[p0/2]]];
cc = (id + jj)/2;
pr["A  Rang C, 1-C = ", MatrixRank[cc], ", ", MatrixRank[id - cc], "; Eigenwerte g: ", Tally[Eigenvalues[g1]],
   "; Eigenwerte G: ", Tally[Eigenvalues[gg]]];
pr["A  Nachtrag: -G^2 = 2C + 1/4: ", -gg . gg === 2 cc + id/4, "; Hand getauscht -(L + R/2) = -L(e8) J g: ", -(l8 + r8/2) === -l8 . jj . g1];
pr["A  k395: Fixpunkte von b -> 2b^2 - 2b + 1: ", b /. Solve[2 b^2 - 2 b + 1 == b, b], "; Steigung bei 1/2: ", (4 b - 2) /. b -> 1/2];

(* Teil B: Gewichte (a, b) aus [aL(e) + bR(e), L(e_i)] = L(e_i'), exakt *)
teilB[gs_] := Module[{n = 2^Length[gs], h, ll, rr, eq, sol, gab, s2, a, b},
   h = n/2; {ll, rr} = ops[gs];
   eq = Flatten[Table[cm[a*ll[[h + 1]] + b*rr[[h + 1]], ll[[i + 1]]] - ll[[h + i + 1]], {i, 1, h - 1}]];
   sol = Solve[Thread[eq == 0], {a, b}];
   If[sol === {}, Return[{gs, "keine Loesung"}]];
   gab = (a*ll[[h + 1]] + b*rr[[h + 1]]) /. First[sol];
   s2 = Union[Table[Module[{c2 = cm[gab, ll[[h + i + 1]]]}, Which[c2 === ll[[i + 1]], 1, c2 === -ll[[i + 1]], -1, True, "?"]], {i, 1, h - 1}]];
   {gs, mul[UnitVector[n, h + 1], UnitVector[n, h + 1], gs][[1]], {a, b} /. First[sol], cm[gab, ll[[h + 1]]] === 0*gab, s2,
    If[FreeQ[{a, b} /. First[sol], a | b], Sort[Tally[Eigenvalues[gab]]], "b frei"]}];
pr["B  Spalten: Muster | e^2 | (a, b) | [G, L(e)] = 0 | zweite Ordnung | Spektrum"];
Do[pr["B  ", teilB[gs]], {gs, Tuples[{-1, 1}, 2]}];
Do[pr["B  ", teilB[gs]], {gs, Tuples[{-1, 1}, 3]}];
Do[pr["B  ", teilB[gs]], {gs, {{-1, -1, -1, -1}, {-1, -1, -1, 1}, {1, -1, 1, -1}, {-1, 1, 1, 1}, {1, 1, 1, 1}}}];

(* Teil C: geschlossene Loesungen *)
pr["C  glatt (k+1)/2, w = 2: q = 2^(-gamma/2), 2 q^2/(1-q) = 1: q = ", q /. Solve[2 q^2/(1 - q) == 1 && q > 0, q], " => gamma = 2, b = 1/2, x = 1/3"];
gl = g /. FindRoot[NSum[2^(1 - g*Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 30] == 1, {g, 1.86}, WorkingPrecision -> 25];
pr["C  Casimir, w = 2: gamma_L = ", N[gl, 12], ", 1/gamma_L = ", N[1/gl, 12], ", beta_sym = ", N[Sqrt[(gl - 1)/(gl + 1)], 12]];
pr["C  Dirac-Kreis w = 2: 2q/(1-q^2) = 1: q = ", q /. Solve[2 q/(1 - q^2) == 1 && q > 0, q], ", gamma = ", N[-Log2[Sqrt[2] - 1], 10]];
pr["C  aequidistant d = 1/4, w = 1: gamma = ", N[g /. FindRoot[2^(-g)/(1 - 2^(-g/4)) == 1, {g, 1.8}, WorkingPrecision -> 20], 10]];
StringRiffle[out, "\n"]
