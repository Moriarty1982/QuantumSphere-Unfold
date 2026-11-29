(* k492b: unabhaengige Gegenprobe zu H275 (Wolfram Language). Ausgabe: k492b_out.txt *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString /@ {s}]];
(* A1: BPS-Fluss des Kinks = Boost-Fluss *)
pr["A1 DSolve phi' = 1 - phi^2, phi(0) = 0: ", InputForm[FullSimplify[DSolveValue[{f'[s] == 1 - f[s]^2, f[0] == 0}, f[s], s]]]];
pr["A1 Rest tanh(a+s) - (tanh a + tanh s)/(1 + tanh a tanh s) = ", FullSimplify[Tanh[a + s] - (Tanh[a] + Tanh[s])/(1 + Tanh[a] Tanh[s])]];
pr["A1 ArcTanh[1/2] - Log[3]/2 = ", FullSimplify[ArcTanh[1/2] - Log[3]/2]];
(* A2: Stufe als Boost *)
st[k1_, k2_] := {{k1 + k2, k2 - k1}, {k2 - k1, k1 + k2}}/(2 Sqrt[k1 k2]);
bo[e_] := {{Cosh[e], -Sinh[e]}, {-Sinh[e], Cosh[e]}};
pr["A2 Stufe - Boost(1/2 ln(k1/k2)) = ", FullSimplify[st[k1, k2] - bo[Log[k1/k2]/2], k1 > 0 && k2 > 0]];
pr["A2 zwei Stufen - Boost(eta1+eta2) = ", FullSimplify[st[k2, k3] . st[k1, k2] - bo[Log[k1/k3]/2], k1 > 0 && k2 > 0 && k3 > 0]];
pr["A2 Det = ", FullSimplify[Det[st[k1, k2]]], ";  r bei 3:1 = ", (3 - 1)/(3 + 1)];
(* A3: Bestand *)
zs[g_?NumericQ] := NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 40] - 1;
gL = g /. FindRoot[zs[g], {g, 1.8647}, WorkingPrecision -> 30];
bs = Sqrt[(gL - 1)/(gL + 1)];
pr["A3 gamma_L = ", N[gL, 12], "  beta_sym = ", N[bs, 12]];
pr["A3 symbolisch: (1-x)/(1+x) - Tanh[-Log[x]/2] = ", FullSimplify[(1 - x)/(1 + x) - Tanh[-Log[x]/2], 0 < x < 1]];
pr["A3 symbolisch: Sinh[2 ArcTanh[b]] Sinh[-Log[b]] = ", FullSimplify[Sinh[2 ArcTanh[b]] Sinh[-Log[b]], 0 < b < 1]];
pr["A3 1/x = ", N[1/bs^2, 10], "  e^(2 beta_sym) = ", N[Exp[2 bs], 10]];
(* A4: Lifshitz *)
lif[p_] := NIntegrate[k^2 Log[1 - p Exp[-2 k]], {k, 0, Infinity}, WorkingPrecision -> 30, PrecisionGoal -> 15];
pr["A4 symbolisch: Integrate[k^2 Exp[-2 n k]]/n summiert = -PolyLog[4,p]/4; Verhaeltnis bei p = -1: ", PolyLog[4, -1]/Zeta[4]];
pr["A4 numerisch p = -1: ", N[lif[-1]/lif[1], 12], ";  p = 1/4: ", N[lif[1/4]/lif[1], 12], " gegen ", N[PolyLog[4, 1/4]/Zeta[4], 12]];
pr["A4 gleiche Summe ln3, eta1 = ln3/4: ", N[PolyLog[4, Tanh[Log[3]/4] Tanh[3 Log[3]/4]]/Zeta[4], 10]];
(* B: Eckart-Form und ODE *)
k1 = 3; k2 = 1;
eck[a_] := Sinh[Pi a (k1 - k2)]/Sinh[Pi a (k1 + k2)];
ode[a_] := Module[{L = 45 a, sol, u, du, A, B},
  sol = NDSolveValue[{y''[x] + (k2^2 + (k1^2 - k2^2)/(1 + Exp[-x/a])) y[x] == 0, y[L] == Exp[I k1 L], y'[L] == I k1 Exp[I k1 L]}, y, {x, -L, L},
    WorkingPrecision -> 30, PrecisionGoal -> 14, AccuracyGoal -> 14, MaxSteps -> 10^6];
  u = sol[-L]; du = sol'[-L];
  A = (u + du/(I k2)) Exp[I k2 L]/2; B = (u - du/(I k2)) Exp[-I k2 L]/2;
  {Abs[B/A], Abs[1/A]}];
Do[With[{v = ode[a]}, pr["B a = ", N[a, 3], ": |r| ODE = ", N[v[[1]], 12], "  Eckart = ", N[eck[a], 12], "  |t| aussen->innen = ", N[v[[2]], 10]]], {a, {1/1000, 1/10, 1}}];
pr["B Grenzwerte: Limit a->0 Eckart = ", Limit[eck[a], a -> 0], ";  1/Sqrt[3] = ", N[1/Sqrt[3], 10]];
(* C *)
pr["C Omega = ", N[ProductLog[1], 10], "  ln(1+sqrt2) = ", N[Log[1 + Sqrt[2]], 10], "  (2/Pi) ln(1+sqrt2) = ", N[2 Log[1 + Sqrt[2]]/Pi, 10], "  tanh(1/2) = ", N[Tanh[1/2], 10]];
pr["C phi^6: DSolve-Probe phi = Sqrt[(1+Tanh[s])/2]: Rest phi' - phi(1-phi^2) = ", FullSimplify[D[Sqrt[(1 + Tanh[s])/2], s] - Sqrt[(1 + Tanh[s])/2] (1 - (1 + Tanh[s])/2)]];
pr["C phi^6 Anschluss: ", N[ArcTanh[1/2]/(2 Sqrt[2]), 10], ";  Sinus-Gordon: psi = (4 ArcTan[E^x])/Pi - 1 = 1/2 bei x = ", FullSimplify[x /. First@Solve[4 ArcTan[Exp[x]]/Pi - 1 == 1/2 && x > 0, x, Reals]]];
pr["C Zaehlsumme bei gamma(ln3/2) = ", N[zs[(1 + (Log[3]/2)^2)/(1 - (Log[3]/2)^2)], 6], ";  beta_sym - ln3/2 = ", N[bs - Log[3]/2, 6]];
(* E *)
pr["E Turm innen: ", N[NestList[ArcTanh, 1/2, 5], 9]];
pr["E Turm aussen: ", N[NestList[Tanh, 1/2, 6], 9]];
pr["E artanh(ln3/2) - artanh(beta_sym) = ", N[ArcTanh[Log[3]/2] - ArcTanh[bs], 4], ";  tanh(beta_sym) = ", N[Tanh[bs], 10]];
pr["Kontrolle: ln(1+sqrt2)/cos(theta_W) - 1 = ", N[Log[1 + Sqrt[2]]/(gL/Sqrt[1 + gL^2]) - 1, 4]];
StringRiffle[out, "\n"]
