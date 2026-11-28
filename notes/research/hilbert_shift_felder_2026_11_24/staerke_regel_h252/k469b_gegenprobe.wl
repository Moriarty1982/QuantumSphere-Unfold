(* k469b: Gegenprobe zu H252 (eigener Massenfit wie k466b). Aufruf: wolframscript -file k469b_gegenprobe.wl > k469b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
K2 = I {{0, -1, 0}, {1, 0, 1}, {0, -1, 0}}/2;
e2 = I {{0, 1/(2 Sqrt[3]), -1/Sqrt[3]}, {-1/(2 Sqrt[3]), 0, 1/(2 Sqrt[3])}, {1/Sqrt[3], -1/(2 Sqrt[3]), 0}};
xL = 0.0395773407; me = 0.51099895; mmu = 105.6583755; mtau = 1776.93; tgt = Sqrt[{me, mmu}/mtau];
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T . T);
lam[d_] := 1 + Sqrt[2] Cos[d + 2 Pi Range[0, 2]/3];
Nh[dnu_] := Module[{l = SortBy[N[lam[dnu], 30], Abs], c, b}, c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
eigsorted[M_] := Module[{es = Eigensystem[N[M, 30]], ord}, ord = Ordering[Abs[es[[1]]]]; {es[[1, ord]], Normalize /@ es[[2, ord]]}];
fres[P_, r_?NumericQ, d_?NumericQ, j_] := Module[{ev = Sort[Abs[Eigenvalues[N[Cm[r, d] + P, 25]]]]}, (ev[[;; 2]]/ev[[3]] - tgt)[[j]]];
Un = Transpose[eigsorted[Nh[Pi/6 - xL]][[2]]];
s13[P_] := Module[{sol, Ue, V},
   sol = FindRoot[{fres[P, rhoS, delS, 1] == 0, fres[P, rhoS, delS, 2] == 0}, {{rhoS, 0.9995}, {delS, 2.3154}}, WorkingPrecision -> 20, AccuracyGoal -> 14];
   Ue = Transpose[eigsorted[Cm[rhoS, delS] + P /. sol][[2]]]; V = ConjugateTranspose[Ue] . Un; Abs[V[[1, 3]]]^2];
nK = Sqrt[2]; (* |K-2| = Sqrt2, K2 hier Frobenius-normiert: Norm[K2,"Frobenius"] = 1 *)
s0 = s13[0 K2];
g[D_] := (s13[10^-3 D] - s13[-10^-3 D])/(2 10^-3);
gK = g[K2]; gE = g[e2];
Print["A  s13(0) = ", N[s0, 8], ";  g(K2) = ", N[gK, 6], ", g(e2) = ", N[gE, 6], ", |g(e2)/g(K2)| = ", N[Abs[gE/gK], 5]];
s207 = s13[N[Tan[xL] nK] K2];
sk[k_?NumericQ] := s13[k N[Cos[-Pi/6] K2 + Sin[-Pi/6] e2]] - s207;
ks = k /. FindRoot[sk[k] == 0, {k, 0.062, 0.064}];
kiii = N[Tan[xL] nK/Cos[Pi/6]];
Print["B  s13(H207) = ", N[s207, 8], ";  kappa*(a = -30) = ", NumberForm[ks, 8], ", kappa_iii = ", NumberForm[kiii, 8], ", Abweichung % = ", NumberForm[100 (ks/kiii - 1), 5]];
