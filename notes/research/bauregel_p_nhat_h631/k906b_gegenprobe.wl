(* k906b: Gegenprobe zu k906 (H631) in Wolfram Language. Ausgefuehrt am 22.12.2026 mit dem MCP-Werkzeug
   mcp__Wolfram__WolframLanguageEvaluator in drei zustandslosen Aufrufen; unten steht jeder Aufruf so, wie er ausgefuehrt wurde.
   Ausgaben: k906b_out.txt.
   Unabhaengig: L(o) wird aus der Aequivarianz (Zuordnung Z01, Generatoren gt, gs aus k475_out.txt Z. 10) neu bestimmt; der Fit von
   rho, delta_e laeuft ueber Spur(M^2) und det M gegen die Massenwerte (Ast mit drei positiven Eigenwerten), nicht ueber den
   Kleinste-Quadrate-Fit von k525/k905.
   NICHT unabhaengig: sigma_x(MC) in Aufruf 3 und sigma_xV (4 Stellen) sind aus Python uebernommen; die Messwerte sind dieselben.
   Das freie Vorzeichen des Nullraums (Aufruf 1) entspricht lambda = +-1 (Bit s); darum werden beide Vorzeichen geprueft. *)

(* ===================== Aufruf 1: a1, a2, a3 ===================== *)
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}];
do = o[Pi/6 - x] - o[Pi/6];
Print["a1_norm_rest = ", FullSimplify[do . do - 6 Sin[x/2]^2]];
Print["a1_dir_rest = ", FullSimplify[do - 2 Sin[x/2] o[-Pi/3 - x/2]]];
Print["a1_sum = ", FullSimplify[Total[do]]];
(* L aus der Aequivarianz (Zuordnung Z01) neu bestimmt *)
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
jb = {I (u[1, 2] - u[2, 1]), I (u[2, 3] - u[3, 2]), I (u[1, 3] - u[3, 1])};
coords[m_] := Simplify[{m[[1, 2]], m[[2, 3]], m[[1, 3]]}/I];
gt = {{0, 0, -1}, {1, 0, 0}, {0, 1, 0}}; gs = {{1, 0, 0}, {0, 0, -1}, {0, -1, 0}};
Mt = Transpose[coords[gt . # . Transpose[gt]] & /@ jb];
Ms = Transpose[coords[gs . Conjugate[#] . Transpose[gs]] & /@ jb];
sc = Table[If[r == Mod[k + 1, 3], 1, 0], {r, 0, 2}, {k, 0, 2}]; rr = Table[If[r == Mod[-k, 3], 1, 0], {r, 0, 2}, {k, 0, 2}];
dd = Transpose[{{1, -1, 0}/Sqrt[2], {1, 1, -2}/Sqrt[6]}];
lv = Array[l, {3, 2}];
sol = Solve[Flatten[{lv . (Transpose[dd] . sc . dd) - Mt . lv, lv . (Transpose[dd] . rr . dd) - Ms . lv}] == 0 // Thread, Flatten[lv]];
lg = Simplify[lv /. sol[[1]]];
Print["L_frei = ", InputForm[lg]];
free = Variables[lg];
Print["n_frei = ", Length[free]];
l1 = lg /. free[[1]] -> 1;
nrm = Sqrt[Total[Abs[Flatten[Total[(l1 . {1, 0}) jb]]]^2]];
lm = Simplify[2 l1/nrm];
toP[ov_] := Total[(lm . (Transpose[dd] . ov)) jb];
e1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
e2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
kap[t_] := (2/3) 6 Sqrt[2/3] Sin[t/2];
p525 = kap[x] (Cos[-Pi/6 - x/2] e1 + Sin[-Pi/6 - x/2] e2);
Print["a1_P_rest_plus = ", FullSimplify[(2/3) toP[do] - p525]];
Print["a1_P_rest_minus = ", FullSimplify[-(2/3) toP[do] - p525]];
Print["a1_kappa_rest = ", FullSimplify[(2/3) 2 Sqrt[do . do] - kap[x], 0 < x < 1]];
(* a2 *)
os = o[Pi/6 - x]; ls = 1 + Sqrt[2] os;
Print["a2_c_rest = ", FullSimplify[(ls[[2]] - 1) - Sqrt[2] os[[2]]]];
Print["a2_b_rest = ", FullSimplify[((ls[[3]] - ls[[1]])^2 - (ls[[2]] - 1)^2)/8 - ((os[[3]] - os[[1]])^2 - os[[2]]^2)/4]];
Print["a2_min_index = ", Union[Table[First[Ordering[Abs[N[ls /. x -> t]]]], {t, 0, 1/5, 1/2000}]]];
(* a3 *)
pn[t_] := p525 /. x -> t;
xA = 39577340701281/10^15; xC = 41229561986302/10^15;
frob[m_] := Sqrt[Total[Abs[Flatten[m]]^2]];
Print["a3_rel = ", NumberForm[N[frob[pn[xA] - pn[xC]]/frob[pn[xA]], 30], 14]];
Print["a3_angle = ", NumberForm[N[ArcCos[Re[Total[Flatten[Conjugate[pn[xA]] pn[xC]]]]/(frob[pn[xA]] frob[pn[xC]])], 30], 14]];

(* ===================== Aufruf 2: F, Fixpunkt, Raster, F', Zusatz-Fit ===================== *)
wp = 40;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
e1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
e2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm);
kap[t_] := (2/3) 6 Sqrt[2/3] Sin[t/2];
pert[t_] := kap[t] (Cos[-Pi/6 - t/2] e1 + Sin[-Pi/6 - t/2] e2);
(* Loesung ueber die charakteristischen Invarianten: Eigenwerte = 3 sqrt(m)/Sum sqrt(m), alle positiv (Ast des Registers) *)
rv[ms_] := 3 Sqrt[ms]/Total[Sqrt[ms]];
fit[t_?NumericQ, ms_] := Module[{m, f2, f3, tg = rv[ms], sol, r, d, tt = SetPrecision[t, wp]},
  m = N[cm[r, d] + pert[tt], wp];
  f2 = Tr[m . m] - Total[N[tg, wp]^2]; f3 = Det[m] - N[Times @@ tg, wp];
  sol = FindRoot[{f2, f3}, {r, 1}, {d, N[132 Degree, wp]}, WorkingPrecision -> wp, AccuracyGoal -> 30, PrecisionGoal -> 30, MaxIterations -> 100]; {r, d} /. sol];
ff[t_?NumericQ, ms_ : {me, mmu, mtau}] := Pi/12 - (fit[t, ms][[2]] - 2 Pi/3);
rat[d_?NumericQ] := Module[{m = Sort[N[(1 + Sqrt[2] Cos[d + 2 Pi {0, 1, 2}/3])^2, wp]]}, m[[1]]/m[[2]]];
xA = Pi/12 - (d /. FindRoot[rat[d] == me/mmu, {d, 2222/10000}, WorkingPrecision -> wp]);
out[n_, v_] := Print[n <> " = " <> ToString[NumberForm[N[v, 20], 14, ExponentFunction -> (Null &)]]];
out["x_A", xA]; out["x_C", ff[xA]];
(* Probe: Eigenwerte am Fit *)
{r0, d0} = fit[xA, {me, mmu, mtau}];
Print["ev_probe_rest = ", InputForm[N[Max[Abs[Sort[Re[Eigenvalues[N[cm[r0, d0] + pert[SetPrecision[xA, wp]], wp]]]] - Sort[N[rv[{me, mmu, mtau}], wp]]]], 5]]];
xs = x /. FindRoot[ff[x] - x, {x, 4/100, 42/1000}, Method -> "Secant", WorkingPrecision -> 30, AccuracyGoal -> 24, PrecisionGoal -> 24];
out["x_S", xs];
h = 1/10^6;
dF[t_] := (ff[t + h] - ff[t - h])/(2 h);
out["Fp_xS", dF[SetPrecision[xs, wp]]]; out["Fp_xA", dF[SetPrecision[xA, wp]]];
grid = Table[{i/2000, N[ff[i/2000], 20]}, {i, 0, 400}];
g = grid[[All, 2]] - grid[[All, 1]];
Print["grid_signchanges = ", Count[Partition[g, 2, 1], {a_, b_} /; a b < 0]];
Print["grid_monotone = ", AllTrue[Differences[grid[[All, 2]]], Positive]];
out["F_0", grid[[1, 2]]]; out["F_01", grid[[201, 2]]]; out["F_017", grid[[341, 2]]]; out["F_02", grid[[401, 2]]];
kk = N[kap /@ grid[[All, 1]], 20]; y = grid[[All, 2]] - N[xA, 20];
co = LeastSquares[Transpose[{kk^2, kk^4}], y];
out["alpha_pol", co[[1]]]; out["beta_pol", co[[2]]]; out["fit_maxrest_pol", Max[Abs[y - Transpose[{kk^2, kk^4}] . co]]];
(* a unabhaengig: det(C+P) *)
Print["det_diff = ", InputForm[FullSimplify[Det[cm[rr, dd] + k (Cos[aa] e1 + Sin[aa] e2)] - Det[cm[rr, dd]], Element[{rr, dd, k, aa}, Reals]]]];
Print["trCP = ", FullSimplify[Tr[cm[rr, dd] . (Cos[aa] e1 + Sin[aa] e2)], Element[{rr, dd, aa}, Reals]]];

(* ===================== Aufruf 3: Teil c, chi2 und x* ===================== *)
wp = 30;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
e1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
e2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm);
pert[t_] := (2/3) 6 Sqrt[2/3] Sin[t/2] (Cos[-Pi/6 - t/2] e1 + Sin[-Pi/6 - t/2] e2);
tg = 3 Sqrt[{me, mmu, mtau}]/Total[Sqrt[{me, mmu, mtau}]];
fit[tt_] := Module[{m, r, d, sol}, m = N[cm[r, d] + pert[tt], wp]; sol = FindRoot[{Tr[m . m] - Total[N[tg, wp]^2], Det[m] - N[Times @@ tg, wp]}, {r, 1}, {d, N[132 Degree, wp]}, WorkingPrecision -> wp]; {r, d} /. sol];
vecs[m_] := Module[{val, vec, o}, {val, vec} = Eigensystem[m]; o = Ordering[Abs[val]]; Transpose[Normalize /@ vec[[o]]]];
nhat[t_] := Module[{l, c, b}, l = SortBy[N[1 + Sqrt[2] Cos[Pi/6 - t + 2 Pi {0, 1, 2}/3], wp], Abs]; c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
ang[v_] := Module[{p2 = Abs[v]^2, a13}, a13 = p2[[1, 3]]; {p2[[1, 2]]/(1 - a13), a13, p2[[2, 3]]/(1 - a13)}];
(* sigma_x(MC) aus Python k906 uebernommen: nicht unabhaengig *)
mc = 213003783622/10^14;
rat[d_?NumericQ] := Module[{m = Sort[N[(1 + Sqrt[2] Cos[d + 2 Pi {0, 1, 2}/3])^2, wp]]}, (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)];
xnu = Pi/6 - (d /. FindRoot[rat[d] == (7537/10^8)/(2511/10^6), {d, N[Pi/12 + 1/50, wp], N[Pi/6, wp]}, Method -> "Brent", WorkingPrecision -> wp]);
chi[t_, sx_ : 0] := Module[{tt = SetPrecision[t, wp], rd, ue, un, a, z, pl}, rd = fit[tt]; ue = vecs[N[cm[rd[[1]], rd[[2]]] + pert[tt], wp]]; un = vecs[N[nhat[tt], wp]]; a = ang[ConjugateTranspose[ue] . un];
  pl = {(a[[1]] - 3036/10^4)/(64/10^4), (a[[2]] - 2248/10^5)/(56/10^5), (a[[3]] - 470/10^3)/(17/10^3)}; z = (xnu - tt)/Sqrt[mc^2 + sx^2]; {z^2 + Total[pl^2], z, pl}];
out[n_, v_] := Print[n <> " = " <> ToString[NumberForm[N[v, 20], 14, ExponentFunction -> (Null &)]]];
out["x_nu_D1", xnu];
Module[{xs = {39577340701281/10^15, 41229561986302/10^15, 41384816730489/10^15}, sx = {3878/10^13, 6283/10^9, 6891/10^9}},
  Do[With[{r = chi[xs[[k]], sx[[k]]]}, out["chi2_" <> {"A", "C", "S"}[[k]] <> "b2", r[[1]]]; out["zR_" <> {"A", "C", "S"}[[k]], r[[2]]]], {k, 3}]];
(* x_MZ eigenstaendig *)
sq = Sqrt[{486570161/10^9, 1027181359/10^7, 174624/100}];
cand = Table[Module[{sp = sq[[pp]], c}, c = 2/3 Sum[sp[[i]] Exp[-2 Pi I (i - 1)/3], {i, 3}]/(Total[sp]/3); N[{Abs[c], Mod[Arg[c], 2 Pi]}, wp]], {pp, Permutations[{1, 2, 3}]}];
xZ = Pi/12 - First[SortBy[cand, Abs[#[[2]] - 2222/10000] &]][[2]];
out["x_Z", xZ]; With[{r = chi[xZ, 1407/10^8]}, out["chi2_Zb2", r[[1]]]];
(* Minimum durch wiederholte Parabel *)
x0 = 41/1000; h = 1/1000;
Do[Module[{a = chi[x0 - h][[1]], b = chi[x0][[1]], c = chi[x0 + h][[1]]}, x0 = SetPrecision[x0 + h (a - c)/(2 (a - 2 b + c)), wp]; h = h/5], {5}];
cmin = chi[x0][[1]];
out["x_star", x0]; out["chi2_min", cmin];
lo = t /. FindRoot[chiN[t] == cmin + 1, {t, 40/1000, 405/10000}, Method -> "Secant"] /. {};
chiN[t_?NumericQ] := chi[t][[1]];
lo = t /. FindRoot[chiN[t] == cmin + 1, {t, 40/1000, 405/10000}, Method -> "Secant", WorkingPrecision -> 20, AccuracyGoal -> 12, PrecisionGoal -> 12];
hi = t /. FindRoot[chiN[t] == cmin + 1, {t, 418/10000, 42/1000}, Method -> "Secant", WorkingPrecision -> 20, AccuracyGoal -> 12, PrecisionGoal -> 12];
out["x_lo", lo]; out["x_hi", hi];
