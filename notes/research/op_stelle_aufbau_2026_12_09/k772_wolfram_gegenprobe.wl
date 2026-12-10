(* k772 - Wolfram-Gegenprobe: Resonanzstellen des k185-Vermittlers *)
(* Stand 09.12.2026. k185-Kinematik: omega_V^2 = 2 m^2 sinh(2 eta); Einheiten omega_T = 1.
   Erwartungswerte VOR dem Lauf notiert (aus run/k772_stdout.txt und k772b):
   Resonanz mit T (m=1): eta = 0.240606, gamma_L = 1.118034 (exakt sqrt(5)/2)
   Resonanz mit M (m=1): eta = 0.440687, gamma_L = 1.414214 (exakt sqrt(2)), doppelte Wurzel s = 1
   Fall 2 (Resonanz auf eta_target = 0.6175 = 247/400): m_T = 0.563656, m_M = 1.050997
   Naechster Kandidat der Vorab-Liste zu m_M: Log[3] (Abstand 0.0476), zweiter: 1 (0.0510). *)

etaTarget = 247/400;

etaT = ArcSinh[1/2]/2;
Print["K1 eta_T = ", N[etaT, 30], "   (Erwartung 0.240606)"];
Print["K1 gamma_L exakt sqrt(5)/2: ", FullSimplify[Cosh[ArcSinh[1/2]] == Sqrt[5]/2]];

Print["K2 M-Resonanz: s^2 - 2 s + 1 = ", Factor[s^2 - 2 s + 1], "   (doppelte Wurzel s = 1)"];
Print["K2 gamma_L exakt sqrt(2): ", FullSimplify[Cosh[ArcSinh[1]] == Sqrt[2]]];
etaM = ArcSinh[1]/2;
Print["K2 eta_M = ", N[etaM, 30], "   (Erwartung 0.440687)"];

lhs = 2 Sinh[2 etaM]; rhs = Cosh[2 etaM]^2;
Print["K3 direkt: 2 Sinh[2 eta_M] = ", N[lhs, 30], "  vs  Cosh^2 = ", N[rhs, 30],
  "  gleich: ", FullSimplify[lhs == rhs]];

mT = Sqrt[1/(2 Sinh[2 etaTarget])];
mM = Sqrt[Cosh[2 etaTarget]^2/(2 Sinh[2 etaTarget])];
Print["K4 m_T = ", N[mT, 30], "   (Erwartung 0.563656)"];
Print["K4 m_M = ", N[mM, 30], "   (Erwartung 1.050997)"];

vorab = {1/2, 1/Sqrt[2], 2/3, 3/4, 1, 5/4, 3/2, Log[2], Log[3], Sqrt[2], Sqrt[3], Pi/2, 5/4, 4/3};
abst = Sort[Table[{N[Abs[v - mM], 20], v}, {v, vorab}]];
Print["K5 naechster Kandidat: ", N[abst[[1, 2]], 10], "  Abstand = ", abst[[1, 1]],
  "   (Erwartung: Log[3] = 1.098612..., 0.0476)"];
Print["K5 zweiter: ", N[abst[[2, 2]], 10], "  Abstand = ", abst[[2, 1]],
  "   (Erwartung: 1, 0.0510)"];

Print["K6 omega_V^2 bei (m = 1, eta_M) = ", N[2 Sinh[2 etaM], 30], "   (= omega_M^2, Erwartung 2)"];

Print["Fazit: bestätigt, wenn K1 True, K2 beide True, K3 True, K4/K5/K6 mit Erwartung."];
