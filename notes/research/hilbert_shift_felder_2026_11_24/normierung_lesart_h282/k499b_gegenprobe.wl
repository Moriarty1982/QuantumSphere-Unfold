(* k499b: unabhaengige Gegenprobe zu H282 (Wolfram Language, exakt/symbolisch). Eigene Darstellung: j = sigma_x (Python: j = sigma_z). *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
id = IdentityMatrix[2]; j = {{0, 1}, {1, 0}}; i = {{0, -1}, {1, 0}}; k = j . i;
ep = (id + j)/2; em = (id - j)/2; fp = (id + k)/2; fm = (id - k)/2;
cf[m_] := {(m[[1, 1]] + m[[2, 2]])/2, (m[[2, 1]] - m[[1, 2]])/2, (m[[1, 2]] + m[[2, 1]])/2, (m[[1, 1]] - m[[2, 2]])/2}; (* 1, i, j, k *)
side[psi_, pp_, pm_] := Module[{t = pm . i . pp}, {Tr[pp . psi . pp], Tr[(pm . psi . pp) . Transpose[t]]/Tr[t . Transpose[t]]}];
(* Teil A *)
u = t i + m k; ex = MatrixExp[s u];
tt = Tanh[Sqrt[m^2 - t^2] s]/Sqrt[m^2 - t^2];
pr["A u.u = ", Simplify[u . u], ";  von P k/1 - m T = ", FullSimplify[cf[ex][[4]]/cf[ex][[1]] - m tt]];
sp = side[ex . ep, ep, em]; sm = side[ex . em, em, ep];
pr["A von e+ : Lesart/T = ", FullSimplify[sp[[2]]/sp[[1]]/tt], ";  von e- : Lesart/T = ", FullSimplify[sm[[2]]/sm[[1]]/tt], ";  Summe der Seitenlesarten/(2 T) = ", FullSimplify[(sp[[2]]/sp[[1]] + sm[[2]]/sm[[1]])/(2 tt)], " (Vorzeichen nach der Darstellung; Betrag m)"];
(* E2 *)
psi[p_] := -MatrixExp[-2 p i] . (i + j);
pr["B psi(0).psi(0) = ", psi[0] . psi[0], ";  Koeffizienten psi(p) = ", FullSimplify[cf[psi[p]]]];
x = Pi/12 - 2222220470731/10^13; p0 = Log[3]/2; lo = 549074/10^6; hi = 549784/10^6; mz = 91188/1000; smz = 2/1000; mwm = 803625/10000; smw = 77/10000;
mw[b_] := Module[{g = (1 + b^2)/(1 - b^2)}, {mz g/Sqrt[1 + g^2], (mz g/Sqrt[1 + g^2] - mwm)/Sqrt[smw^2 + (g/Sqrt[1 + g^2] smz)^2]}];
(* von P: geeichte Lesart symbolisch *)
rdP[n_][p_, d_] := Module[{lam = cf[psi[p]][[n]], e}, e = MatrixExp[(d/lam) psi[p]]; cf[e][[n]]/cf[e][[1]]];
pr["B von P i/1 - Tanh[d Tan[2p]]/Tan[2p] = ", FullSimplify[rdP[2][p, d] - Tanh[d Tan[2 p]]/Tan[2 p], 0 < p < Pi/8 && d > 0], ";  j/1: ", FullSimplify[rdP[3][p, d] - Tanh[d Tan[2 p]]/Tan[2 p], 0 < p < Pi/8 && d > 0]];
pr["B von P bei phi = 0: i/1 = ", Simplify[rdP[2][0, d]], ", j/1 = ", Simplify[rdP[3][0, d]], ";  k-Anteil von psi(0): ", cf[psi[0]][[4]]];
rdS[pp_, pm_][p_, d_] := Module[{lam, e, r}, lam = side[psi[p] . pp, pp, pm][[2]]; e = MatrixExp[(d/lam) psi[p]] . pp; r = side[e, pp, pm]; {lam, r[[2]]/r[[1]]}];
Do[Module[{lam0 = Simplify[side[psi[0] . s[[2]], s[[2]], s[[3]]][[2]]], lamx = N[side[psi[x] . s[[2]], s[[2]], s[[3]]][[2]], 12]},
   pr["B ", s[[1]], ": Steigung bei 0 = ", lam0, ", Lesart bei phi = 0: ", If[lam0 === 0, "nicht definiert", Simplify[rdS[s[[2]], s[[3]]][0, d][[2]]]], ";  Steigung bei x = ", lamx,
    If[Chop[lamx] =!= 0, StringJoin[", Lesart bei x = ", ToString[N[rdS[s[[2]], s[[3]]][N[x, 40], N[p0, 40]][[2]], 10], InputForm]], ""]]],
  {s, {{"Seite e+ (j)", ep, em}, {"Seite e- (j)", em, ep}, {"Seite f+ (k)", fp, fm}, {"Seite f- (k)", fm, fp}}}];
bP = Tanh[p0 Tan[2 x]]/Tan[2 x]; y = p0 Tan[2 x];
pr["B Zahlen: von P beta = ", N[bP, 10], ", m_W = ", N[mw[bP][[1]], 7], ", z = ", N[mw[bP][[2]], 4], ", im Korridor: ", lo <= bP <= hi, ";  p(1-E^-y)/y = ", N[p0 (1 - Exp[-y])/y, 10], " z = ", N[mw[p0 (1 - Exp[-y])/y][[2]], 4], ", p(E^y-1)/y = ", N[p0 (Exp[y] - 1)/y, 10]];
pr["C N1: ", N[Tanh[p0 Sin[2 x]]/Sin[2 x], 10], ", N2: ", N[Tanh[p0 Tan[x]]/Tan[x], 10], ", N3: ", N[With[{q = Sin[2 x]/Sqrt[1 + Cos[2 x]^2]}, Tanh[p0 q]/q], 10]];
pr["D Fenster von P: |phi| <= ", N[ph /. FindRoot[Tanh[p0 Tan[2 ph]]/Tan[2 ph] == lo, {ph, 3/100}, WorkingPrecision -> 25], 8], ";  Seite, erste Ordnung: phi aus p(1-E^-y)/y = lo: ", N[ph /. FindRoot[With[{yy = p0 Tan[2 ph]}, p0 (1 - Exp[-yy])/yy] == lo, {ph, 1/1000}, WorkingPrecision -> 25], 8], ", = hi: ", N[ph /. FindRoot[With[{yy = p0 Tan[2 ph]}, p0 (1 - Exp[-yy])/yy] == hi, {ph, -1/1000}, WorkingPrecision -> 25], 8]];
StringRiffle[out, "\n"]
