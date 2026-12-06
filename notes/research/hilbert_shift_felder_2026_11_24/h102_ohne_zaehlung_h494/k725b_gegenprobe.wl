(* k725b: Gegenprobe zu k725 (H494). Wolfram Language, 40 Stellen. *)
me = 51099895/10^8; mmu = 1056583755/10^7; mobs = 177693/100; sig = 9/100;
cc[k_] := Sqrt[k (k + 2)/3];
rho2[th_] := Module[{f},
  f[r_?NumericQ] := Module[{s = Sort[(1 + 2 Sqrt[r] Cos[th + 2 Pi Range[0, 2]/3])^2]}, s[[1]]/s[[2]] - me/mmu];
  r /. FindRoot[f[r], {r, 0.5, 0.30, 0.80}, WorkingPrecision -> 40, AccuracyGoal -> 30, PrecisionGoal -> 30]];
mtau[th_] := Module[{r = rho2[th], s}, s = Sort[(1 + 2 Sqrt[r] Cos[th + 2 Pi Range[0, 2]/3])^2]; s[[3]]/s[[2]] mmu];
thOf[g_] := (Pi/4 - g/2)/3;
gL = x /. FindRoot[NSum[2^(1 - x cc[k]), {k, 1, 1500}, WorkingPrecision -> 40] == 1, {x, 1.86}, WorkingPrecision -> 40];
gT = Log[2]/(Pi Sqrt[3]);
gG1 = gL gT; gG2 = N[Cosh[2 ArcTanh[Log[3]/2]] Log[2]/(Pi Sqrt[3]), 40]; gG3 = N[Pi/2 - 4/3, 40]; gG4 = N[2 ArcSin[Tanh[Log[3]/2]]/6, 40];
Print["K0: gamma_L = ", N[gL, 20], "; gamma_M = ", N[gG1, 20], "; theta_e = ", N[thOf[gG1], 12], "; m_tau(gG1) = ", N[mtau[thOf[gG1]], 12], "; rho^2 = ", N[rho2[thOf[gG1]], 10]];
(* Bestimmung (i): Bisektion im Intervall [0.20, 0.28] *)
bis[target_] := Module[{lo = 20/100, hi = 28/100, mid, k},
  Do[mid = (lo + hi)/2; If[(mtau[thOf[lo]] - target) (mtau[thOf[mid]] - target) <= 0, hi = mid, lo = mid], {k, 70}]; N[(lo + hi)/2, 20]];
gi = bis[mobs]; glo1 = bis[mobs + sig]; ghi1 = bis[mobs - sig]; glo2 = bis[mobs + 2 sig]; ghi2 = bis[mobs - 2 sig];
Print["(i) gamma(1776.93) = ", gi];
Print["(i) 1sigma [", glo1, ", ", ghi1, "]  2sigma [", glo2, ", ", ghi2, "]"];
Print["Monotonie-Stichprobe m_tau(gamma), 0.20..0.28 Schritt 0.01: ", Table[N[mtau[thOf[g]], 8], {g, 20/100, 28/100, 1/100}]];
Do[Module[{g = c[[2]], th, mt, r2, m3},
  th = thOf[g]; mt = mtau[th]; r2 = rho2[th]; m3 = {me, mmu, mt};
  Print[c[[1]], ": gamma = ", N[g, 12], "; theta_e = ", N[th, 10], "; phi = ", N[Pi/12 - th, 10], "; rho^2 = ", N[r2, 10],
    "; K = ", N[Total[m3]/Total[Sqrt[m3]]^2, 12], "; m_tau = ", N[mt, 10], "; z = ", N[(mt - mobs)/sig, 4]]],
  {c, {{"G1", gG1}, {"G2", gG2}, {"G3", gG3}, {"G4", gG4}}}];
(* Scan *)
eta = Log[3]/2; kq = 2/3;
qs = {1, 1/2, 2, 1/3, 3, 1/4, 4, 1/6, 6, 2/3, 3/2};
xs = {eta, Tanh[eta], Exp[-2 eta], ArcSin[Tanh[eta]], eta^2, eta/Pi, Log[2], Log[2]/Pi, Log[3]/Pi, Log[3]/(Pi Sqrt[3]), Log[2]/(Pi Sqrt[3]), kq};
vals = Flatten[Table[{N[q x, 40], N[Pi/2 - 2 q x, 40]}, {q, qs}, {x, xs}]];
Print["Versuche: ", Length[vals], "; positive: ", Count[vals, _?Positive]];
pos = Select[vals, Positive]; vmin = Min[pos]; vmax = Max[pos];
Print["min, max: ", N[vmin, 8], ", ", N[vmax, 8]];
h1 = Count[vals, v_ /; glo1 <= v <= ghi1 || ghi1 <= v <= glo1]; 
h2 = Count[vals, v_ /; Min[glo2, ghi2] <= v <= Max[glo2, ghi2]];
Print["Treffer 1sigma: ", h1, "; 2sigma: ", h2];
p1 = Log[Max[glo1, ghi1]/Min[glo1, ghi1]]/Log[vmax/vmin]; p2 = Log[Max[glo2, ghi2]/Min[glo2, ghi2]]/Log[vmax/vmin];
Print["p1 = ", N[p1, 5], "; p2 = ", N[p2, 5], "; erwartet (264): ", N[264 p1, 4], ", ", N[264 p2, 4]];
Print["Treffer-Werte: ", N[Select[vals, Min[glo2, ghi2] <= # <= Max[glo2, ghi2] &], 16]];
Print["Scan-Eintraege = gG3: ", Count[vals, v_ /; Abs[v - gG3] < 10^-25], "; = gG4: ", Count[vals, v_ /; Abs[v - gG4] < 10^-25], "; = gG1: ", Count[vals, v_ /; Abs[v - gG1] < 10^-25], "; = gG2: ", Count[vals, v_ /; Abs[v - gG2] < 10^-25]];
(* phi-Kontrolle (A): rho^2 = 1/2, theta aus m_e/m_mu *)
fA[t_?NumericQ] := Module[{s = Sort[(1 + 2 Sqrt[1/2] Cos[t + 2 Pi Range[0, 2]/3])^2]}, s[[1]]/s[[2]] - me/mmu];
thA = t /. FindRoot[fA[t], {t, 0.2222, 0.20, 0.25}, WorkingPrecision -> 40, AccuracyGoal -> 30];
Print["phi_A = ", N[Pi/12 - thA, 12], "; (pi/12 - 2/9) - phi_A = ", N[(Pi/12 - 2/9) - (Pi/12 - thA), 5]];
