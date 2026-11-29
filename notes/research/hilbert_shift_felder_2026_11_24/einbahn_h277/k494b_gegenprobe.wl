(* k494b: unabhaengige Gegenprobe zu H277 (Wolfram Language, exakt). Teil A/B in 2x2-Matrizen (eigene Darstellung), Teil C/D mit dem Wandprodukt. *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
id = IdentityMatrix[2]; j = {{1, 0}, {0, -1}}; i = {{0, -1}, {1, 0}}; k = j . i;
ep = (id + j)/2; em = (id - j)/2;
pr["Quadrate j, i, k: ", {j . j, i . i, k . k} /. {id -> 1, -id -> -1}];
np = em . i . ep; nm = ep . i . em;
pr["n+ = e- i e+ = ", np, ", n- = e+ i e- = ", nm, ";  n+ + n- - i = ", np + nm - i, ";  (n+ - n-)^2 = ", (np - nm) . (np - nm)];
u = A np + B nm;
pr["A u^2 + A B 1 = ", Simplify[u . u + A B id]];
psi = MatrixExp[s u] . {1, 0};
pr["A Fluss von R = (1,0): ", FullSimplify[psi, A > 0 && B > 0], ";  Verhaeltnis minus A Tan[Sqrt[A B] s]/Sqrt[A B] = ",
   FullSimplify[psi[[2]]/psi[[1]] - A Tan[Sqrt[A B] s]/Sqrt[A B], A > 0 && B > 0]];
pr["A B = 0: MatrixExp[s A n+].(1,0) = ", MatrixExp[s A np] . {1, 0}];
pr["A e- u e+ - A n+ = ", Simplify[em . u . ep - A np], ";  e+ u e- - B n- = ", Simplify[ep . u . em - B nm]];
pr["G1 Eigenwerte von u: ", Eigenvalues[u]];
pr["G2 (a) j u j - (-u) = ", Simplify[j . u . j + u], ";  (b) k u k = ", Simplify[k . u . k], " = -(B n+ + A n-): ", Simplify[k . u . k + B np + A nm],
   ";  (b') i u i^-1 - (B n+ + A n-) = ", Simplify[i . u . Inverse[i] - (B np + A nm)], ";  k e+ k - e- = ", k . ep . k - em];
pr["G3 u + u^T = ", Simplify[u + Transpose[u]], "  (null nur fuer B = A)"];
pr["G4 Exp[-ArcSinh[1]] - (Sqrt[2]-1) = ", FullSimplify[Exp[-ArcSinh[1]] - (Sqrt[2] - 1)], ", N = ", N[Sqrt[2] - 1, 10]];
pr["G5 (i e+)^2 = ", (i . ep) . (i . ep), ", (k e+)^2 = ", (k . ep) . (k . ep), ";  i e+ - n+ = ", i . ep - np, ";  k e+ + n+ = ", k . ep + np];
pr["G5 (ii) Limit cos(2 p/n)^n, n -> Infinity = ", Limit[Cos[2 p/n]^n, n -> Infinity]];
(* Wandprodukt *)
cj[x_] := If[Length[x] == 1, x, With[{h = Length[x]/2}, Join[cj[x[[;; h]]], -x[[h + 1 ;;]]]]];
mu[x_, y_, gs_] := If[Length[x] == 1, {x[[1]] y[[1]]},
   With[{h = Length[x]/2, g = Last[gs], r = Most[gs]},
    With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
     Join[mu[a, c, r] + g mu[cj[d], b, r], mu[d, a, r] + mu[b, cj[c], r]]]]];
e[n_, kk_] := UnitVector[n, kk + 1];
lm[uu_, gs_] := Transpose[Table[mu[uu, e[Length[uu], kk], gs], {kk, 0, Length[uu] - 1}]];
gs4 = {-1, -1, -1, -1}; us = e[16, 1] + e[16, 10]; L = lm[us, gs4];
pr["C (e1+e10)(e4-e15) = ", Union[mu[us, e[16, 4] - e[16, 15], gs4]], ";  L + L^T = ", Union[Flatten[L + Transpose[L]]], ";  Rang L = ", MatrixRank[L],
   ", Rang L^2 = ", MatrixRank[L . L], ";  Eigenwerte (Tally): ", Tally[Eigenvalues[L]]];
Do[With[{g3 = Append[gs, 1], J = e[8, 4]}, With[{epv = (e[8, 0] + J)/2},
    With[{odd = Select[Range[7], Union[mu[e[8, #], J, g3] + mu[J, e[8, #], g3]] === {0} &]},
     pr["D ", g3, ": J-ungerade ", odd, ";  alle (L_X L_e+)^2 = 0: ",
      AllTrue[odd, Union[Flatten[(lm[e[8, #], g3] . lm[epv, g3]) . (lm[e[8, #], g3] . lm[epv, g3])]] === {0} &]]]]], {gs, Tuples[{1, -1}, 2]}];
p0 = Log[3]/2;
f[r_?NumericQ] := Which[r > 0, Tan[Sqrt[r] p0]/Sqrt[r], r < 0, Tanh[Sqrt[-r] p0]/Sqrt[-r], True, p0];
zs[g_?NumericQ] := NSum[2^(1 - g Sqrt[kk (kk + 2)/3]), {kk, 1, Infinity}, WorkingPrecision -> 40] - 1;
gL = g /. FindRoot[zs[g], {g, 1.8647}, WorkingPrecision -> 30]; bs = Sqrt[(gL - 1)/(gL + 1)];
pr["E B/A-Fenster: ", N[r /. FindRoot[f[r] == 549074/10^6, {r, -0.004}, WorkingPrecision -> 20], 5], " bis ", N[r /. FindRoot[f[r] == 549784/10^6, {r, 0.008}, WorkingPrecision -> 20], 5],
   ";  Zaehlpostulat B/A = ", N[r /. FindRoot[f[r] == bs, {r, 0.002}, WorkingPrecision -> 20], 5], ";  f(1) = ", N[f[1], 10], ", f(-1) = ", N[f[-1], 10]];
StringRiffle[out, "\n"]
