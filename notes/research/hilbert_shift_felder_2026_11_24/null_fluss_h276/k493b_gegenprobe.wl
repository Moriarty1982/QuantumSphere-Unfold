(* k493b: unabhaengige Gegenprobe zu H276 (Wolfram Language, exakt). Ausgabe: k493b_out.txt *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
cj[x_] := If[Length[x] == 1, x, With[{h = Length[x]/2}, Join[cj[x[[;; h]]], -x[[h + 1 ;;]]]]];
mu[x_, y_, gs_] := If[Length[x] == 1, {x[[1]] y[[1]]},
   With[{h = Length[x]/2, g = Last[gs], r = Most[gs]},
    With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
     Join[mu[a, c, r] + g mu[cj[d], b, r], mu[d, a, r] + mu[b, cj[c], r]]]]];
e[n_, k_] := UnitVector[n, k + 1];
lm[u_, gs_] := Transpose[Table[mu[u, e[Length[u], k], gs], {k, 0, Length[u] - 1}]];
(* A: eine Wand *)
pr["A Spiegel: exp(s L_j).1 = ", FullSimplify[ExpToTrig[MatrixExp[s lm[e[2, 1], {1}]] . e[2, 0]]]];
pr["A Verdrehung: exp(s L_i).1 = ", FullSimplify[MatrixExp[s lm[e[2, 1], {-1}]] . e[2, 0]]];
pr["A Woerterbuch: (Cosh[s]-Sinh[s])/(Cosh[s]+Sinh[s]) - Exp[-2s] = ", FullSimplify[(Cosh[s] - Sinh[s])/(Cosh[s] + Sinh[s]) - Exp[-2 s]],
   ";  (1-b)/(1+b) mit b = Tanh[s] minus Exp[-2s] = ", FullSimplify[(1 - Tanh[s])/(1 + Tanh[s]) - Exp[-2 s]]];
pr["A Coth[-Log[b]] - (1+b^2)/(1-b^2) = ", FullSimplify[Coth[-Log[b]] - (1 + b^2)/(1 - b^2), 0 < b < 1]];
(* B: zwei Waende, symbolisch *)
Do[With[{u = {0, c1, c2, c3}},
   pr["B ", gs, ": Quadrate ", Table[mu[e[4, k], e[4, k], gs][[1]], {k, 3}], ";  u^2 = ", Expand[mu[u, u, gs]],
    ";  L_u^2 - (u^2) 1 = ", Union[Flatten[Expand[lm[u, gs] . lm[u, gs] - Expand[mu[u, u, gs]][[1]] IdentityMatrix[4]]]]]],
  {gs, Tuples[{1, -1}, 2]}];
nu = e[4, 1] + e[4, 2];
pr["B Muster {1,-1}, u = e1 + e2: u^2 = ", mu[nu, nu, {1, -1}], ";  MatrixExp[s L_u] - (1 + s L_u) = ",
   Union[Flatten[Simplify[MatrixExp[s lm[nu, {1, -1}]] - IdentityMatrix[4] - s lm[nu, {1, -1}]]]], ";  exp.1 = ", MatrixExp[s lm[nu, {1, -1}]] . e[4, 0]];
nu2 = e[4, 1] + e[4, 3];
pr["B Muster {1,1}, u = e1 + e3 (zwei Spiegel, e3 = e1 e2): u^2 = ", mu[nu2, nu2, {1, 1}], ";  exp.1 = ", MatrixExp[s lm[nu2, {1, 1}]] . e[4, 0]];
(* C: Klassifikation *)
Do[Do[With[{n = 2^nw}, With[{sq = Table[mu[e[n, k], e[n, k], gs][[1]], {k, 1, n - 1}], u = Join[{0}, Array[c, n - 1]]},
     pr["C ", gs, ": #(+1) = ", Count[sq, 1], ", #(-1) = ", Count[sq, -1], ", u^2 skalar: ", Union[Rest[Expand[mu[u, u, gs]]]] === {0},
      ", L_u^2 = u^2: ", Union[Flatten[Expand[lm[u, gs] . lm[u, gs] - Expand[mu[u, u, gs]][[1]] IdentityMatrix[n]]]] === {0}]]],
   {gs, Tuples[{1, -1}, nw]}], {nw, 1, 3}];
(* D: Familie *)
uf = {0, cm, ct, 0};
pr["D u^2 = ", Expand[mu[uf, uf, {1, -1}]]];
psi = FullSimplify[MatrixExp[s lm[uf, {1, -1}]] . e[4, 0], cm > ct > 0];
pr["D exp.1 (cm > ct) = ", psi];
pr["D Verhaeltnis/Richtung minus Tanh[q s]/q mit q = Sqrt[cm^2-ct^2]: ", FullSimplify[psi[[2]]/psi[[1]]/cm - Tanh[Sqrt[cm^2 - ct^2] s]/Sqrt[cm^2 - ct^2], cm > ct > 0]];
pr["D Grenzwert q -> 0 von Tanh[q p]/q = ", Limit[Tanh[q p]/q, q -> 0], ";  Reihe: ", Normal[Series[Tanh[q p]/q, {q, 0, 2}]]];
p0 = Log[3]/2;
rho[q2_?NumericQ] := If[q2 > 0, Tanh[Sqrt[q2] p0]/Sqrt[q2], If[q2 < 0, Tan[Sqrt[-q2] p0]/Sqrt[-q2], p0]];
zs[g_?NumericQ] := NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 40] - 1;
gL = g /. FindRoot[zs[g], {g, 1.8647}, WorkingPrecision -> 30];
bs = Sqrt[(gL - 1)/(gL + 1)];
pr["D Fenster q^2: ", N[x /. FindRoot[rho[x] == 549784/10^6, {x, -0.008}, WorkingPrecision -> 20], 6], " bis ",
   N[x /. FindRoot[rho[x] == 549074/10^6, {x, 0.004}, WorkingPrecision -> 20], 6], ";  Zaehlpostulat q^2 = ", N[x /. FindRoot[rho[x] == bs, {x, -0.002}, WorkingPrecision -> 20], 6]];
(* E *)
pr["E Tanh[p0] = ", Simplify[Tanh[p0]], ", p0 = ", N[p0, 12], ", Tan[p0] = ", N[Tan[p0], 12]];
pr["E beta_sym = ", N[bs, 12], ": -Log = ", N[-Log[bs], 10], ", ArcTan = ", N[ArcTan[bs], 10], ", ArcTanh = ", N[ArcTanh[bs], 10], ", Tanh = ", N[Tanh[bs], 10], ", Tan = ", N[Tan[bs], 10]];
StringRiffle[out, "\n"]
