(* k911b: Gegenprobe zu k911 (H636) in Wolfram Language. Ausgefuehrt am 22.12.2026 mit dem MCP-Werkzeug
   mcp__Wolfram__WolframLanguageEvaluator in zustandslosen Aufrufen; Aufruf 1 und 2 stehen unten so, wie sie ausgefuehrt wurden.
   Ausgaben: k911b_out.txt.
   Aufruf 0 (verworfen): wie Aufruf 1, aber FindRoot ohne Klammer mit Startwert; traf fuer x_A und x_C eine falsche Wurzel
   (Warnungen und falsche Zeilen stehen auskommentiert in k911b_out.txt).
   Unabhaengig: Modellmatrizen, Zielwerte, Ableitungen, Liste L, Funktionale, Gitterrelationen (LatticeReduce) neu geschrieben.
   NICHT unabhaengig: Konstanten (Massen, gP, beta) wie in Python; die Startwerte der FindRoot in Teil b kommen aus Python;
   die Ziele in Teil d sind die Wolfram-Werte aus Aufruf 1. Der Katalog und die Zufallskontrollen sind nicht nachgerechnet. *)

(* ===================== Aufruf 1: Zielwerte, q*, c2, g(T), Teil a ===================== *)
wp = 50;
me = 51099895/10^8; mmu = 1056583755/10^7; sme = 15/10^11; smmu = 23/10^7;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
e1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
e2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
kap[t_] := 4 Sqrt[2/3] Sin[t/2]; rho[t_] := Sqrt[1 - kap[t]^2/3];
pm[t_] := kap[t] (Cos[-Pi/6 - t/2] e1 + Sin[-Pi/6 - t/2] e2);
mm[t_, xk_] := IdentityMatrix[3] + rho[t]/Sqrt[2] (Exp[I (Pi/12 - xk + 2 Pi/3)] tm + Exp[-I (Pi/12 - xk + 2 Pi/3)] tm . tm) + pm[t];
ev[t_, xk_] := SortBy[Re[Eigenvalues[N[mm[t, xk], wp]]], Abs];
rat[t_, xk_] := Module[{l = ev[t, xk]}, (l[[2]]/l[[1]])^2];
brr[d_?NumericQ] := Module[{m = Sort[N[(1 + Sqrt[2] Cos[SetPrecision[d, wp] + 2 Pi {0, 1, 2}/3])^2, wp]]}, m[[2]]/m[[1]]];
xAof[a_, b_] := Pi/12 - (d /. FindRoot[brr[d] == b/a, {d, 21/100, 23/100}, Method -> "Brent", WorkingPrecision -> 40, AccuracyGoal -> 32, PrecisionGoal -> 32, MaxIterations -> 200]);
fC[t_?NumericQ, xa_, r_] := rat[xa, SetPrecision[t, wp]]/r - 1;
fS[t_?NumericQ, r_] := rat[SetPrecision[t, wp], SetPrecision[t, wp]]/r - 1;
xCof[a_, b_] := Module[{xa = N[xAof[a, b], wp]}, t /. FindRoot[fC[t, xa, b/a], {t, 39/1000, 43/1000}, Method -> "Brent", WorkingPrecision -> 40, AccuracyGoal -> 32, PrecisionGoal -> 32, MaxIterations -> 200]];
xSof[a_, b_] := t /. FindRoot[fS[t, b/a], {t, 39/1000, 43/1000}, Method -> "Brent", WorkingPrecision -> 40, AccuracyGoal -> 32, PrecisionGoal -> 32, MaxIterations -> 200];
fs = {xAof, xCof, xSof};
tg = Table[N[f[me, mmu], 40], {f, fs}];
sg = Table[Sqrt[((f[me + sme, mmu] - f[me - sme, mmu])/2)^2 + ((f[me, mmu + smmu] - f[me, mmu - smmu])/2)^2], {f, fs}];
tn = {"xA", "xC", "xS"};
sfmt[v_, n_] := Module[{m, ex}, {m, ex} = MantissaExponent[N[v, wp]]; ToString[NumberForm[N[10 m, n], n, ExponentFunction -> (Null &)]] <> "e" <> ToString[ex - 1]];
Do[Print["Z_", tn[[k]], " = ", sfmt[tg[[k]], 30]]; Print["SIG_", tn[[k]], " = ", sfmt[sg[[k]], 20]], {k, 3}];
lst = {Cos[x], Sin[x], Cos[x + Pi/4], Sin[x + Pi/4], Cos[Pi/12 - x], Sin[Pi/12 - x], Cos[Pi/6 - x], Sin[Pi/6 - x], Cos[2 x], Sin[2 x], Cos[Pi/6 - 2 x], Sin[Pi/6 - 2 x], Cos[Pi/3 - 2 x], Sin[Pi/3 - 2 x], Cos[Pi/4 - 3 x], Sin[Pi/4 - 3 x], Sin[3 x], Cos[3 x], Sin[6 x], Cos[6 x], Sin[12 x], Cos[12 x]};
dl = D[lst, x];
dat = Table[N[dl /. x -> t, wp], {t, tg}];
datp = Table[N[dl /. x -> tg[[k]] + sg[[k]], wp], {k, 3}]; datm = Table[N[dl /. x -> tg[[k]] - sg[[k]], wp], {k, 3}];
p2[i_] := IntegerString[i, 10, 2];
Do[Do[With[{q = -dat[[k, i]]/dat[[k, j]], s = Abs[datp[[k, i]]/datp[[k, j]] - datm[[k, i]]/datm[[k, j]]]/2}, Print["Q_", tn[[k]], "_", p2[i], "_", p2[j], " = ", sfmt[q, 30], "   sq = ", sfmt[s, 20]]], {i, 22}, {j, i + 1, 22}], {k, 3}];
g6[t_] := Module[{l = Abs[ev[t, t]]}, Min[l]/Mean[l]];
nine[t_] := {t, kap[t], 1 - rho[t], 1 - Cos[t] + Sin[t], g6[t], Tan[2 t], Tan[3 t], Sin[3 t], Sin[6 t]};
Do[With[{y = N[nine[tg[[k]]], 40]}, Do[Print["R_", tn[[k]], "_", i, "_", j, " = ", sfmt[y[[i]]/y[[j]], 30]], {i, 9}, {j, i + 1, 9}]], {k, 3}];
gf = {Function[t, t], Function[t, 2 Sin[t/2]], Function[t, Tan[t]], Function[t, Tan[2 t]], Function[t, Tan[3 t]], Function[t, Tan[6 t]], Function[t, 1 - Cos[t] + Sin[t]]};
Do[Print["D_", tn[[k]], "_", i, " = ", sfmt[gf[[i]][tg[[k]]], 30]], {k, 3}, {i, 7}];
(* Teil a exakt *)
Do[Print["a ", i, " ", InputForm[lst[[i]]], " | Nullstellen: ", InputForm[x /. {ToRules[Reduce[lst[[i]] == 0 && 0 <= x <= Pi/12, x, Reals]]} /. x -> {}], " | stationaer: ", InputForm[x /. {ToRules[Reduce[dl[[i]] == 0 && 0 <= x <= Pi/12, x, Reals]]} /. x -> {}]], {i, 22}];

(* ===================== Aufruf 2: Teil b (FindRoot), Teil d1 (LatticeReduce), Raster ===================== *)
wp = 50;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
e1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
e2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
kap[t_] := 4 Sqrt[2/3] Sin[t/2]; rho[t_] := Sqrt[1 - kap[t]^2/3];
mm[t_] := IdentityMatrix[3] + rho[t]/Sqrt[2] (Exp[I (Pi/12 - t + 2 Pi/3)] tm + Exp[-I (Pi/12 - t + 2 Pi/3)] tm . tm) + kap[t] (Cos[-Pi/6 - t/2] e1 + Sin[-Pi/6 - t/2] e2);
nhat[t_] := Module[{l = SortBy[N[1 + Sqrt[2] Cos[Pi/6 - t + 2 Pi {0, 1, 2}/3], wp], Abs], c, b}, c = l[[1]] - 1; b = Sqrt[Max[((l[[2]] - l[[3]])^2 - c^2)/8, 0]]; {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
es[m_] := Module[{v, w, o}, {v, w} = Eigensystem[N[m, wp]]; o = Ordering[Abs[v]]; {Re[v[[o]]], Transpose[(#/Norm[#]) & /@ w[[o]]]}];
mdl[t_] := Module[{tt = SetPrecision[t, wp], lam, ue, nu, un, v, p, s13, s12, s23, j, sd, cd, al, m2, r, m}, m = N[mm[tt], wp]; {lam, ue} = es[m]; {nu, un} = es[nhat[tt]]; v = ConjugateTranspose[ue] . un; p = Abs[v]^2; s13 = p[[1, 3]]; s12 = p[[1, 2]]/(1 - s13); s23 = p[[2, 3]]/(1 - s13);
  j = Im[v[[1, 1]] v[[2, 2]] Conjugate[v[[1, 2]]] Conjugate[v[[2, 1]]]]; sd = j/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
  cd = (p[[2, 1]] - s12 (1 - s23) - (1 - s12) s23 s13)/(2 Sqrt[s12 (1 - s12) s23 (1 - s23) s13]);
  al = Abs[lam]; m2 = Sort[nu^2]; r = rho[tt];
  {{s12, s13, s23, sd, j, al[[1]]/Mean[al], Re[Det[m]]/(Re[Tr[m]]/3)^3, (1 + r^2)/3, (lam[[3]]/lam[[2]])^2, (m2[[2]] - m2[[1]])/(m2[[3]] - m2[[1]])}, cd}];
sfmt[v_, n_] := Module[{m, ex}, If[v == 0, "0", {m, ex} = MantissaExponent[N[v, wp]]; ToString[NumberForm[N[10 m, n], n, ExponentFunction -> (Null &)]] <> "e" <> ToString[ex - 1]]];
h = 10^-12;
dg[t_?NumericQ, i_] := Module[{tt = SetPrecision[t, wp]}, (mdl[tt + h][[1, i]] - mdl[tt - h][[1, i]])/(2 h)];
cdf[t_?NumericQ] := mdl[t][[2]];
root[f_, s_] := t /. FindRoot[f[t], {t, SetPrecision[s - 10^-6, wp], SetPrecision[s + 10^-6, wp]}, Method -> "Secant", WorkingPrecision -> 40, AccuracyGoal -> 18, PrecisionGoal -> 18, MaxIterations -> 100];
pts = {{"g4_1", 4, 0.129206421617}, {"g4_2", 4, 0.214291475927}, {"g5_1", 5, 0.145002182643}, {"g6_1", 6, 0.181025852467}, {"g7_1", 7, 0.181025852456}, {"g9_1", 9, 0.181025852443}};
Do[With[{r = root[Function[t, dg[t, p[[2]]]], p[[3]]]}, Print["B_", p[[1]], " = ", sfmt[r, 20], "   Wert g = ", sfmt[mdl[r][[1, p[[2]]]], 20]]], {p, pts}];
With[{r = root[cdf, 0.214291475935]}, Print["B_g4_3 = ", sfmt[r, 20], "   (cos dCP = 0)"]];
(* Teil d1: LatticeReduce, Ziele = Wolfram-Werte Z_* aus Aufruf 1 *)
tg = {395773407012814720696812773868`30*^-31, 412322865152973218285124581405`30*^-31, 413878046672427741498915592826`30*^-31};
sg = {38775969444001695148`20*^-29, 42326897020557471753`20*^-29, 42865502533367224296`20*^-29};
tn = {"xA", "xC", "xS"};
gf = {Function[t, t], Function[t, 2 Sin[t/2]], Function[t, Tan[t]], Function[t, Tan[2 t]], Function[t, Tan[3 t]], Function[t, Tan[6 t]], Function[t, 1 - Cos[t] + Sin[t]]};
beta = 549405640974529/10^15; al = ArcTan[beta]; ep = ArcTanh[beta]; tau0 = 2 ArcTan[3/Sqrt[2]];
gT = Log[2]/(Pi Sqrt[3]); gM = (1 + beta^2)/(1 - beta^2) gT; gP = 27406685823283/10^14;
bases = {{1, Pi}, {1, Pi, Log[2], Log[3]}, {1, Sqrt[2], Sqrt[3], Sqrt[6]}, {1, beta, beta^2}, {1, al, ep, tau0}, {1, gT, gM, gP}, {1, Pi, al, tau0}};
found = 0;
Do[Do[Do[Module[{g = gf[[i]][tg[[k]]], s, vec, lat, red, sh, co, ht, res, ok}, s = Abs[gf[[i]][tg[[k]] + sg[[k]]] - gf[[i]][tg[[k]] - sg[[k]]]]/2; vec = Prepend[bases[[b]], g]; lat = Table[Append[UnitVector[Length[vec], n], Round[10^9 vec[[n]]]], {n, Length[vec]}]; red = LatticeReduce[lat]; sh = First[SortBy[red, Norm[N[#]] &]]; co = Most[sh]; ht = Max[Abs[co]]; res = If[co[[1]] == 0, "g-Koeffizient 0", sfmt[(g - (-(Rest[co] . Rest[vec])/co[[1]]))/s, 4]]; ok = co[[1]] != 0 && ht <= 12 && Abs[(g + (Rest[co] . Rest[vec])/co[[1]])/s] <= 3;
  Print["d1 ", tn[[k]], " g", i, " Basis", b, " kuerzester Vektor ", InputForm[co], " Hoehe ", ht, " Rest/sigma ", res, " streng ", ok];
  Do[With[{c = Most[r]}, If[c[[1]] != 0 && Max[Abs[c]] <= 12 && Abs[c . vec/c[[1]]/s] <= 3, found++; Print["d1 RELATION ", tn[[k]], " g", i, " Basis", b, " ", InputForm[c], " Hoehe ", Max[Abs[c]], " Rest/sigma ", sfmt[c . vec/c[[1]]/s, 4]]]], {r, red}]], {b, 7}], {i, 7}], {k, 3}];
Print["d1 Zahl gefundener Relationen mit Hoehe <= 12 und |Rest| <= 3 sigma (alle reduzierten Basisvektoren): ", found];
(* Zusatz zu Teil b: unabhaengiges Raster 1/1000, Richtungswechsel je Funktional *)
ts = Range[1, 261]/1000; dat = mdl /@ ts; gg = dat[[All, 1]]; cds = dat[[All, 2]];
Do[With[{d = Differences[gg[[All, i]]]}, Print["Raster g", i, ": Richtungswechsel zwischen t = ", InputForm[N[ts[[#]]] & /@ (Flatten[Position[Most[d] Rest[d], _?Negative, {1}, Heads -> False]] + 1)]]], {i, 10}];
Print["Raster Schnitte, Vorzeichenwechsel (g1-1/3, g3-1/2, cos dCP, g5): ", InputForm[Count[Most[#] Rest[#], _?Negative] & /@ {gg[[All, 1]] - 1/3, gg[[All, 3]] - 1/2, cds, gg[[All, 5]]}]];
Do[Print["W t=", sfmt[ts[[n]], 4], " g", i, " = ", sfmt[gg[[n, i]], 30]], {n, Length[ts]}, {i, 10}];
