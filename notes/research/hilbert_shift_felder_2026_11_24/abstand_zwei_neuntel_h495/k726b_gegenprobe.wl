(* k726b (H495) Gegenprobe Wolfram zu k726: K0 (delta*, 206.770316, sigma), C1/C2 (m(m), relative Aenderung), C3 (RG-Verhaeltnis), C4(a) und (d) mit ausgeschriebener Matrix. *)
(* Ausgabe: k726b_out.txt (Print-Ausgaben des Wolfram-Dienstes). Die Matrizen E1, E2 sind aus k659b (Wolfram) uebernommen, nicht aus Python-Zahlen; Python-Zahlen dienen nur zum Startwert. *)
$MaxPrecision = 60;
me = 51099895/10^8; mmu = 1056583755/10^7; mtau = 177693/10^2; dtau = 9/100;
ratio = 2067682827/10^7; dratio = 46/10^7; a0 = 1/(1370359991770/10^10);
r2 = Sqrt[2];
lam[rho_, d_] := Table[1 + r2 rho Cos[d + 2 Pi k/3], {k, {1, 2, 0}}];       (* e, mu, tau *)
rp[rho_, d_] := (lam[rho, d][[2]]/lam[rho, d][[1]])^2;
n40[x_] := N[x, 40];
Print["=== k726b Gegenprobe (Wolfram) ==="];
Print["--- K0 ---"];
dstar[r_] := d /. FindRoot[rp[1, d] == r, {d, 2/10, 25/100}, WorkingPrecision -> 45, AccuracyGoal -> 35, PrecisionGoal -> 35, Method -> "Secant"];
ds = dstar[ratio]; dd = Abs[dstar[ratio + dratio] - ds];
Print["delta* = ", N[ds, 13], " +- ", N[dd, 2], "; delta* - 2/9 = ", N[ds - 2/9, 4], " (", N[(ds - 2/9)/dd, 4], " sigma)"];
rb = N[rp[1, 2/9], 20];
Print["m_mu/m_e(1, 2/9) = ", N[rb, 12], "; Abstand ", N[(rb - ratio)/dratio, 5], " sigma; relativ ", N[(rb - ratio)/ratio, 4]];
Print["Delta_soll = ", N[(rb - ratio)/ratio, 6]];
lt = lam[1, 2/9]; Print["m_tau(1, 2/9; Skala m_mu) = ", N[mmu (lt[[3]]/lt[[2]])^2, 10], "; (m_tau - 1776.93)/0.09 = ", N[(mmu (lt[[3]]/lt[[2]])^2 - mtau)/dtau, 4]];
fit3[me_, mm_, mt_] := Module[{sq = Sqrt[{me, mm, mt}]},
  {r, d} /. FindRoot[{lam[r, d][[1]]/lam[r, d][[2]] == sq[[1]]/sq[[2]], lam[r, d][[3]]/lam[r, d][[2]] == sq[[3]]/sq[[2]]}, {{r, 1}, {d, 2222/10^4}}, WorkingPrecision -> 45, AccuracyGoal -> 30, PrecisionGoal -> 30]];
f0 = fit3[me, mmu, mtau];
Print["freier Fit (ohne P), m_tau = 1776.93: rho - 1 = ", N[f0[[1]] - 1, 6], ", delta - 2/9 = ", N[f0[[2]] - 2/9, 6]];
Print["  m_tau -0.09: ", N[fit3[me, mmu, mtau - dtau] - {1, 2/9}, 6], " ; m_tau +0.09: ", N[fit3[me, mmu, mtau + dtau] - {1, 2/9}, 6]];

Print["--- C1 / C2 ---"];
pole = <|"e" -> me, "mu" -> mmu, "tau" -> mtau|>;
bq = 2/(3 Pi);
invalpha[mu_] := 1/a0 - bq Total[If[mu > pole[#], Log[mu/pole[#]], 0] & /@ {"e", "mu", "tau"}];
alphams[mu_] := 1/invalpha[mu];
mm1[f_] := Module[{MM = pole[f], m}, m = MM; Do[m = N[MM (1 - alphams[m]/Pi), 40], {20}]; m];
z2 = Zeta[2]; z3 = Zeta[3]; i31 = 3/2 z3 - 6 z2 Log[2];
c1q[LL_] := 4 + 3 LL;
c2q[LL_, n_] := (121/8 + 30 z2 + 8 i31 + 27/2 LL + 9/2 LL^2) + (-12 + 24 z2) - n (71/6 + 8 z2 + 26/3 LL + 2 LL^2);
nn = <|"e" -> 1, "mu" -> 2, "tau" -> 3|>;
mm2[f_] := Module[{MM = pole[f], m, LL, a4}, m = MM; Do[LL = Log[m^2/MM^2]; a4 = alphams[m]/(4 Pi);
   m = N[MM/(1 + c1q[LL] a4 + c2q[LL, nn[f]] a4^2), 40], {40}]; m];
(* Lauf 1 hatte hier Do[..., {{lab, mmf}, {...}}] (falsche Iteratorsyntax, keine Ausgabe); Lauf 2 mit Scan wie folgt *)
Scan[Function[{pr}, Module[{lab = pr[[1]], mmf = pr[[2]], ms},
  ms = mmf /@ {"e", "mu", "tau"};
  Print[lab, ": m(m) = ", N[ms, 12]];
  Print["   rel. Aenderung m_mu/m_e = ", N[(ms[[2]]/ms[[1]])/(mmu/me) - 1, 6], "; Verh. zu Delta_soll = ", N[((ms[[2]]/ms[[1]])/(mmu/me) - 1)/((rb - ratio)/ratio), 5],
        "; m_tau/m_mu: ", N[(ms[[3]]/ms[[2]])/(mtau/mmu) - 1, 6], "; delta* - 2/9 = ", N[dstar[ms[[2]]/ms[[1]]] - 2/9, 5]]]],
 {{"C1 (alpha_MS, m = M(1 - alpha/pi))", mm1}, {"C2 (alpha_MS, zwei Schleifen, n = 1,2,3)", mm2}}];

Print["--- C3: RG-Lauf der Massen (NIntegrate des laufenden alpha), Start Polmassen, mu = M_Z ---"];
mz = 91188;
ialpha[t_] := 1/a0 - bq Total[If[t > Log[pole[#]], t - Log[pole[#]], 0] & /@ {"e", "mu", "tau"}];
runm[f_, mu_] := pole[f] Exp[-3/(2 Pi) NIntegrate[1/ialpha[t], {t, Log[pole[f]], Log[mu]}, WorkingPrecision -> 30, Method -> "GlobalAdaptive",
     Exclusions -> {t == Log[pole["mu"]], t == Log[pole["tau"]]}, MaxRecursion -> 20]];
Do[Module[{ms = runm[#, mu] & /@ {"e", "mu", "tau"}, ft},
   ft = fit3[Sequence @@ ms];
   Print["mu = ", mu, ": rel. Aenderung m_mu/m_e = ", N[(ms[[2]]/ms[[1]])/(mmu/me) - 1, 6], "; m_tau/m_mu: ", N[(ms[[3]]/ms[[2]])/(mtau/mmu) - 1, 6],
     "; 3-Massen-Fit rho-1 = ", N[ft[[1]] - 1, 6], " (K - 2/3 = ", N[(1 + ft[[1]]^2)/3 - 2/3, 5], "), delta - 2/9 = ", N[ft[[2]] - 2/9, 6]]], {mu, {me, mmu, mtau, mz}}];

Print["--- C4 (a), (d): explizite Matrix C(rho, delta) + P(s = +1) ---"];
ee[i_, j_] := Module[{m = ConstantArray[0, {3, 3}]}, m[[i + 1, j + 1]] = 1; m];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
k2 = I (-ee[0, 1] + ee[1, 0] + ee[1, 2] - ee[2, 1])/Sqrt[2]; e1 = k2/Sqrt[2];
e2 = I (ee[0, 1] - ee[1, 0] + ee[1, 2] - ee[2, 1])/(2 Sqrt[3]) - I (ee[0, 2] - ee[2, 0])/Sqrt[3];
x = 39577340700/10^12; kap = (2/3) 6 Sqrt[2/3] Sin[x/2]; aa = -Pi/6 - x/2;
pm[s_] := s kap (Cos[aa] e1 + Sin[aa] e2);
cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm.tm);
Print["P(s=+1) = ", N[pm[1], 12] // MatrixForm // ToString];
evs[s_, r_, d_] := Sort[Abs[Eigenvalues[N[cm[r, d] + pm[s], 40]]]];
Do[Module[{ev = evs[s, 1, 2/9 + off 2 Pi/3]},
  Print["s = ", s, ", (a) rho = 1, delta = 2/9 + ", off, "*120 Grad: |Eigenwerte| = ", N[ev, 12], "; m_mu/m_e = ", N[(ev[[2]]/ev[[1]])^2, 10], "; m_tau = ", N[mmu (ev[[3]]/ev[[2]])^2, 9]]],
 {s, {1, -1}}, {off, 0, 2}];
tg = Sqrt[{me, mmu, mtau}]; tg = tg/tg[[3]];
res[s_, {r_?NumericQ, d_?NumericQ}] := Module[{f = evs[s, r, d]}, {f[[1]]/f[[3]] - tg[[1]], f[[2]]/f[[3]] - tg[[2]]}];
newton[s_, q0_] := Module[{q = N[q0, 30], h = 10^-12, jac, it}, Do[
   jac = Transpose[Table[(res[s, q + h UnitVector[2, c]] - res[s, q - h UnitVector[2, c]])/(2 h), {c, 2}]];
   q = q - LinearSolve[jac, res[s, q]], {it, 12}]; {q, Norm[res[s, q]]}];
Do[Module[{nw = newton[1, {1, 2/9 + off 2 Pi/3}]},
  Print["(d) Fit mit P, Klasse 2/9 + ", off, "*120 Grad: rho - 1 = ", N[nw[[1, 1]] - 1, 8], ", delta = ", N[nw[[1, 2]]*180/Pi, 10], " Grad, delta - (2/9+off*2Pi/3) = ", N[nw[[1, 2]] - 2/9 - off 2 Pi/3, 6], " rad; Rest ", N[nw[[2]], 3]]],
 {off, 0, 2}];
Print["--- Ende k726b ---"];
