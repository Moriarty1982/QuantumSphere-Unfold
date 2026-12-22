(* k905b: Gegenprobe zu k905 (H630) in Wolfram Language, eigener Loesungsweg (FindRoot), kein Monte Carlo.
   Ausgefuehrt am 22.12.2026 mit dem MCP-Werkzeug mcp__Wolfram__WolframLanguageEvaluator in fuenf zustandslosen Aufrufen;
   unten steht jeder Aufruf so, wie er ausgefuehrt wurde. Ausgaben: k905b_out.txt.
   Hinweis Aufruf 1: die linearen z_R (zRlin_*) blieben unausgewertet (rNO ohne ?NumericQ) und sind verworfen; Aufruf 2 ersetzt sie.
   Hinweis Aufruf 3: die in zmc eingesetzten z_R sind die Monte-Carlo-Werte aus Python (nicht aus Aufruf 2, anders als der
   Kommentar im Aufruf sagt); der z_R-Anteil von chi2 ist darum nicht unabhaengig. *)

(* ===================== Aufruf 1: Versaetze, R, Massen, R-Raum-Abstaende ===================== *)
wp = 40;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
mz = {486570161/10^9, 1027181359/10^7, 174624/100};
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
g1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
g2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cm[r_, d_] := N[IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm), wp];
kap[x_] := (2/3) 6 Sqrt[2/3] Sin[x/2];
pert[x_] := N[kap[x] (Cos[-30 Degree - x/2] g1 + Sin[-30 Degree - x/2] g2), wp];
roots[d_] := 1 + Sqrt[2] Cos[d + 2 Pi {0, 1, 2}/3];
rat[d_?NumericQ] := Module[{m = Sort[N[roots[d]^2, wp]]}, m[[1]]/m[[2]]];
xA = Pi/12 - (d /. FindRoot[rat[d] == me/mmu, {d, 2222/10000}, WorkingPrecision -> 30]);
ev[r_?NumericQ, d_?NumericQ, x_] := Sort[Abs[Re[Eigenvalues[cm[r, d] + pert[x]]]]];
fit[x_] := Module[{f1, f2, sol}, f1[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d, x]}, v[[1]]/v[[3]] - Sqrt[me/mtau]]; f2[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d, x]}, v[[2]]/v[[3]] - Sqrt[mmu/mtau]];
  sol = FindRoot[{f1[r, d], f2[r, d]}, {r, 9993/10000, 9993/10000 - 1/10^6}, {d, N[132.6377 Degree, wp], N[132.6378 Degree, wp]}, Method -> "Secant", WorkingPrecision -> 30, AccuracyGoal -> 22, PrecisionGoal -> 22, MaxIterations -> 200]; {r, d} /. sol];
xOf[x_] := Pi/12 - (fit[x][[2]] - 2 Pi/3);
xC = xOf[N[xA, 30]];
xS = FixedPoint[N[xOf[#], 30] &, xC, 30, SameTest -> (Abs[#1 - #2] < 10^-15 &)];
sq = Sqrt[mz];
cand = Table[Module[{sp = sq[[pp]], mu, c}, mu = Total[sp]/3; c = 2/3 Sum[sp[[i]] Exp[-2 Pi I (i - 1)/3], {i, 3}]/mu; N[{Abs[c], Mod[Arg[c], 2 Pi]}, wp]], {pp, Permutations[{1, 2, 3}]}];
xZ = Pi/12 - First[SortBy[cand, Abs[#[[2]] - 2222/10000] &]][[2]];
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
rNO[d_] := Module[{m = Sort[N[roots[d]^2, wp]]}, (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)];
dm31 = 2511/10^6; s12 = 307/1000; s13 = 220/10000; uu = {(1 - s12) (1 - s13), s12 (1 - s13), s13};
Do[Module[{n = v[[1]], x = N[v[[2]], 30], q, mass, m}, q = Sort[N[roots[Pi/6 - x]^2, 30]]; mass = Sqrt[dm31/(q[[3]]^2 - q[[1]]^2)]; m = mass q 1000;
  line["x_" <> n, x]; line["R_" <> n, rNO[Pi/6 - x]]; line["m1_" <> n, m[[1]]]; line["m2_" <> n, m[[2]]]; line["m3_" <> n, m[[3]]]; line["sum_" <> n, Total[m]]; line["mbeta_" <> n, Sqrt[uu . (m^2)]]], {v, {{"A", xA}, {"C", xC}, {"S", xS}, {"Z", xZ}}}];
(* Messdaten-Abstaende, linear *)
xnu[rr_] := Pi/6 - (d /. FindRoot[rNO[d] == rr, {d, N[Pi/12 + 1/1000, wp], N[Pi/6, wp]}, Method -> "Brent", WorkingPrecision -> 30]);
Do[Module[{d21 = 7537/10^8, s21 = 97/10^8, d31 = dd[[2]], s31 = dd[[3]], rr, sr, x0, lin}, rr = d21/d31; sr = rr Sqrt[(s21/d21)^2 + (s31/d31)^2]; x0 = xnu[rr]; lin = (xnu[rr - sr] - xnu[rr + sr])/2;
  Do[line["zRlin_" <> v[[1]] <> "_" <> dd[[1]], (x0 - v[[2]])/lin]; line["zRR_" <> v[[1]] <> "_" <> dd[[1]], (rNO[Pi/6 - N[v[[2]], 30]] - rr)/sr], {v, {{"A", xA}, {"C", xC}, {"S", xS}, {"Z", xZ}}}]], {dd, {{"D1", 2511/10^6, 205/10^7}, {"D2", 2521/10^6, 22/10^6}}}]

(* ===================== Aufruf 2: lineare z_R ===================== *)
wp = 40;
roots[d_] := 1 + Sqrt[2] Cos[d + 2 Pi {0, 1, 2}/3];
rNO[d_?NumericQ] := Module[{m = Sort[N[roots[d]^2, wp]]}, (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)];
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
xnu[rr_?NumericQ] := Pi/6 - (dn /. FindRoot[rNO[dn] == rr, {dn, N[Pi/12 + 1/1000, wp], N[Pi/6, wp]}, Method -> "Brent", WorkingPrecision -> 30]);
(* x_A, x_C, x_S, x_Z: Werte aus dem vorigen Aufruf *)
xs = {{"A", 39577340701281/10^15}, {"C", 41229561986302/10^15}, {"S", 41384816730489/10^15}, {"Z", 40761727851131/10^15}};
Do[Module[{d21 = 7537/10^8, s21 = 97/10^8, d31 = dd[[2]], s31 = dd[[3]], rr, sr, x0, lin}, rr = d21/d31; sr = rr Sqrt[(s21/d21)^2 + (s31/d31)^2]; x0 = xnu[rr]; lin = (xnu[rr - sr] - xnu[rr + sr])/2;
  line["R_" <> dd[[1]], rr]; line["sigma_R_" <> dd[[1]], sr]; line["x_nu_" <> dd[[1]], x0]; line["sigma_x_nu_lin_" <> dd[[1]], lin];
  Do[line["zRlin_" <> v[[1]] <> "_" <> dd[[1]], (x0 - v[[2]])/lin], {v, xs}]], {dd, {{"D1", 2511/10^6, 205/10^7}, {"D2", 2521/10^6, 22/10^6}}}]

(* ===================== Aufruf 3: Teil b, Mischung ===================== *)
wp = 40;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
g1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
g2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cm[r_, d_] := N[IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm), wp];
pert[x_] := N[(2/3) 6 Sqrt[2/3] Sin[x/2] (Cos[-30 Degree - x/2] g1 + Sin[-30 Degree - x/2] g2), wp];
ev[r_?NumericQ, d_?NumericQ, x_] := Sort[Abs[Re[Eigenvalues[cm[r, d] + pert[x]]]]];
fit[x_] := Module[{f1, f2, sol}, f1[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d, x]}, v[[1]]/v[[3]] - Sqrt[me/mtau]]; f2[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d, x]}, v[[2]]/v[[3]] - Sqrt[mmu/mtau]];
  sol = FindRoot[{f1[r, d], f2[r, d]}, {r, 9993/10000, 9993/10000 - 1/10^6}, {d, N[132.6377 Degree, wp], N[132.6378 Degree, wp]}, Method -> "Secant", WorkingPrecision -> 30, AccuracyGoal -> 22, PrecisionGoal -> 22, MaxIterations -> 200]; {r, d} /. sol];
vecs[m_] := Module[{val, vec, o}, {val, vec} = Eigensystem[m]; o = Ordering[Abs[val]]; Transpose[Normalize /@ vec[[o]]]];
nhat[x_] := Module[{l, c, b}, l = SortBy[N[1 + Sqrt[2] Cos[Pi/6 - x + 2 Pi {0, 1, 2}/3], wp], Abs]; c = l[[1]] - 1; b = Sqrt[Max[((l[[2]] - l[[3]])^2 - c^2)/8, 0]]; N[{{1, b, c}, {b, 1, -b}, {c, -b, 1}}, wp]];
angles[v_] := Module[{p2 = Abs[v]^2, a13, a12, a23, jj, c12, c23, cosd, sind}, a13 = p2[[1, 3]]; a12 = p2[[1, 2]]/(1 - a13); a23 = p2[[2, 3]]/(1 - a13);
  jj = Im[v[[1, 1]] v[[2, 2]] Conjugate[v[[1, 2]]] Conjugate[v[[2, 1]]]]; c12 = Sqrt[1 - a12]; c23 = Sqrt[1 - a23];
  cosd = (p2[[2, 1]] - a12 c23^2 - c12^2 a23 a13)/(2 Sqrt[a12 c12^2 a23 c23^2 a13]); sind = jj/(Sqrt[a12 (1 - a12) a23 (1 - a23) a13] (1 - a13));
  {a12, a13, a23, Mod[ArcTan[cosd, sind]/Degree, 360]}];
mix[xp_, xn_] := Module[{rd = fit[xp], ue, un}, ue = vecs[cm[rd[[1]], rd[[2]]] + pert[xp]]; un = vecs[nhat[xn]]; {angles[ConjugateTranspose[ue] . un], rd}];
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
xA = 39577340701281/10^15;
xs = {{"A", 39577340701281/10^15}, {"C", 41229561986302/10^15}, {"S", 41384816730489/10^15}, {"Z", 40761727851131/10^15}};
(* z_R linear gegen D1 aus dem vorigen Aufruf wird unten zu chi2 addiert; MC-sigma nur in Python *)
zmc = {17754116473/10^10, 9997303325/10^10, 9268415757/10^10, 12193446036/10^10};
Do[Module[{res, a, rd, pl, n = xs[[k, 1]] <> f, x = xs[[k, 2]]}, res = If[f == "b1", mix[xA, x], mix[x, x]]; {a, rd} = res;
  pl = {(a[[1]] - 3036/10^4)/(64/10^4), (a[[2]] - 2248/10^5)/(56/10^5), (a[[3]] - 470/10^3)/(17/10^3)};
  line["rho_" <> n, rd[[1]]]; line["de_" <> n, rd[[2]]/Degree]; line["s12_" <> n, a[[1]]]; line["s13_" <> n, a[[2]]]; line["s23_" <> n, a[[3]]]; line["dcp_" <> n, a[[4]]]; line["chi2_" <> n, zmc[[k]]^2 + Total[pl^2]]], {k, 4}, {f, {"b1", "b2"}}]

(* ===================== Aufruf 4: Teil c, 8 Varianten ===================== *)
wp = 40;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
g1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
g2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cmx[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm);
(* exakt: det(C + P) haengt nicht von a ab *)
detsym = FullSimplify[Det[cmx[rr, dd] + kk (Cos[aa] g1 + Sin[aa] g2)], Element[{rr, dd, kk, aa}, Reals]];
Print["detsym = ", InputForm[detsym]];
Print["d(det)/da = ", InputForm[FullSimplify[D[detsym, aa]]]];
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
xA = 39577340701281/10^15;
kapn = (2/3) 6 Sqrt[2/3] Sin[xA/2]; rhok = Sqrt[1 - kapn^2/3];
line["kappa_nu", kapn]; line["rho_nu", rhok];
i = 0;
Do[i++; Module[{a = -a0 Degree - xA/2, r, m}, r = Re[Eigenvalues[N[cmx[rho, Pi/6 - xA] + s kapn (Cos[a] g1 + Sin[a] g2), wp]]]; r = SortBy[r, #^2 &]; m = r^2; line["R_c" <> ToString[i], (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)]; Print["  Wurzeln c", i, ": ", InputForm[N[r, 12]]]], {a0, {30, 60}}, {s, {1, -1}}, {rho, {1, rhok}}]

(* ===================== Aufruf 5: Teil e, K und Phase ===================== *)
wp = 40;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
g1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
g2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cm[r_, d_] := N[IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm), wp];
xA = 39577340701281/10^15;
pert = N[(2/3) 6 Sqrt[2/3] Sin[xA/2] (Cos[-30 Degree - xA/2] g1 + Sin[-30 Degree - xA/2] g2), wp];
ev[r_?NumericQ, d_?NumericQ] := Sort[Abs[Re[Eigenvalues[cm[r, d] + pert]]]];
f1[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d]}, v[[1]]/v[[3]] - Sqrt[me/mtau]];
f2[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d]}, v[[2]]/v[[3]] - Sqrt[mmu/mtau]];
sol = FindRoot[{f1[r, d], f2[r, d]}, {r, 9993/10000, 9993/10000 - 1/10^6}, {d, N[132.6377 Degree, wp], N[132.6378 Degree, wp]}, Method -> "Secant", WorkingPrecision -> 30, AccuracyGoal -> 22, PrecisionGoal -> 22];
{rho, de} = {r, d} /. sol;
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
phaseK[evs_] := Module[{k = Total[evs^2]/Total[evs]^2, cands}, cands = Table[Module[{sp = evs[[pp]], c}, c = 2/3 Sum[sp[[i]] Exp[-2 Pi I (i - 1)/3], {i, 3}]/(Total[sp]/3); N[{Abs[c], Mod[Arg[c], 2 Pi]}, 30]], {pp, Permutations[{1, 2, 3}]}]; {k, First[SortBy[cands, Abs[#[[2]] - 2222/10000] &]][[2]]}];
eM = Re[Eigenvalues[cm[rho, de] + pert]]; eC = Re[Eigenvalues[cm[rho, de]]];
{kM, dM} = phaseK[eM]; {kC, dC} = phaseK[eC];
line["rho", rho]; line["delta_e_deg", de/Degree];
line["K_M_pole", kM]; line["x_M_pole", Pi/12 - dM]; line["K_C_pole", kC]; line["x_C_pole", Pi/12 - dC]
