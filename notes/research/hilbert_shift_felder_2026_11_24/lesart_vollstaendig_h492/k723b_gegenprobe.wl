(* k723b: unabhaengige Gegenprobe zu k723 (H492). Wolfram Language, 40 Stellen. *)
prec = 50; kmax = 1500;
bA = Log[3]/2;
Print["Symbolisch: 2 Sum 3^-k = ", Simplify[2 Sum[3^-k, {k, 1, Infinity}]]];
Print["Symbolisch: cosh(2 artanh bA) = ", FullSimplify[Cosh[2 ArcTanh[Log[3]/2]]]];
Print["Symbolisch: 8 Pi gT a(1/2), gT=Log[2]/(Pi Sqrt[3]), a=Sqrt[3]/2 -> ", Simplify[8 Pi Log[2]/(Pi Sqrt[3]) Sqrt[3]/2]];
Print["Symbolisch: E3 M-Quant 8 Pi (Log[3]/(Pi Sqrt[3])) Sqrt[3]/2 -> ", Simplify[8 Pi Log[3]/(Pi Sqrt[3]) Sqrt[3]/2]];
Print["Symbolisch: E5 beta(5/3) -> ", Simplify[Sqrt[(5/3 - 1)/(5/3 + 1)]]];
Print["Symbolisch: E1 B1 linear: 2 Sum Exp[-k Log[3]] -> ", Simplify[2 Sum[Exp[-k Log[3]], {k, 1, Infinity}]]];
Print["Symbolisch: E2 B2: 2 Exp[-2 (Log[2]/2)] - 1 -> ", Simplify[2 Exp[-2 (Log[2]/2)] - 1]];

ck[k_] := Sqrt[k (k + 2)/3];
gL = x /. FindRoot[Sum[2^(1 - x ck[k]), {k, 1, kmax}] == 1, {x, 1.86`60}, WorkingPrecision -> prec];
gT = Log[2]/(Pi Sqrt[3]);
gM = gL gT;
Print["[Zahl] gammaL(R) = ", N[gL, 30], "  gammaT = ", N[gT, 30], "  gammaM = ", N[gM, 30], "  beta_R = ", N[Sqrt[(gL - 1)/(gL + 1)], 30]];

aCas[k_] := Sqrt[k/2 (k/2 + 1)];
aLin[k_] := k/2;
b1[g_, a_] := N[Sum[2 Exp[-2 Pi g a[k]], {k, 1, kmax}] - 1, 20];
b2[g_, a_] := N[2 Exp[-2 Pi g a[1]] - 1, 20];
bet[g_] := N[Sqrt[(g - 1)/(g + 1)], 30];

gL1 = Log[3]/Log[2]; gT1 = Log[2]/Pi; gM1 = Log[3]/Pi;
gT3 = Log[2]/(Pi Sqrt[3]); gM3 = Log[3]/(Pi Sqrt[3]);
gL4 = Cosh[2 ArcTanh[bA]]; gM4 = gL4 gT;
gL5 = 5/3; gM5 = gL5 gT;
specs = <|
  "R" -> {gT, gM, gL, aCas, Sqrt[3]/2},
  "E1" -> {gT1, gM1, gL1, aLin, 1/2},
  "E3" -> {gT3, gM3, gM3/gT3, aCas, Sqrt[3]/2},
  "E4" -> {gT, gM4, gL4, aCas, Sqrt[3]/2},
  "E5" -> {gT, gM5, gL5, aCas, Sqrt[3]/2}|>;

Do[
  {t, m, l, a, ah} = specs[key];
  Print["[Zahl] ", key, ": gT=", N[t, 20], " gM=", N[m, 20], " gL=", N[l, 20], " beta(B4)=", bet[N[l, prec]],
    " | B1 eigen=", b1[N[m, prec], a], " B1 Cas=", b1[N[m, prec], aCas], " B1 lin=", b1[N[m, prec], aLin],
    " | B2 eigen=", b2[N[t, prec], a], " B3=", N[m/t - l, 10],
    " | dA_T=", N[8 Pi t ah, 20], " M-Quant=", N[8 Pi m ah, 20]],
  {key, {"R", "E1", "E3", "E4", "E5"}}];
Print["[Zahl] E2: gamma_L = Log2(3) = ", N[Log[3]/Log[2], 20], " beta(B4) = ", bet[N[Log[3]/Log[2], prec]], " (gamma_M, gamma_T nicht definiert)"];
Print["[Zahl] beta_A = ", N[bA, 20], "; Fenster [0.549074, 0.549784] -> beta_A drin: ", 0.549074 <= N[bA] <= 0.549784,
  "; beta_R drin: ", 0.549074 <= N[Sqrt[(gL - 1)/(gL + 1)]] <= 0.549784];
Print["[Zahl] K3: log2 3 = ", N[Log[3]/Log[2], 20], "  cosh(2 artanh bA) = ", N[gL4, 20], "  5/3 = ", N[5/3, 20],
  "  Abstaende: ", N[gL4 - Log[3]/Log[2], 10], " ", N[5/3 - Log[3]/Log[2], 10]];

(* B5 *)
me = 0.51099895`50; mmu = 105.6583755`50;
ratios[r2_, th_] := Module[{s, m},
  s = Table[1 + 2 Sqrt[r2] Cos[th + 2 Pi i/3], {i, 0, 2}];
  m = Sort[N[s^2, prec]]; m/m[[2]]];
mtau[g_] := Module[{th, r2},
  th = (Pi/4 - g/2)/3;
  r2 = r /. FindRoot[ratios[r, th][[1]] == me/mmu, {r, 0.5`50, 0.51`50}, WorkingPrecision -> prec, PrecisionGoal -> 35, AccuracyGoal -> 35];
  {ratios[r2, th][[3]] mmu, r2}];
Print["[Zahl] m_tau(R) = ", N[First@mtau[gM], 15], "  (soll 1777.134)"];
Do[
  {t, m, l, a, ah} = specs[key];
  Print["[Zahl] ", key, " m_tau = ", N[First@mtau[N[m, prec]], 15], "  z(sigma_obs) = ", N[(First@mtau[N[m, prec]] - 1776.93)/0.09, 8]],
  {key, {"E1", "E3", "E4", "E5"}}];
(* K4 *)
(* Erstlauf mit FindRoot-Sekante fuer K4 sprang auf eine periodische Nebenloesung (gamma_M ~ 25.37 = 0.2375 + 8 Pi): verworfen.
   Zweitlauf: Bisektion im Intervall [0.2373, 0.2376]. *)
bisect[tgt_] := Module[{lo = 0.2373`50, hi = 0.2376`50, mid},
  Do[mid = (lo + hi)/2; If[First@mtau[mid] < tgt, lo = mid, hi = mid], {i, 1, 120}]; (lo + hi)/2];
Print["[Zahl] Vorzeichenkontrolle: m_tau(0.2373)=", N[First@mtau[0.2373`50], 12], "  m_tau(0.2376)=", N[First@mtau[0.2376`50], 12]];
Do[Print["[Zahl] K4 (Bisektion): m_tau=", tgt, " -> gamma_M = ", N[bisect[tgt], 20]], {tgt, {1776.93`50, 1776.75`50, 1777.11`50}}];
Print["[Info] Kernel: ", $Version];
