(* k903b: Gegenprobe zu k903 (H628) in Wolfram Language. Eigener Loesungsweg (FindRoot). Nur lineares Sigma (kein Monte Carlo). *)
wp = 40;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/100;
roots[d_, w_] := 1 + w Cos[d + 2 Pi {0, 1, 2}/3];
(* x_A: K = 2/3, delta aus m_e/m_mu *)
rat[d_?NumericQ] := Module[{m = Sort[N[roots[d, Sqrt[2]]^2, wp]]}, m[[1]]/m[[2]]];
dA = d /. FindRoot[rat[d] == me/mmu, {d, 2222/10000}, WorkingPrecision -> 30];
xA = Pi/12 - dA;
(* x_B: drei Massen, Amplitude frei (Fourier) *)
sq = Sqrt[{me, mmu, mtau}];
fit = Table[Module[{sp = sq[[pp]], mu, c}, mu = Total[sp]/3; c = 2/3 Sum[sp[[i]] Exp[-2 Pi I (i - 1)/3], {i, 3}]/mu; N[{Abs[c], Mod[Arg[c], 2 Pi]}, wp]], {pp, Permutations[{1, 2, 3}]}];
xB = Pi/12 - First[SortBy[fit, Abs[#[[2]] - 2222/10000] &]][[2]];
(* x_C: volles Modell *)
u[i_, j_] := Table[If[{r, c} == {i, j}, 1, 0], {r, 3}, {c, 3}];
g1 = (I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2])/Sqrt[2];
g2 = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - (I (u[1, 3] - u[3, 1]))/Sqrt[3];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
phi = 395773407/10^10;
pert = N[(2/3) 6 Sqrt[2/3] Sin[phi/2] (Cos[-30 Degree - phi/2] g1 + Sin[-30 Degree - phi/2] g2), wp];
ev[r_?NumericQ, d_?NumericQ] := Sort[Abs[Re[Eigenvalues[N[IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm . tm), wp] + pert]]]];
f1[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d]}, v[[1]]/v[[3]] - Sqrt[me/mtau]];
f2[r_?NumericQ, d_?NumericQ] := With[{v = ev[r, d]}, v[[2]]/v[[3]] - Sqrt[mmu/mtau]];
sol = FindRoot[{f1[r, d], f2[r, d]}, {r, 9993/10000, 9993/10000 - 1/10^6}, {d, N[132.6377 Degree, wp], N[132.6378 Degree, wp]}, Method -> "Secant", WorkingPrecision -> 30, AccuracyGoal -> 22, PrecisionGoal -> 22];
dC = d /. sol; xC = Pi/12 - (dC - 2 Pi/3);
(* x_nu(R) *)
rNO[d_?NumericQ, kk_?NumericQ] := Module[{m = Sort[N[roots[d, Sqrt[6 kk - 2]]^2, wp]]}, (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)];
xnu[rr_?NumericQ, kk_?NumericQ] := Pi/6 - (d /. FindRoot[rNO[d, kk] == rr, {d, N[Pi/12 + 1/1000, wp], N[Pi/6, wp]}, Method -> "Brent", WorkingPrecision -> 30]);
data = {{7537/10^8, 97/10^8, 2511/10^6, 205/10^7}, {7537/10^8, 97/10^8, 2521/10^6, 22/10^6}, {750/10^7, 12/10^7, 2511/10^6, 205/10^7}};
res = Table[Module[{d21, s21, d31, s31, rr, sr, x, lin}, {d21, s21, d31, s31} = data[[i]]; rr = d21/d31; sr = rr Sqrt[(s21/d21)^2 + (s31/d31)^2]; x = xnu[rr, 2/3]; lin = (xnu[rr - sr, 2/3] - xnu[rr + sr, 2/3])/2; {rr, sr, x, lin}], {i, 3}];
(* Kandidaten *)
beta = 5494056410/10^10; eta = ArcTanh[beta]; gl = (1 + beta^2)/(1 - beta^2);
cand = N[{1, 2, xC/xA, Cosh[eta], 1/Cosh[eta], gl, 1/gl, Exp[eta], Exp[-eta], 1/(1 - beta^2), 1 + beta^2, 3/2, 3, Sqrt[2], Sqrt[3], 2/Sqrt[3]}, 25];
{rr, sr, xn, lin} = res[[1]];
q = xn/xA; sqlin = q Sqrt[(lin/xn)^2 + (3877597/10^16/xA)^2];
h = 1/10^7;
dxdR = (xnu[rr + h, 2/3] - xnu[rr - h, 2/3])/(2 h);
srf = rr Sqrt[(3/1000)^2 + (2/1000)^2];
sqf = (xnu[rr - srf, 2/3] - xnu[rr + srf, 2/3])/2/xA;
sqf = Sqrt[sqf^2 + (q 3877597/10^16/xA)^2];
hk = 1/10^6;
dxdK = (xnu[rr, 2/3 + hk] - xnu[rr, 2/3 - hk])/(2 hk);
ks = kk /. FindRoot[rNO[Pi/6 - xA, kk] == rr, {kk, 2/3, 2/3 + 1/100}, Method -> "Secant", WorkingPrecision -> 30];
need = Abs[cand[[3]] - 1]/3 xA/(Abs[dxdR] rr);
fmt[x_] := ToString[NumberForm[N[x, 16], 14, ExponentFunction -> (Null &)]];
line[n_, v_] := Print[n <> " = " <> fmt[v]];
line["x_A", xA]; line["x_B", xB]; line["x_C", xC]; line["delta_e_deg", dC/Degree];
Do[With[{t = {"D1", "D2", "D3"}[[i]]}, line["R_" <> t, res[[i, 1]]]; line["sigma_R_" <> t, res[[i, 2]]]; line["x_nu_" <> t, res[[i, 3]]]; line["sigma_x_nu_lin_" <> t, res[[i, 4]]]], {i, 3}];
line["q_obs_D1_xA", q]; line["sigma_q_lin_D1_xA", sqlin];
line["q_obs_D1_xB", xn/xB]; line["q_obs_D1_xC", xn/xC];
line["excl_q1_lin", (xn - xA)/Sqrt[lin^2 + (3877597/10^16)^2]]; line["excl_q2_lin", (xn - 2 xA)/Sqrt[lin^2 + (2 3877597/10^16)^2]];
Do[With[{j = IntegerString[i, 10, 2]}, line["qc" <> j, cand[[i]]]; line["siglin" <> j, (cand[[i]] - q)/sqlin]], {i, 16}];
line["sigma_q_future", sqf]; line["dx_nu_dR", dxdR]; line["dev_q1_future", (q - 1)/sqf]; line["sep_nearest_future", Abs[cand[[3]] - 1]/sqf]; line["need_relR_3sigma", need];
line["dx_nu_dK", dxdK]; line["DeltaK_exact", ks - 2/3];
