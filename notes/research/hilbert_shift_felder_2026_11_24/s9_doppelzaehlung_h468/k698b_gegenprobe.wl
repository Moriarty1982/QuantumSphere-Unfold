(* k698b (H468): Gegenprobe zu k698 in Wolfram Language, 30 Stellen. Z01-Konfiguration der Kette ohne S9 (zwei Laeufe im selben Skript: Lauf 1 Basis, Lauf 2 Basis und Partner B2; je in frischem Kernel ausgewertet):
   t = 0, g, a = -30 Grad - x/2, s_b = +1, (s, sign delta_e) = (-1, -1) aus S8 (k658), K = 2/3, lam = 2/3, x = phi.
   Eigene Neuberechnung (kein Import): Brannen-Wurzeln -> N-hat, Massenanpassung der geladenen Leptonen, V = Ue^+ Un, Winkel, delta_CP, J. *)
prec = 60;
x = N[395773407/10^10, prec];
me = N[51099895/10^8, prec]; mmu = N[1056583755/10^7, prec]; mtau = N[177693/10^2, prec];
K = 2/3; lam = 2/3; r2 = Sqrt[2]; r3 = Sqrt[3];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; T2 = T . T;
E1m[i_, j_] := SparseArray[{{i, j} -> 1}, {3, 3}] // Normal;
K2m = I (-E1m[1, 2] + E1m[2, 1] + E1m[2, 3] - E1m[3, 2])/r2;
Ea1 = K2m/r2;
Ea2 = I (E1m[1, 2] - E1m[2, 1] + E1m[2, 3] - E1m[3, 2])/(2 r3) - I (E1m[1, 3] - E1m[3, 1])/r3;
Cmat[rho_, d_] := IdentityMatrix[3] + rho/r2 (Exp[I d] T + Exp[-I d] T2);
kap = lam 6 Sqrt[2/3] Sin[x/2];
a0 = -N[30 Degree, prec] - x/2;
sGain = -1; sdE = -1; sb = 1;
aeff = a0 + If[sGain < 0, Pi, 0];
P = kap (Cos[aeff] Ea1 + Sin[aeff] Ea2);
Print["a(Z01) [Grad] = ", N[a0 180/Pi, 20], "  a_eff [Grad] = ", N[aeff 180/Pi, 20], "  kappa = ", N[kap, 20]];
Print["P hermitesch: ", Max[Abs[Flatten[P - ConjugateTranspose[P]]]] < 10^-50];
(* Nhat *)
w = Sqrt[6 K - 2];
brannen[dl_] := Table[1 + w Cos[dl + 2 Pi k/3], {k, 0, 2}];
lv = SortBy[brannen[Pi/6 - x], Abs];
c = lv[[1]] - 1;
b2 = ((lv[[2]] - lv[[3]])^2 - c^2)/8;
b = sb Sqrt[b2];
Nh = {{1, b, c}, {b, 1, -b}, {c, -b, 1}};
Print["Nhat Eigenwerte (sortiert) = ", N[SortBy[Eigenvalues[Nh], Abs], 20], "  Brannen-Wurzeln = ", N[lv, 20]];
(* Massenanpassung *)
tgt = Sqrt[{me, mmu, mtau}]/Sqrt[mtau];
ev[rho_?NumericQ, d_?NumericQ] := Module[{M = N[Cmat[rho, sdE d] + P, prec], v},
  v = Sort[Abs[Eigenvalues[M]]]; v];
f1[rho_?NumericQ, d_?NumericQ] := (ev[rho, d][[1]]/ev[rho, d][[3]] - tgt[[1]])/tgt[[1]];
f2[rho_?NumericQ, d_?NumericQ] := (ev[rho, d][[2]]/ev[rho, d][[3]] - tgt[[2]])/tgt[[2]];
startD = N[Pi/12 - x + 2 Pi/3, prec];
sol = FindRoot[{f1[r, d] == 0, f2[r, d] == 0}, {{r, 1, 1.05}, {d, startD, startD + 0.01}}, WorkingPrecision -> 50, AccuracyGoal -> 35, PrecisionGoal -> 35, MaxIterations -> 100];
rho0 = r /. sol; d0 = d /. sol;
Print["rho = ", N[rho0, 25], "  delta_e (Fit-Parameter d) = ", N[d0, 25], "  Fit-Rest = ", N[{f1[rho0, d0], f2[rho0, d0]}, 5]];
eigsorted[M_] := Module[{es = Eigensystem[N[M, prec]], idx},
  idx = Ordering[Abs[es[[1]]]]; Transpose[Normalize /@ es[[2, idx]]]];  (* Spalten = Eigenvektoren, nach |lambda| sortiert *)
Ue = eigsorted[Cmat[rho0, sdE d0] + P];
Un = eigsorted[Nh];
V = ConjugateTranspose[Ue] . Un;
P2 = Abs[V]^2;
s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
Jm = Im[V[[1, 1]] V[[2, 2]] Conjugate[V[[1, 2]]] Conjugate[V[[2, 1]]]];
den = Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13);
sind = Jm/den;
c23sq = 1 - s23; c12sq = 1 - s12;
cosd = (P2[[2, 1]] - s12 c23sq - c12sq s23 s13)/(2 Sqrt[s12 c12sq s23 c23sq s13]);
dcp = Mod[ArcTan[cosd, sind] 180/Pi, 360];
Print["sin^2 th12 = ", N[s12, 30]];
Print["sin^2 th13 = ", N[s13, 30]];
Print["sin^2 th23 = ", N[s23, 30]];
Print["sin dCP    = ", N[sind, 30]];
Print["cos dCP    = ", N[cosd, 30]];
Print["dCP [Grad] = ", N[dcp, 30]];
Print["J_PMNS     = ", N[Jm, 30]];
Print["sin^2 + cos^2 - 1 = ", N[sind^2 + cosd^2 - 1, 5]];
Print["Differenz sin dCP gegen Python (-0.979887674251): ", N[sind + 0.979887674251, 5]];
Print["sin dCP < 0: ", sind < 0, "; J_PMNS < 0: ", Jm < 0];

(* ================= Lauf 2 (frischer Kernel): Basis und Partner B2 in einer Funktion ================= *)
prec = 60;
x = N[395773407/10^10, prec];
me = N[51099895/10^8, prec]; mmu = N[1056583755/10^7, prec]; mtau = N[177693/10^2, prec];
K = 2/3; lam = 2/3; r2 = Sqrt[2]; r3 = Sqrt[3];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; T2 = T . T;
E1m[i_, j_] := SparseArray[{{i, j} -> 1}, {3, 3}] // Normal;
K2m = I (-E1m[1, 2] + E1m[2, 1] + E1m[2, 3] - E1m[3, 2])/r2;
Ea1 = K2m/r2;
Ea2 = I (E1m[1, 2] - E1m[2, 1] + E1m[2, 3] - E1m[3, 2])/(2 r3) - I (E1m[1, 3] - E1m[3, 1])/r3;
Cmat[rho_, d_] := IdentityMatrix[3] + rho/r2 (Exp[I d] T + Exp[-I d] T2);
kap = lam 6 Sqrt[2/3] Sin[x/2];
a0 = -N[30 Degree, prec] - x/2;
sGain = -1; sdE = -1;
w = Sqrt[6 K - 2];
lv = SortBy[Table[1 + w Cos[Pi/6 - x + 2 Pi k/3], {k, 0, 2}], Abs];
c = lv[[1]] - 1; b2 = ((lv[[2]] - lv[[3]])^2 - c^2)/8;
tgt = Sqrt[{me, mmu, mtau}]/Sqrt[mtau];
startD = N[Pi/12 - x + 2 Pi/3, prec];
eigsorted[M_] := Module[{es = Eigensystem[N[M, prec]], idx}, idx = Ordering[Abs[es[[1]]]]; Transpose[Normalize /@ es[[2, idx]]]];
branch[sbv_, aa_] := Module[{ae, Pm, Nm, bb, evf, h1, h2, sl, rr, dd, Uec, Unc, Vm, P2m, t13, t12, t23, Jv, sdv, cdv},
  ae = aa + If[sGain < 0, Pi, 0];
  Pm = kap (Cos[ae] Ea1 + Sin[ae] Ea2);
  bb = sbv Sqrt[b2]; Nm = {{1, bb, c}, {bb, 1, -bb}, {c, -bb, 1}};
  evf[rho_?NumericQ, d_?NumericQ] := Sort[Abs[Eigenvalues[N[Cmat[rho, sdE d] + Pm, prec]]]];
  h1[rho_?NumericQ, d_?NumericQ] := (evf[rho, d][[1]]/evf[rho, d][[3]] - tgt[[1]])/tgt[[1]];
  h2[rho_?NumericQ, d_?NumericQ] := (evf[rho, d][[2]]/evf[rho, d][[3]] - tgt[[2]])/tgt[[2]];
  sl = FindRoot[{h1[r, d] == 0, h2[r, d] == 0}, {{r, 1, 1.05}, {d, startD, startD + 0.01}}, WorkingPrecision -> 50, AccuracyGoal -> 35, PrecisionGoal -> 35, MaxIterations -> 100];
  rr = r /. sl; dd = d /. sl;
  Uec = eigsorted[Cmat[rr, sdE dd] + Pm]; Unc = eigsorted[Nm];
  Vm = ConjugateTranspose[Uec] . Unc; P2m = Abs[Vm]^2;
  t13 = P2m[[1, 3]]; t12 = P2m[[1, 2]]/(1 - t13); t23 = P2m[[2, 3]]/(1 - t13);
  Jv = Im[Vm[[1, 1]] Vm[[2, 2]] Conjugate[Vm[[1, 2]]] Conjugate[Vm[[2, 1]]]];
  sdv = Jv/(Sqrt[t12 (1 - t12) t23 (1 - t23) t13] (1 - t13));
  cdv = (P2m[[2, 1]] - t12 (1 - t23) - (1 - t12) t23 t13)/(2 Sqrt[t12 (1 - t12) t23 (1 - t23) t13]);
  {t12, t13, t23, sdv, Mod[ArcTan[cdv, sdv] 180/Pi, 360], Jv}];
base = branch[1, a0];
part = branch[-1, Pi - a0];
Print["Basis  (s_b=+1, a=Z01):       s12,s13,s23,sin d,dCP,J = ", N[base, 25]];
Print["Partner(s_b=-1, a->180-a):    s12,s13,s23,sin d,dCP,J = ", N[part, 25]];
Print["max |Winkel Basis - Partner| = ", N[Max[Abs[base[[1 ;; 3]] - part[[1 ;; 3]]]], 5], "; sin d(Basis)+sin d(Partner) = ", N[base[[4]] + part[[4]], 5]];
Print["Basis: sin dCP < 0: ", base[[4]] < 0, "; J_PMNS < 0: ", base[[6]] < 0, "; Partner sin dCP > 0: ", part[[4]] > 0];
Print["Mit S9 (J_CKM > 0 <=> sin dPMNS < 0): Basis gibt J_CKM > 0: ", base[[4]] < 0, "; Partner gaebe J_CKM < 0; PDG J_CKM = 3.08e-5 > 0."];
