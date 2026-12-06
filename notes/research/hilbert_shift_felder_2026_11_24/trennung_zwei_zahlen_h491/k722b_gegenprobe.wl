(* k722b (H491) Gegenprobe in Wolfram Language, unabhaengig von k722_trennung_h491.py.
   beta_R aus der Zaehlregel (r67.P) mit 40 Stellen, beta_A, m_W, Differenzen, K4-Zahlen, K5-Kontrolle.
   Ausgabe nur ueber Print. *)
$MaxExtraPrecision = 500;
prec = 40;
c[k_] := Sqrt[k (k + 2)/3];
(* Summe als Reihe bis k = 400 (Rest < 2^-400) *)
Zs[g_?NumericQ] := Sum[2^(1 - g c[k]), {k, 1, 400}] - 1;
gL = g /. FindRoot[Zs[g], {g, 1.86, 1.87}, WorkingPrecision -> prec, AccuracyGoal -> 35, PrecisionGoal -> 35];
bR = Sqrt[(gL - 1)/(gL + 1)];
bA = ArcTanh[1/2];
Print["gamma_L (R) = ", N[gL, 25]];
Print["beta_R = ", N[bR, 25]];
Print["beta_A = ArcTanh[1/2] = ", N[bA, 25], " ; Log[3]/2 - ArcTanh[1/2] = ", Simplify[Log[3]/2 - ArcTanh[1/2]]];
Print["Delta beta = ", N[bR - bA, 10]];
Print["Sum_{k>=1} 2*3^-k = ", Sum[2*3^-k, {k, 1, Infinity}]];
gl[b_] := (1 + b^2)/(1 - b^2);
mZ = SetPrecision[91.1880, prec]; smZ = SetPrecision[0.0020, prec];
mW[b_] := mZ gl[b]/Sqrt[1 + gl[b]^2];
mWR = mW[bR]; mWA = mW[bA];
Print["gamma_L(beta_R) = ", N[gl[bR], 20], " ; gamma_L(beta_A) = ", N[gl[bA], 20]];
Print["m_W (R) = ", N[mWR, 15], " GeV ; m_W (A) = ", N[mWA, 15], " GeV ; Differenz [MeV] = ", N[1000 (mWR - mWA), 12]];
Print["sigma(m_W) (R) = ", N[1000 mWR smZ/mZ, 10], " MeV ; (A) = ", N[1000 mWA smZ/mZ, 10], " MeV"];
dmW = mWR - mWA;
Print["K4: 2 sigma ohne Modell: ", N[1000 dmW/2, 10], " MeV ; 3 sigma ohne Modell: ", N[1000 dmW/3, 10], " MeV"];
smod = mWR smZ/mZ;
Print["K4: 2 sigma mit Modell: ", N[1000 Sqrt[(dmW/2)^2 - smod^2], 10], " MeV"];
Print["K4: 3 sigma mit Modell: (dmW/3)^2 - smod^2 [MeV^2] = ", N[10^6 ((dmW/3)^2 - smod^2), 10], " (negativ: nicht erreichbar); noetiges sigma(m_Z) fuer 3 sigma bei sigma_Mess = 0: ", N[1000 (dmW/3) mZ/mWR, 10], " MeV"];
(* Tabelle der Differenzen R - A *)
s13 = SetPrecision[0.02215, prec];
tab = {
  {"beta", # &},
  {"Omega_m = beta^2", #^2 &},
  {"Omega_Lambda", 1 - #^2 &},
  {"gamma_L", gl},
  {"epsilon = ArcTanh beta", ArcTanh},
  {"Besetzung 1/(1+beta^2)", 1/(1 + #^2) &},
  {"sin^2 theta_W", 1/(1 + gl[#]^2) &},
  {"m_W [GeV]", mW},
  {"sin^2 theta_12 (s13 = 0.02215)", #^2/(1 - s13) &},
  {"x = 2^-gamma_L", 2^-gl[#] &},
  {"gamma_M = gamma_L Log[2]/(Pi Sqrt[3]) [bedingt]", gl[#] Log[2]/(Pi Sqrt[3]) &}
};
Do[
  With[{n = t[[1]], f = t[[2]]},
    Print[n, " | R = ", N[f[bR], 14], " | A = ", N[f[bA], 14], " | R-A = ", N[f[bR] - f[bA], 8], " | rel = ", N[(f[bR] - f[bA])/f[bR], 6]]],
  {t, tab}];
(* Trennung (Zahlen aus k722_messstand.md) *)
Print["Trennung m_W (Vorab, quadratisch): PDG 7.7 MeV: ", N[1000 dmW/Sqrt[(7.7)^2 + (1000 smod)^2], 6],
  " ; 5 MeV: ", N[1000 dmW/Sqrt[5.^2 + (1000 smod)^2], 6]];
sm2 = SetPrecision[N[mWR 0.1/mZ/1000, 20], 20]; (* sigma(m_Z) = 0.1 MeV *)
Print["Trennung m_W FCC-ee (0.39051 MeV, sigma_Mod 0.08813 MeV): ", N[1000 dmW/Sqrt[0.390512^2 + 0.088134^2], 6]];
dOm = bR^2 - bA^2; dS = dOm/(1 - s13);
Print["Delta Omega_m = ", N[dOm, 10], " ; Delta sin^2 theta_12 = ", N[dS, 10]];
Print["Trennung Omega_m (DESI BAO 0.0086, DESI+CMB 0.0036): ", N[dOm/0.0086, 6], " ; ", N[dOm/0.0036, 6]];
sModS = bR^2/(1 - s13)^2 0.00056;
Print["sigma_Modell sin^2 theta_12 = ", N[sModS, 8], " ; Trennung JUNO 59 d (0.0087): ", N[dS/Sqrt[0.0087^2 + sModS^2], 6], " ; JUNO 6 J (0.001535): ", N[dS/Sqrt[0.001535^2 + sModS^2], 6]];
Print["noetig sigma(Omega_m) 2/3 sigma: ", N[dOm/2, 6], " ; ", N[dOm/3, 6], " ; sigma(sin^2 theta_12) 2/3 sigma ohne Modell: ", N[dS/2, 6], " ; ", N[dS/3, 6]];
(* K5 *)
gT = Log[2]/(Pi Sqrt[3]);
Print["T-Zaehlung 2 Exp[-2 Pi gT Sqrt[3]/2] = ", Simplify[2 Exp[-2 Pi gT Sqrt[3]/2]], " ; Flaechenquant 8 Pi gT Sqrt[3]/2 = ", Simplify[8 Pi gT Sqrt[3]/2]];
glog = Log[3]/Log[2];
blog = Sqrt[(glog - 1)/(glog + 1)];
Print["K5-a: gamma = Log2[3] = ", N[glog, 15], " ; beta = Sqrt[(g-1)/(g+1)] = ", N[blog, 15], " ; beta - 1/2 Ln 3 = ", N[blog - bA, 8], " ; m_W = ", N[mW[blog], 10], " GeV"];
Print["K5-b: x = 2^-gamma_L(beta_A) = ", N[2^-gl[bA], 15], " (statt 1/3)"];
Print["K5-d: glatte Flaeche: beta = 1/Sqrt[3] = ", N[1/Sqrt[3], 15], " ; m_W = ", N[mW[1/Sqrt[3]], 10]];
Print["Ende k722b."];
