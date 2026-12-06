(* k727b (H496): Wolfram-Gegenprobe zu k727. Matrizen T, E1, E2 selbst ausgeschrieben (aus k525_modell.py abgelesen). *)
Eij[i_, j_] := Module[{m = ConstantArray[0, {3, 3}]}, m[[i, j]] = 1; m];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
K2m = I (-Eij[1, 2] + Eij[2, 1] + Eij[2, 3] - Eij[3, 2])/Sqrt[2];
E1 = K2m/Sqrt[2];
E2 = I (Eij[1, 2] - Eij[2, 1] + Eij[2, 3] - Eij[3, 2])/(2 Sqrt[3]) - I (Eij[1, 3] - Eij[3, 1])/Sqrt[3];
C0[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
Pm[k_, a_, s_] := s k (Cos[a] E1 + Sin[a] E2);
Mm[r_, d_, k_, a_, s_] := C0[r, d] + Pm[k, a, s];
Print["K1 symbolisch (rho,delta,kappa,a,s reell):"];
Assume[Element[{r, d, k, a, s}, Reals]];
Mx = Mm[r, d, k, a, s];
simp = FullSimplify[ComplexExpand[#]] &;
Print["hermitesch: ", simp[Mx - ConjugateTranspose[Mx]] === ConstantArray[0, {3, 3}]];
Print["Spur C = ", simp[Tr[C0[r, d]]], "; Spur P = ", simp[Tr[Pm[k, a, s]]]];
Print["Spur C^2 = ", simp[Tr[C0[r, d].C0[r, d]]]];
Print["Spur C.P = ", simp[Tr[C0[r, d].Pm[k, a, s]]]];
Print["Spur P^2 = ", simp[Tr[Pm[k, a, s].Pm[k, a, s]]]];
Print["Spur E1^2, E2^2, E1.E2 = ", simp[Tr[E1.E1]], ", ", simp[Tr[E2.E2]], ", ", simp[Tr[E1.E2]]];
Print["Spur M^2 = ", simp[Tr[Mx.Mx]]];
Print["det M = ", simp[Det[Mx]]];
Print["Loesung rho^2 (s=1): ", Solve[(3 + 3 rr + k^2)/9 == 2/3, rr]];
(* Seed *)
mp = 40;
me = SetPrecision[51099895/10^8, mp]; mmu = SetPrecision[1056583755/10^7, mp]; mtau = SetPrecision[177693/100, mp];
lam[th_, kk_] := 1 + Sqrt[2] Cos[th + 2 Pi kk/3];
th = th /. FindRoot[(lam[th, 1]/lam[th, 2])^2 == me/mmu, {th, 0.2222`40}, WorkingPrecision -> mp, AccuracyGoal -> 35, PrecisionGoal -> 35];
phi = Pi/12 - th;
Print["theta = ", N[th, 25], "; phi = ", N[phi, 20]];
{lE, lM, lT} = {lam[th, 1], lam[th, 2], lam[th, 0]};
Print["Seed-Eigenwerte: ", N[{lE, lM, lT}, 15], " Summe ", N[lE + lM + lT, 15], " Summe Quadrate ", N[lE^2 + lM^2 + lT^2, 15]];
Print["m_tau Koide = ", N[mmu (lT/lM)^2, 12]];
kap = 2/3 6 Sqrt[2/3] Sin[phi/2]; aa = -Pi/6 - phi/2;
Print["kappa = ", N[kap, 20]];
rhoCF = Sqrt[1 - kap^2/3];
Print["rho geschlossen = ", N[rhoCF, 22]];
(* delta aus Kubik *)
xs = xx /. NSolve[4 rhoCF^3 xx^3 + (-3 rhoCF^3 + kap^2 rhoCF/2) xx - Cos[3 th] == 0, xx, WorkingPrecision -> mp];
Print["cos(delta)-Wurzeln: ", N[xs, 15]];
Print["delta (Grad) Klassen: ", N[ArcCos[xs]/Degree, 18], " ; theta+120 Grad = ", N[th/Degree + 120, 18]];
(* Seed-Fit direkt (Eigenwerte) *)
evs[rv_?NumericQ, dl_?NumericQ] := Sort[Re[Eigenvalues[N[Mm[rv, dl, kap, aa, 1], mp]]], Abs[#1] < Abs[#2] &];
res[rv_?NumericQ, dl_?NumericQ] := With[{e = evs[rv, dl]}, {e[[1]]/e[[3]] - lE/lT, e[[2]]/e[[3]] - lM/lT}];
(* Erstlauf mit Standardmethode von FindRoot (Sekanten) konvergierte auf die falsche Wurzel rho = 0,0179; daher Newton *)
fit = FindRoot[res[rr, dd] == {0, 0}, {{rr, 1}, {dd, th + 2 Pi/3}}, WorkingPrecision -> mp, AccuracyGoal -> 30, PrecisionGoal -> 30, Method -> "Newton"];
Print["Seed-Fit: rho = ", N[rr /. fit, 22], ", delta = ", N[(dd /. fit)/Degree, 18], " Grad; Residuum ", N[res[rr /. fit, dd /. fit], 3]];
Print["Rest rho_Fit - rho_geschl. = ", N[(rr /. fit) - rhoCF, 5]];
Print["Eigenwerte: ", N[evs[rr /. fit, dd /. fit], 15], " Seed ", N[{lE, lM, lT}, 15]];
Print["det M seed fit = ", N[Det[N[Mm[rr /. fit, dd /. fit, kap, aa, 1], mp]], 18], " ; Produkt Seed = ", N[lE lM lT, 18]];
phi0 = SetPrecision[0.0395773407`, mp];
kap0 = 2/3 6 Sqrt[2/3] Sin[phi0/2]; aa0 = -Pi/6 - phi0/2;
evs0[rv_?NumericQ, dl_?NumericQ] := Sort[Re[Eigenvalues[N[Mm[rv, dl, kap0, aa0, 1], mp]]], Abs[#1] < Abs[#2] &];
resT[rv_?NumericQ, dl_?NumericQ, mt_?NumericQ] := With[{e = evs0[rv, dl], tgv = Sqrt[{me, mmu, mt}]/Sqrt[mt]}, {e[[1]]/e[[3]] - tgv[[1]], e[[2]]/e[[3]] - tgv[[2]]}];
fit3 = FindRoot[resT[rr, dd, mtau] == {0, 0}, {{rr, 1}, {dd, th + 2 Pi/3}}, WorkingPrecision -> mp, AccuracyGoal -> 30, PrecisionGoal -> 30, Method -> "Newton"];
Print["K0 Fit gemessene Massen: rho = ", N[rr /. fit3, 12], ", delta = ", N[(dd /. fit3)/Degree, 12], " Grad; Eigenwerte ", N[evs0[rr /. fit3, dd /. fit3], 10]];
Print["K_M gemessen - 2/3 = ", N[Total[evs0[rr /. fit3, dd /. fit3]^2]/9 - 2/3, 6]];
tauvar = Table[Module[{f}, f = FindRoot[resT[rr, dd, mtau + dm] == {0, 0}, {{rr, 1}, {dd, th + 2 Pi/3}}, WorkingPrecision -> mp, AccuracyGoal -> 30, PrecisionGoal -> 30, Method -> "Newton"];
  {N[dm, 3], N[rr /. f, 10], N[(dd /. f)/Degree, 10]}], {dm, {-9/100, 0, 9/100}}];
Print["m_tau-Variation (dm, rho, delta Grad): ", tauvar];
Print["sigma(rho) = ", N[Abs[tauvar[[1, 2]] - tauvar[[3, 2]]]/2, 4], "; sigma(delta) Grad = ", N[Abs[tauvar[[1, 3]] - tauvar[[3, 3]]]/2, 4]];
sv = {lE, lM, lT};
Do[
  c = 3/(eps . sv); rho2 = (6 c^2 - 3 - kap^2)/3;
  rh = Sqrt[rho2]; Dp = c^3 Times @@ eps (lE lM lT);
  rhs = (Dp - 1 + 3 rho2/2 + kap^2/2) Sqrt[2];
  xr = xx /. NSolve[4 rh^3 xx^3 + (-3 rh^3 + kap^2 rh/2) xx - rhs == 0, xx, WorkingPrecision -> 30];
  dg = Sort[Flatten[{ArcCos[xr]/Degree, 360 - ArcCos[xr]/Degree}]];
  Print["Muster ", eps, ": c = ", N[c, 10], " rho = ", N[rh, 12], " delta (Grad) = ", N[dg, 10], " rho(t=0) = ", N[Sqrt[(6 c^2 - 3)/3], 10]];
  Do[ev = Sort[Eigenvalues[N[Mm[rh, dl Degree, kap, aa, 1], 30]]];
     Print["   delta ", N[dl, 8], ": Eigenwerte ", N[ev, 8], " Verhaeltnis-Rest ", N[Max[Abs[Sort[Abs[ev]]/Max[Abs[ev]] - Sort[sv]/lT]], 3]], {dl, dg}],
  {eps, {{1, 1, 1}, {-1, 1, 1}, {1, -1, 1}, {1, 1, -1}}}];
Print["K5: N_C = 9(1-rho^2) bei rho = 0.9993003786: ", N[9 (1 - 0.9993003786^2), 8], "; N_M = 9(1-rho^2) - 3 kappa0^2 = ", N[9 (1 - 0.9993003786^2) - 3 kap0^2, 8]];
