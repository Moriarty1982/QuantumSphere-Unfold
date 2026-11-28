(* k466b: Gegenprobe zu H249. Aufruf: wolframscript -file k466b_gegenprobe.wl > k466b_out.txt
   A symbolisch, B exakt, C/D unabhaengig (eigener Massenfit mit FindRoot, eigene Diagonalisierung). *)
o[d_, k_] := Cos[d + 2 Pi k/3];
cc[d_] := -Sqrt[2] Sin[d + Pi/6]; bb2[d_] := Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2;
Print["A  c - Sqrt2 o1 = ", FullSimplify[cc[d] - Sqrt[2] o[d, 1]], ";  b^2 + o0 o2 = ", FullSimplify[bb2[d] + o[d, 0] o[d, 2]],
  ";  b^2 - (3/4 - o1^2) = ", FullSimplify[bb2[d] - (3/4 - o[d, 1]^2)]];
NN[d_] := {{1, Sqrt[bb2[d]], cc[d]}, {Sqrt[bb2[d]], 1, -Sqrt[bb2[d]]}, {cc[d], -Sqrt[bb2[d]], 1}};
Print["A  N^ v0 - (1 + Sqrt2 o1) v0 = ", FullSimplify[NN[d] . {1, 0, 1}/Sqrt[2] - (1 + Sqrt[2] o[d, 1]) {1, 0, 1}/Sqrt[2]]];
Print["A  o2(Pi/6 - x) + Sin[x] = ", FullSimplify[o[Pi/6 - x, 2] + Sin[x]]];
(* B *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
K2 = I {{0, -1, 0}, {1, 0, 1}, {0, -1, 0}}/2;
e2 = I {{0, 1/(2 Sqrt[3]), -1/Sqrt[3]}, {-1/(2 Sqrt[3]), 0, 1/(2 Sqrt[3])}, {1/Sqrt[3], -1/(2 Sqrt[3]), 0}};
ip[a_, b_] := Re[Tr[ConjugateTranspose[a] . b]];
Print["B  Normen und Orthogonalitaet: ", {ip[K2, K2], ip[e2, e2], ip[K2, e2]}];
MB = Table[FullSimplify[ip[ea, T . eb . Transpose[T]]], {ea, {K2, e2}}, {eb, {K2, e2}}];
Print["B  T-Konjugation auf (K2, e2): ", MB, ";  Drehwinkel (Grad): ", FullSimplify[ArcTan[MB[[1, 1]], MB[[2, 1]]]/Degree]];
Print["B  Rest ausserhalb G_anti: ", FullSimplify[Norm[Flatten[T . K2 . Transpose[T] - MB[[1, 1]] K2 - MB[[2, 1]] e2]]]];
(* C/D *)
xL = 0.0395773407; me = 0.51099895; mmu = 105.6583755; mtau = 1776.93; dm31 = 2.511*^-3;
tgt = Sqrt[{me, mmu}/mtau];
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T . T);
lam[d_] := 1 + Sqrt[2] Cos[d + 2 Pi Range[0, 2]/3];
Nh[dnu_] := Module[{l = SortBy[N[lam[dnu], 30], Abs], c, b}, c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8];
   {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
eigsorted[M_] := Module[{es = Eigensystem[N[M, 30]], ord}, ord = Ordering[Abs[es[[1]]]];
   {es[[1, ord]], Normalize /@ es[[2, ord]]}];
Pm[k_, a_] := k (Cos[a] K2 + Sin[a] e2);
fres[k_, a_, r_?NumericQ, d_?NumericQ, j_] := Module[{ev = Sort[Abs[Eigenvalues[N[Cm[r, d] + Pm[k, a], 25]]]]}, (ev[[;; 2]]/ev[[3]] - tgt)[[j]]];
run[k_, a_, r0_, d0_] := Module[{sol, Ue, nv, Un, V, P2, s13, s12, s23, J, mu2, mm, rv},
   sol = FindRoot[{fres[k, a, rhoS, delS, 1] == 0, fres[k, a, rhoS, delS, 2] == 0}, {{rhoS, r0}, {delS, d0}},
     WorkingPrecision -> 20, AccuracyGoal -> 14];
   Ue = Transpose[eigsorted[Cm[rhoS, delS] + Pm[k, a] /. sol][[2]]];
   {rv, nv} = eigsorted[Nh[Pi/6 - xL]]; Un = Transpose[nv];
   V = ConjugateTranspose[Ue] . Un; P2 = Abs[V]^2;
   s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
   J = Im[V[[1, 1]] V[[2, 2]] Conjugate[V[[1, 2]]] Conjugate[V[[2, 1]]]];
   mu2 = Sqrt[dm31/(rv[[3]]^4 - rv[[1]]^4)]; mm = mu2 rv^2 1000;
   N[{rhoS /. sol, delS /. sol, s13, s12, s23, J, Abs[Total[V[[1]]^2 mm]], Abs[Total[V[[1]]^2 mm Sign[rv]]], Total[mm]}, 8]];
Print["C/D  Spalten: {rho, delta, sin2th13, sin2th12, sin2th23, J, m_bb(+++) meV, m_bb(Vorzeichen) meV, Sigma m meV}"];
Print["C/D  a = 0,     kappa = tan x * Sqrt2:        ", run[Tan[xL] Sqrt[2], 0, 0.9995, 2.3154]];
Print["C/D  a = -Pi/6, kappa = tan x * Sqrt2:        ", run[Tan[xL] Sqrt[2], -Pi/6, 0.9995, 2.3154]];
Print["C/D  a = -Pi/6, kappa = tan x * Sqrt2/cos a: ", run[Tan[xL] Sqrt[2]/Cos[Pi/6], -Pi/6, 0.9993, 2.3150]];
