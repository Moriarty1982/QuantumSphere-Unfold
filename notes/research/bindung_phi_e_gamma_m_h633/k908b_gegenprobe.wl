(* k908b  Wolfram-Gegenprobe zu k908 (Test H633). Unabhaengig neu aufgesetzt; keine Datei von k908 gelesen.
   beta_Z = 0.5494056410 ist der Bestandswert (Wurzel der Zaehlgleichung), hier zusaetzlich aus der Gleichung geprueft.
   L3/L4: M = C(rho,delta) + P wie k525_modell (E1,E2, lam = 2/3, a0 = 30 Grad); Fit hier ueber Spur(M^2) und det(M)
   (Spur(M) = 3, alle Eigenwerte positiv), nicht ueber kleinste Quadrate. p_c (Zufallszahlen numpy) wird nicht nachgerechnet. *)
wp = 40;
pr[name_, v_] := Print[name <> " = " <> ToString[v, CForm]];
num[v_, d_ : 16] := N[v, d];
{me, mmu, mtau} = {51099895/10^8, 1056583755/10^7, 177693/100};
{sme, smmu, smtau} = {15/10^11, 23/10^7, 9/100};
z3 = 395773407/10^10;
sphi = {78/10^8, 16/10^7};

(* a: Identitaet *)
sol = Solve[3 th == Pi/4 - g/2, th][[1]];
Print["Identitaet: (pi/12 - theta_e) - g/6 = ", FullSimplify[(Pi/12 - (th /. sol)) - g/6]];
gT = Log[2]/(Pi Sqrt[3]);
bZ = 5494056410/10^10; bW = Log[3]/2;
gL[b_] := (1 + b^2)/(1 - b^2);
gZ = N[gL[bZ] gT, wp]; gW = N[gL[bW] gT, wp];
gLc = gg /. FindRoot[Sum[2^(1 - gg Sqrt[N[k (k + 2)/3, wp]]), {k, 1, 1500}] == 1, {gg, 186/100}, WorkingPrecision -> 25];
pr["gamma_L_count", N[gLc, 15]];
pr["gamma_L_betaZ", N[gL[bZ], 16]];
pr["gamma_Z", num[gZ]]; pr["gamma_W", num[gW]];
xZ = gZ/6; xW = gW/6;
pr["x_gamma_Z", num[xZ]]; pr["x_gamma_W", num[xW]];
pr["gstar_Z3", N[6 z3, 12]];

roots[r2_, t_] := Table[1 + 2 Sqrt[r2] Cos[t + 2 Pi i/3], {i, 0, 2}];
srt[r2_?NumericQ, t_?NumericQ] := Sort[N[roots[r2, t]^2, wp]];  (* N vor Sort *)
ratio[r2_?NumericQ, t_?NumericQ] := Module[{m = srt[r2, t]}, m[[1]]/m[[2]]];
mtauH[g_] := Module[{t, r, m},
  t = N[(Pi/4 - g/2)/3, wp];
  r = rr /. FindRoot[ratio[rr, t] == me/mmu, {rr, 1/2, 1/2 + 1/10^4}, WorkingPrecision -> 35, AccuracyGoal -> 25, Method -> "Secant"];
  m = srt[r, t]; {m[[3]]/m[[2]] mmu, r}];
{mtZ, r2Z} = mtauH[gZ]; {mtW, r2W} = mtauH[gW];
pr["mtau_Z", num[mtZ]]; pr["mtau_W", num[mtW]];
pr["z_mtau_Z", N[(mtZ - mtau)/smtau, 12]]; pr["z_mtau_W", N[(mtW - mtau)/smtau, 12]];

(* L1: Fourier, r^2 frei; Reihenfolge tau, e, mu *)
fourier[v_] := Module[{mu, c}, mu = Total[v]/3; c = Sum[v[[k + 1]] Exp[-2 Pi I k/3], {k, 0, 2}]/3/mu; N[{Arg[c], Abs[c]^2}, wp]];
l1f[m_] := N[Pi/12 - fourier[N[Sqrt[{m[[3]], m[[1]], m[[2]]}], wp + 10]][[1]], wp];
(* L2: K = 2/3, nur m_e/m_mu *)
l2f[m_] := Module[{t}, t = tt /. FindRoot[ratio[1/2, tt] == m[[1]]/m[[2]], {tt, 2222/10^4, 2223/10^4}, WorkingPrecision -> 35, AccuracyGoal -> 28, PrecisionGoal -> 28, Method -> "Secant"]; N[Pi/12, 35] - t];

(* volles Modell *)
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; tm2 = tm . tm;
u[i_, j_] := SparseArray[{{i, j} -> 1}, {3, 3}] // Normal;
k2 = I (-u[1, 2] + u[2, 1] + u[2, 3] - u[3, 2])/Sqrt[2];
e1m = k2/Sqrt[2];
e2m = I (u[1, 2] - u[2, 1] + u[2, 3] - u[3, 2])/(2 Sqrt[3]) - I (u[1, 3] - u[3, 1])/Sqrt[3];
cm[rho_, d_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm2);
pm[x_] := Module[{kap = (2/3) 6 Sqrt[2/3] Sin[x/2], a = -30 Degree - x/2}, N[kap (Cos[a] e1m + Sin[a] e2m), wp + 5]];
Print["Spur(E1), Spur(E2) = ", Simplify[{Tr[e1m], Tr[e2m]}]];
fit[x_, m_] := Module[{s, mu, p, t2, dt, sol2, rh, de},
  s = N[Sqrt[m], wp]; mu = 3/Total[s]; p = pm[x];
  t2 = mu^2 Total[s^2]; dt = mu^3 Times @@ s;
  sol2 = FindRoot[{Re[Tr[MatrixPower[cm[rh, de] + p, 2]]] == t2, Re[Det[cm[rh, de] + p]] == dt},
    {rh, N[9993003786/10^10, 35]}, {de, N[2314964928206/10^12, 35]}, WorkingPrecision -> 35, AccuracyGoal -> 26, PrecisionGoal -> 26];
  {rh, de} /. sol2];
xC[x_, m_] := N[Pi/12, 35] - (fit[x, m][[2]] - 2 N[Pi, 35]/3);
l3f[m_] := xC[l2f[m], m];
evM[m_] := Module[{x, f, mat}, x = l2f[m]; f = fit[x, m]; mat = cm[f[[1]], f[[2]]] + pm[x]; Sort[Re[N[Eigenvalues[mat], 30]]]];
l4f[m_] := Module[{ev, best},
  ev = evM[m];
  (* Permutation, deren Fourier-Phase am naechsten bei 0,2222 liegt *)
  best = First[SortBy[Permutations[ev], Abs[Mod[fourier[#][[1]], 2 Pi] - 2222/10^4] &]];
  N[Pi/12, 30] - Mod[fourier[best][[1]], 2 Pi]];

vals = {me, mmu, mtau}; errs = {sme, smmu, smtau};
sig[f_, sc_] := Module[{parts},
  parts = Table[Module[{h = errs[[i]] sc[[i]] UnitVector[3, i]}, (f[vals + h] - f[vals - h])/(2 sc[[i]])], {i, 3}];
  Sqrt[Total[parts^2]]];
l1 = l1f[vals]; s1 = sig[l1f, {1, 1, 1}];
l2 = l2f[vals]; s2 = sig[l2f, {1000, 1000, 1}];
l3 = l3f[vals]; s3 = sig[l3f, {1000, 1000, 1}];
l4 = l4f[vals]; s4 = sig[l4f, {1000, 1000, 1}];
ev = evM[vals]; Print["Eigenwerte M = ", N[ev, 10]];
pr["r2_L1", N[fourier[N[Sqrt[{mtau, me, mmu}], wp]][[2]], 12]];
Print["L4 - L1 = ", N[l4 - l1, 5]];
q = {{"L1", l1, s1}, {"L2", l2, s2}, {"L3", l3, s3}, {"L4", l4, s4}};
cover = {};
Do[Module[{n = e[[1]], v = e[[2]], sl = e[[3]], sm, gZs = gZ, gs},
  sm = Max[sl, sphi];
  pr[n, num[v, 14]]; pr["s" <> n, N[sl, 8]];
  pr["z_" <> n <> "_Z", N[(v - xZ)/sm, 10]]; pr["z_" <> n <> "_W", N[(v - xW)/sm, 10]];
  pr["fstar_" <> n, N[v/gZ, 12]]; pr["sfstar_" <> n, N[sm/gZ, 6]];
  pr["gstar_" <> n, N[6 v, 12]]; pr["sgstar_" <> n, N[6 sm, 6]];
  AppendTo[cover, {Max[v - 2 sm, 35/1000], Min[v + 2 sm, 45/1000]}]], {e, q}];
cov = Total[(#[[2]] - #[[1]]) & /@ (List @@ (IntervalUnion @@ (Interval /@ N[cover, 30])))]/(1/100);
pr["abdeckung_c", N[cov, 8]];
