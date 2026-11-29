(* k495b: unabhaengige Gegenprobe zu H278 (Wolfram Language, exakt). Teil B/C in 2x2-Matrizen (G wirkt auf M2 als psi -> -1/2 X.psi - psi.X), Teil A/D mit dem Wandprodukt. *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
cj[x_] := If[Length[x] == 1, x, With[{h = Length[x]/2}, Join[cj[x[[;; h]]], -x[[h + 1 ;;]]]]];
mu[x_, y_, gs_] := If[Length[x] == 1, {x[[1]] y[[1]]},
   With[{h = Length[x]/2, g = Last[gs], r = Most[gs]},
    With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
     Join[mu[a, c, r] + g mu[cj[d], b, r], mu[d, a, r] + mu[b, cj[c], r]]]]];
e[n_, kk_] := UnitVector[n, kk + 1];
lm[uu_, gs_] := Transpose[Table[mu[uu, e[Length[uu], kk], gs], {kk, 0, Length[uu] - 1}]];
rm[uu_, gs_] := Transpose[Table[mu[e[Length[uu], kk], uu, gs], {kk, 0, Length[uu] - 1}]];
gm[uu_, gs_] := -lm[uu, gs]/2 - rm[uu, gs];
(* Teil A *)
g4 = {-1, -1, -1, -1}; G = gm[e[16, 8], g4]; Jm = -lm[e[16, 8], g4] . rm[e[16, 8], g4];
pr["A G + G^T = ", Union[Flatten[G + Transpose[G]]], ";  (G^2+9/4)(G^2+1/4) = ", Union[Flatten[(G . G + 9/4 IdentityMatrix[16]) . (G . G + 1/4 IdentityMatrix[16])]], ", Raenge der Faktoren ", {MatrixRank[G . G + 9/4 IdentityMatrix[16]], MatrixRank[G . G + 1/4 IdentityMatrix[16]]}, ";  Eigenwerte (Tally): ", Tally[Eigenvalues[G]]];
pr["A J + G^2 + 5/4 = ", Union[Flatten[Jm + G . G + 5/4 IdentityMatrix[16]]], ";  Spur J = ", Tr[Jm]];
kom = NullSpace[KroneckerProduct[IdentityMatrix[16], G] - KroneckerProduct[Transpose[G], IdentityMatrix[16]]];
komM = Transpose[ArrayReshape[#, {16, 16}]] & /@ kom;
pr["A Kommutant: Dimension ", Length[kom], ", Rest ", Union[Flatten[Table[G . X - X . G, {X, komM}]]], ";  J-ungerader Teil: Rang ", MatrixRank[Flatten[(# - Jm . # . Jm)/2] & /@ komM]];
(* Teil B, C in 2x2 *)
id = IdentityMatrix[2]; j = {{1, 0}, {0, -1}}; i = {{0, -1}, {1, 0}}; k = j . i;
ep = (id + j)/2; em = (id - j)/2; np = em . i . ep; nm = ep . i . em;
gg[X_][p_] := -X . p/2 - p . X;
pr["B G_i auf 1, i, j, k relativ zu i.psi: ", Table[Simplify[gg[i][p] . Inverse[i . p]], {p, {id, i, j, k}}] /. {(c_) id -> c}];
pr["B Ad(i): i e+ i^-1 - e- = ", i . ep . Inverse[i] - em, ";  i G_i(psi) i^-1 - G_i(i psi i^-1) = ", Simplify[i . gg[i][{{a, b}, {c, d}}] . Inverse[i] - gg[i][i . {{a, b}, {c, d}} . Inverse[i]]]];
pr["B Ad(k): k G_i(psi) k^-1 + G_i(k psi k^-1) = ", Simplify[k . gg[i][{{a, b}, {c, d}}] . Inverse[k] + gg[i][k . {{a, b}, {c, d}} . Inverse[k]]]];
fl = MatrixExp[-t i/2] . ep . MatrixExp[-t i];
pr["B Fluss exp(tG_i) e+ = ", FullSimplify[fl], ";  n+-Anteil/e+-Anteil = ", FullSimplify[fl[[2, 1]]/fl[[1, 1]]], ";  n--Anteil/e+-Anteil = ", FullSimplify[-fl[[1, 2]]/fl[[1, 1]]]];
pr["C G_j auf e+, e-, n+, n-: ", {gg[j][ep] + 3/2 ep, gg[j][em] - 3/2 em, gg[j][np] + np/2, gg[j][nm] - nm/2}];
pr["C Ad(i): i G_j(psi) i^-1 + G_j(i psi i^-1) = ", Simplify[i . gg[j][{{a, b}, {c, d}}] . Inverse[i] + gg[j][i . {{a, b}, {c, d}} . Inverse[i]]]];
uu = MatrixExp[-t j/2] . (A np + B nm) . MatrixExp[-t j];
pr["C exp(tG_j)(A n+ + B n-) - (A e^(-t/2) n+ + B e^(t/2) n-) = ", FullSimplify[uu - (A Exp[-t/2] np + B Exp[t/2] nm)], ";  u(t)^2 + A B 1 = ", FullSimplify[uu . uu + A B id]];
(* Teil D *)
Do[With[{gs = Append[g12, g3], X = e[8, 4]}, With[{Gx = gm[X, gs], x2 = mu[X, X, gs][[1]]},
    With[{par = Diagonal[lm[X, gs] . rm[X, gs]/x2], sig = DiagonalMatrix[{1, 1, 1, 1, -1, -1, -1, -1}]},
     With[{odd = Flatten[Position[par, -1]]},
      pr["D ", gs, ": X^2 = ", x2, ", Eigenwerte ", Tally[Eigenvalues[Gx]], ";  ungerade Einheiten ", odd - 1, ";  sig G sig + G = ", Union[Flatten[sig . Gx . sig + Gx]]];
      If[g3 == 1,
       With[{vp = NullSpace[Gx - IdentityMatrix[8]/2], vm = NullSpace[Gx + IdentityMatrix[8]/2]},
        pr["   G e+ + 3/2 e+ = ", Union[Gx . ((e[8, 0] + X)/2) + 3/2 (e[8, 0] + X)/2], ";  Eigenraeume +1/2, -1/2: Dimension ", {Length[vp], Length[vm]},
         ";  v^2 fuer allgemeines v darin: ", Union[Expand[mu[{c1, c2, c3} . vp, {c1, c2, c3} . vp, gs]]], ", ", Union[Expand[mu[{c1, c2, c3} . vm, {c1, c2, c3} . vm, gs]]]]]];
      With[{u0 = Sum[cc[q] e[8, q - 1], {q, odd}]},
       pr["   d/dt u^2 bei t = 0 (u (G u) + (G u) u, u ungerade allgemein): ", Union[Expand[mu[u0, Gx . u0, gs] + mu[Gx . u0, u0, gs]]]]]]]]], {g3, {1, -1}}, {g12, Tuples[{1, -1}, 2]}];
(* Teil E *)
p0 = Log[3]/2;
f[r_?NumericQ] := Which[r > 0, Tan[Sqrt[r] p0]/Sqrt[r], r < 0, Tanh[Sqrt[-r] p0]/Sqrt[-r], True, p0];
zs[g_?NumericQ] := NSum[2^(1 - g Sqrt[kk (kk + 2)/3]), {kk, 1, Infinity}, WorkingPrecision -> 40] - 1;
gL = g /. FindRoot[zs[g], {g, 1.8647}, WorkingPrecision -> 30]; bs = Sqrt[(gL - 1)/(gL + 1)];
pr["E beta fuer B/A = -1/3, -3, 1/3, 3: ", N[f /@ {-1/3, -3, 1/3, 3}, 10]];
rhi = r /. FindRoot[f[r] == 549784/10^6, {r, 0.008}, WorkingPrecision -> 20]; rlo = r /. FindRoot[f[r] == 549074/10^6, {r, -0.004}, WorkingPrecision -> 20]; rz = r /. FindRoot[f[r] == bs, {r, 0.002}, WorkingPrecision -> 20];
pr["E e-Falten: ", N[-Log[rhi], 6], ", ", N[-Log[-rlo], 6], ";  Zaehlpostulat t = ", N[-Log[rz], 8]];
pr["E Kontrollen beta - Zaehlpostulat fuer t = Pi, 2 Pi, 3, 6, k Log[3] (k = 1..6): ", N[(f[Exp[-#]] - bs) & /@ Join[{Pi, 2 Pi, 3, 6}, Table[q Log[3], {q, 6}]], 3]];
StringRiffle[out, "\n"]
