(* k519b (Gegenprobe zu H302/k519): D-Term-Identitaet und Renormierungsgruppe mit NDSolve (Variable t = ln mu, eigene Umsetzung). *)
out = {};
pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
fm[x_, n_: 5] := ToString[NumberForm[N[x], {10, n}]];
gL = g /. FindRoot[NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 40, NSumTerms -> 60] == 1, {g, 186/100}, WorkingPrecision -> 30];
mZ = 91.1880; mW = 80.3692; mH = 125.20; mT = 172.57; as = 0.1180; vv = 246.2196;
(* A1 *)
ph = {p1 + I p2, p3 + I p4}; phc = {p1 - I p2, p3 - I p4};
vd = 1/2 Sum[(gg phc . (PauliMatrix[a]/2) . ph)^2, {a, 3}] + 1/2 (gp (phc . ph)/2)^2;
pr["A1: V_D - (g^2+g'^2)/8 |Phi|^4 = ", Simplify[vd - (gg^2 + gp^2)/8 (phc . ph)^2]];
(* B *)
start[mh_, mt_] := {0.35830 + 0.00011 (mt - 173.34) - 0.00020 (mW - 80.384)/0.014, 0.64779 + 0.00004 (mt - 173.34) + 0.00011 (mW - 80.384)/0.014,
   1.1666 + 0.00314 (as - 0.1184)/0.0007 - 0.00046 (mt - 173.34), 0.93690 + 0.00556 (mt - 173.34) - 0.00042 (as - 0.1184)/0.0007,
   0.12604 + 0.00206 (mh - 125.15) - 0.00004 (mt - 173.34)};
sol[mh_?NumericQ, mt_?NumericQ] := sol[mh, mt] = Module[{s0 = start[mh, mt], k = 1/(16 Pi^2)},
   First@NDSolve[{gy'[t] == k 41/6 gy[t]^3, g2'[t] == -k 19/6 g2[t]^3, g3'[t] == -7 k g3[t]^3,
      yt'[t] == k yt[t] (9/2 yt[t]^2 - 8 g3[t]^2 - 9/4 g2[t]^2 - 17/12 gy[t]^2),
      la'[t] == k (24 la[t]^2 + 12 la[t] yt[t]^2 - 6 yt[t]^4 - 3 la[t] (3 g2[t]^2 + gy[t]^2) + 3/8 (2 g2[t]^4 + (g2[t]^2 + gy[t]^2)^2)),
      gy[0] == s0[[1]], g2[0] == s0[[2]], g3[0] == s0[[3]], yt[0] == s0[[4]], la[0] == s0[[5]]}, {gy, g2, g3, yt, la}, {t, -1.2, 1.2},
     WorkingPrecision -> MachinePrecision, PrecisionGoal -> 12, AccuracyGoal -> 14]];
res[mu_?NumericQ, mh_?NumericQ, mt_?NumericQ] := With[{s = sol[mh, mt], t0 = Log[mu/mt]}, (la[t0] - gL (g2[t0]^2 + gy[t0]^2)/8) /. s];
pr["Kopplungen bei M_Z: g_Y ", fm[gy[Log[mZ/mT]] /. sol[mH, mT]], ", g_2 ", fm[g2[Log[mZ/mT]] /. sol[mH, mT]], ", y_t ", fm[yt[Log[mZ/mT]] /. sol[mH, mT]],
   ", lambda ", fm[la[Log[mZ/mT]] /. sol[mH, mT]]];
pr["B1: mu_0 = ", fm[m /. FindRoot[res[m, mH, mT], {m, 150, 100, 300}], 2], " GeV; mit M_t +- 0,29: ",
   fm[m /. FindRoot[res[m, mH, mT + 0.29], {m, 150, 100, 300}], 2], ", ", fm[m /. FindRoot[res[m, mH, mT - 0.29], {m, 150, 100, 300}], 2]];
Do[With[{pm = h /. FindRoot[res[sc[[2]], h, mT], {h, 120, 100, 150}]},
   pr["B2: mu* = ", sc[[1]], ": M_h = ", fm[pm, 2], " GeV (", fm[pm - mH, 2], ")"]],
  {sc, {{"M_Z", mZ}, {"M_W", mW}, {"M_h", mH}, {"M_t", mT}, {"v", vv}}}];
gam[mu_] := With[{s = sol[mH, mT], t0 = Log[mu/mT]}, (8 la[t0]/(g2[t0]^2 + gy[t0]^2)) /. s];
pr["B3: gamma' exakt bei M_W ", fm[gam[mW], 4], ", M_Z ", fm[gam[mZ], 4], ", M_t ", fm[gam[mT], 4], ", v ", fm[gam[vv], 4]];
bw[x_] := Sqrt[(x - 1)/(x + 1)];
pr["    beta'-Intervall [", fm[bw[gam[vv]], 4], "; ", fm[bw[gam[mW]], 4], "], Anteil an [0,30; 0,80]: ", fm[(bw[gam[mW]] - bw[gam[vv]])/0.5, 4]];
StringRiffle[out, "\n"]
