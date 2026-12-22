(* k904b - Gegenprobe zu k904 (H629) in Wolfram. Ausgefuehrt ueber mcp__Wolfram__WolframLanguageEvaluator in vier
   zustandslosen Aufrufen (Teil 1: a und gamma; Teil 2: b; Teil 3: c, A1/A3; Teil 4: c, A2).
   Die Zufallskontrolle wird nicht in Wolfram gerechnet. *)

(* ===== Aufruf 1: Teil a und gamma ===== *)
t0 = -2 ArcTan[3/Sqrt[2]]; c = t0/(2 Pi);
fm[x_] := ToString[NumberForm[x, {25, 20}, ExponentFunction -> (Null &)]];
Print["cos_tau0 = ", RootReduce[Cos[t0] // TrigExpand]];
Print["tau0 = ", N[t0, 25]]; Print["c = ", N[c, 25]];
Do[Print["beta_k", k, "_s", If[s == 1, "p", "m"], " = ", N[2/(k + s c), 20], "  beta<1: ", Reduce[2/(k + s c) < 1] === True || FullSimplify[2/(k + s c) < 1]], {s, {1, -1}}, {k, 1, 8}];
Print["Bounds: ", FullSimplify[{-1/2 < c < -1/4, Element[c, Rationals] === False}], "  Element[ArcCos[-7/11]/Pi, Algebraics]: ", Element[ArcCos[-7/11]/Pi, Rationals]];
a[n_] := N[Sqrt[n/2 (n/2 + 1)], 45];
ar = Table[a[n], {n, 2000}];
gM = g /. FindRoot[2 Total[Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 35];
gP = g /. FindRoot[Total[Range[2, 2001] Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 35];
gT = g /. FindRoot[2 Exp[-2 Pi g ar[[1]]] == 1, {g, 0.13}, WorkingPrecision -> 35];
Print["gamma_T = ", N[gT, 25]]; Print["gamma_M = ", N[gM, 25]]; Print["gamma_P = ", N[gP, 25]];

(* ===== Aufruf 2: Teil b, exakt ===== *)
c1 = Sqrt[2/11]; v = Sqrt[(1 + c1)/2] + I Sqrt[(1 - c1)/2]; (* v = Exp[I ArcTan[3/Sqrt[2]]/2] = Exp[-I t0/4] *)
Print["check v^4 = Exp[-I t0]: ", RootReduce[v^4 - (-7/11 + I 6 Sqrt[2]/11)]];
ms[j2_] := Table[j2/2 - i, {i, 0, j2}];
ent[m_, A_, B_] := ent[m, A, B] = RootReduce[Exp[-I m A Pi] v^(4 m B)];
diag[j2_, A_, B_] := ent[#, A, B] & /@ ms[j2];
eq[x_, y_] := eq[x, y] = TrueQ[RootReduce[x - y] == 0];
var = {Function[{k, s, mu, nu}, {2 k + mu, s (1 - nu)}], Function[{k, s, mu, nu}, {2 (2 k + mu), 2 s (1 - nu)}], Function[{k, s, mu, nu}, {2 k + mu, s (1 - nu)}], Function[{k, s, mu, nu}, {4 k + mu, 2 s (1 - nu)}], Function[{k, s, mu, nu}, {k + mu, s (1 - nu)/2}]};
condE[j2_, A_, B_] := AllTrue[diag[j2, A, B], eq[#, 1] &];
condP[j2_, A_, B_] := With[{d = diag[j2, A, B]}, AllTrue[d, eq[#, d[[1]]] &]];
condG[j2_, A_, B_] := With[{d = diag[j2, A, B]}, AnyTrue[Range[0, 3], Function[r, And @@ MapThread[eq, {d, diag[j2, r, 0]}]]]];
(* Paarraum, Spin 1/2, k820-Basis *)
ig = {{0, 1}, {-1, 0}}; C0 = {1, 1}/Sqrt[2]; A0 = {1, -1}/Sqrt[2]; W = Transpose[{Flatten[KroneckerProduct[C0, C0]], Flatten[KroneckerProduct[A0, A0]]}];
pair[A_, B_] := pair[A, B] = Module[{w, cs, sn, d2, HH, M2, inv}, w = ent[-1/2, A, B]; (* w = Exp[I theta/2] *) cs = (w + 1/w)/2; sn = (w - 1/w)/(2 I); d2 = cs IdentityMatrix[2] - sn ig; HH = KroneckerProduct[d2, d2]; M2 = RootReduce[Transpose[W] . HH . W]; inv = AllTrue[Flatten[RootReduce[HH . W - W . M2]], # === 0 &]; {inv && M2 === IdentityMatrix[2], inv && M2[[1, 2]] === 0 && M2[[2, 1]] === 0 && M2[[1, 1]] === M2[[2, 2]], inv && (M2 === IdentityMatrix[2] || M2 === {{0, 1}, {1, 0}}), inv}];
cols = Flatten[Table[{mu, nu}, {mu, {0, 1, -1}}, {nu, {0, 1}}], 1];
res = Association[];
Do[Do[res[{j2, i, cn, mu, nu, s}] = Select[Range[8], Function[k, Module[{ab = var[[i]][k, s, mu, nu]}, {condE, condP, condG}[[cn]][j2, ab[[1]], ab[[2]]]]]], {cn, 3}];
  If[j2 == 1, Do[res[{1, i, 3 + p, mu, nu, s}] = Select[Range[8], Function[k, Module[{ab = var[[i]][k, s, mu, nu]}, pair[ab[[1]], ab[[2]]][[p]]]]], {p, 4}]],
  {j2, 1, 4}, {i, 5}, {mu, {0, 1, -1}}, {nu, {0, 1}}, {s, {1, -1}}];
dep = Select[res, # =!= {} && # =!= Range[8] &];
par = Count[Values[dep], {2, 4, 6, 8} | {1, 3, 5, 7}];
Print["n_b_cases = ", Length[res]]; Print["n_b_dep = ", Length[dep]]; Print["n_b_parity = ", par]; Print["n_b_mod4 = ", Length[dep] - par]; Print["n_b_members = ", Total[Length /@ Values[res]]];
Print["dep_tally = ", Tally[Values[dep]]];
selQ[x_] := With[{k3 = Select[x, # >= 3 &]}, k3 =!= {} && k3 =!= Range[3, 8] && Min[k3] == 4];
sel = Select[Keys[res], #[[6]] == 1 && selQ[res[#]] &];
rob = Select[DeleteDuplicates[#[[1 ;; 3]] & /@ sel], Function[g, AllTrue[cols, selQ[res[Join[g, #, {1}]]] &]]];
Print["n_b_sel = ", Length[sel]]; Print["n_b_robust = ", Length[rob]];
Print["sel (2j,V,cond[1=E,2=P,3=G,4=PairE,5=PairP,6=PairG,7=PairInv],mu,nu,s -> k): ", (# -> res[#]) & /@ sel];
Print["sdiff = ", Count[Keys[res], key_ /; key[[6]] == 1 && res[key] =!= res[Join[key[[1 ;; 5]], {-1}]]]];

(* ===== Aufruf 3: Teil c, A1 und A3 (geschlossene Form) ===== *)
t0 = -2 ArcTan[3/Sqrt[2]]; c = N[t0/(2 Pi), 45];
ar = Table[N[Sqrt[n/2 (n/2 + 1)], 45], {n, 2000}];
gam = <|"T" -> (g /. FindRoot[2 Exp[-2 Pi g ar[[1]]] == 1, {g, 0.13}, WorkingPrecision -> 40]), "M" -> (g /. FindRoot[2 Total[Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 40]), "P" -> (g /. FindRoot[Total[Range[2, 2001] Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 40])|>;
gam = SetPrecision[#, 40] & /@ gam;
F[k_?NumericQ, s_, area_, w_, rng_, ga_] := Module[{D0 = k + s c, e = s c, x, q, S}, x = 2 Pi ga/D0; q = Exp[-x]; S = Exp[-x Abs[e]] + Exp[-x (1 + e)]/(1 - q); If[rng == "Z", S += Exp[-x (1 - e)]/(1 - q)]; If[area == "A3", S *= Exp[-Pi ga]]; w S - 1];
Do[Module[{lo, hi, rs, ga = gam[gn], key},
  key = "kstar_s" <> If[s == 1, "p", "m"] <> "_" <> area <> "_g" <> ToString[w] <> "_" <> rng <> "_" <> gn;
  lo = F[1/2, s, area, w, rng, ga]; hi = F[12, s, area, w, rng, ga];
  If[Sign[N[lo]] == Sign[N[hi]], Print[key, " : no root, F(0.5)=", N[lo, 5], " F(12)=", N[hi, 5]],
   rs = {k /. FindRoot[F[k, s, area, w, rng, ga], {k, 1/2, 12}, Method -> "Brent", WorkingPrecision -> 30, MaxIterations -> 200]};
   AppendTo[rs, k /. FindRoot[F[k, s, area, w, rng, ga], {k, N[rs[[1]] - 1/20, 30], N[rs[[1]] + 1/10, 30]}, WorkingPrecision -> 30, MaxIterations -> 100]];
   AppendTo[rs, k /. FindRoot[F[k, s, area, w, rng, ga], {k, N[rs[[1]] + 3/20, 30]}, WorkingPrecision -> 30, MaxIterations -> 100]];
   Print[key, " = ", N[rs[[1]], 22], "  spread=", ScientificForm[N[Max[rs] - Min[rs]], 2]]]],
 {s, {1, -1}}, {area, {"A1", "A3"}}, {w, {1, 2}}, {rng, {"Z", "N0"}}, {gn, {"T", "M", "P"}}]

(* ===== Aufruf 4: Teil c, A2 (abgeschnitten) ===== *)
t0 = -2 ArcTan[3/Sqrt[2]]; c = N[t0/(2 Pi), 45];
ar = Table[N[Sqrt[n/2 (n/2 + 1)], 45], {n, 2000}];
gam = <|"T" -> (g /. FindRoot[2 Exp[-2 Pi g ar[[1]]] == 1, {g, 0.13}, WorkingPrecision -> 40]), "M" -> (g /. FindRoot[2 Total[Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 40]), "P" -> (g /. FindRoot[Total[Range[2, 2001] Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 40])|>;
gam = SetPrecision[#, 40] & /@ gam;
F[k_?NumericQ, s_, w_, rng_, ga_] := Module[{D0 = k + s c, e = s c, y, nn, n, S}, y = SetPrecision[2 Pi ga, 40]; nn = Ceiling[80 D0/y] + 2; n = Range[0, nn - 1]; S = With[{nu = Abs[n + e]/D0}, Total[Exp[-y Sqrt[nu (nu + 1)]]]]; If[rng == "Z", S += With[{nu = Abs[-Range[1, nn - 1] + e]/D0}, Total[Exp[-y Sqrt[nu (nu + 1)]]]]]; w S - 1];
Do[Module[{lo, hi, rs, ga = gam[gn], key},
  key = "kstar_s" <> If[s == 1, "p", "m"] <> "_A2_g" <> ToString[w] <> "_" <> rng <> "_" <> gn;
  lo = F[1/2, s, w, rng, ga]; hi = F[12, s, w, rng, ga];
  If[Sign[N[lo]] == Sign[N[hi]], Print[key, " : no root, F(0.5)=", N[lo, 5], " F(12)=", N[hi, 5]],
   rs = {k /. FindRoot[F[k, s, w, rng, ga], {k, 1/2, 12}, Method -> "Brent", WorkingPrecision -> 30, MaxIterations -> 100]};
   AppendTo[rs, k /. FindRoot[F[k, s, w, rng, ga], {k, N[rs[[1]] - 1/20, 30], N[rs[[1]] + 1/10, 30]}, WorkingPrecision -> 30, MaxIterations -> 100]];
   Print[key, " = ", N[rs[[1]], 22], "  spread=", ScientificForm[N[Max[rs] - Min[rs]], 2]]]],
 {s, {1, -1}}, {w, {1, 2}}, {rng, {"Z", "N0"}}, {gn, {"T", "M", "P"}}]
