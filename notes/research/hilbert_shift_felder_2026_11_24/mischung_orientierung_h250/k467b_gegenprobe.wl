(* k467b: Gegenprobe zu H250. Aufruf: wolframscript -file k467b_gegenprobe.wl > k467b_out.txt
   A exakt, B1 symbolisch in delta, C/D unabhaengig (eigener Massenfit wie k466b). *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; w = Exp[2 Pi I/3];
v[k_] := Module[{u = First[NullSpace[T - w^k IdentityMatrix[3]]]}, u = u/Norm[u]; FullSimplify[u Exp[-I Arg[u[[1]]]]]];
F = Transpose[Table[v[k], {k, 0, 2}]]; Par = IdentityMatrix[3][[All, {1, 3, 2}]];
Print["A  T v_k - w^k v_k = 0: ", FullSimplify[Table[T . v[k] - w^k v[k], {k, 0, 2}]]];
K2 = I {{0, -1, 0}, {1, 0, 1}, {0, -1, 0}}/2;
e2 = I {{0, 1/(2 Sqrt[3]), -1/Sqrt[3]}, {-1/(2 Sqrt[3]), 0, 1/(2 Sqrt[3])}, {1/Sqrt[3], -1/(2 Sqrt[3]), 0}};
ip[a_, b_] := ComplexExpand[Re[Tr[ConjugateTranspose[a] . b]]];
angG[Y_] := {FullSimplify[ip[K2, Y]], FullSimplify[ip[e2, Y]]};
Xa[a_] := Cos[a] K2 + Sin[a] e2;
Print["A  G_anti in kanonischer Ladungsbasis, X(a): (0,1) = ", FullSimplify[(ConjugateTranspose[F] . Xa[a] . F)[[1, 2]], a \[Element] Reals],
  ", (0,2) = ", FullSimplify[(ConjugateTranspose[F] . Xa[a] . F)[[1, 3]], a \[Element] Reals], ", (1,2) = ", FullSimplify[(ConjugateTranspose[F] . Xa[a] . F)[[2, 3]]]];
R[t_] := F . DiagonalMatrix[{1, Exp[I t], Exp[-I t]}] . ConjugateTranspose[F];
Print["A  R(t) reell, R(2Pi/3) = T: ", FullSimplify[ComplexExpand[Im[R[t]]], t \[Element] Reals], ", ", FullSimplify[R[2 Pi/3] - T]];
Print["A  R(t) X(a) R(t)^T - X(a - t) = ", FullSimplify[ComplexExpand[R[t] . Xa[a] . Transpose[R[t]] - Xa[a - t]], {a, t} \[Element] Reals]];
Print["A  X(a)^* - X(a + Pi) = ", FullSimplify[Conjugate[Xa[a]] - Xa[a + Pi], a \[Element] Reals], ";  X(a)^T - X(a + Pi) = ", FullSimplify[Transpose[Xa[a]] - Xa[a + Pi]]];
Ph[d_] := Exp[I d] T + Exp[-I d] T . T;
Print["A  C(delta)^* = C(-delta): ", FullSimplify[Conjugate[Ph[d]] - Ph[-d], d \[Element] Reals]];
Print["B1 Fourier-Dual F Phi F^-1 auf G_anti (cos-, sin-Koeffizient):  F: ", angG[F . Ph[d] . ConjugateTranspose[F]] // FullSimplify,
  ";  F': ", angG[F . Par . Ph[d] . ConjugateTranspose[F . Par]] // FullSimplify];
Print["B1 Umeichung F diag(e^(i p)): ", FullSimplify[angG[F . DiagonalMatrix[Exp[I {0, p1, p2}]] . Ph[d] . ConjugateTranspose[F . DiagonalMatrix[Exp[I {0, p1, p2}]]]], {d, p1, p2} \[Element] Reals]];
Print["B1 F T F^-1 in Ladungsbasis: ", FullSimplify[ConjugateTranspose[F] . F . T . ConjugateTranspose[F] . F]];
(* C/D *)
xL = 0.0395773407; me = 0.51099895; mmu = 105.6583755; mtau = 1776.93; dm31 = 2.511*^-3; tgt = Sqrt[{me, mmu}/mtau];
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T . T);
lam[d_] := 1 + Sqrt[2] Cos[d + 2 Pi Range[0, 2]/3];
Nh[dnu_] := Module[{l = SortBy[N[lam[dnu], 30], Abs], c, b}, c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
eigsorted[M_] := Module[{es = Eigensystem[N[M, 30]], ord}, ord = Ordering[Abs[es[[1]]]]; {es[[1, ord]], Normalize /@ es[[2, ord]]}];
Pm[k_, a_] := k (Cos[a] K2 + Sin[a] e2);
fres[k_, a_, r_?NumericQ, d_?NumericQ, j_] := Module[{ev = Sort[Abs[Eigenvalues[N[Cm[r, d] + Pm[k, a], 25]]]]}, (ev[[;; 2]]/ev[[3]] - tgt)[[j]]];
run[k_, a_] := Module[{sol, Ue, nv, Un, V, P2, s13, s12, s23, mu2, mm, rv, mbb},
   sol = FindRoot[{fres[k, a, rhoS, delS, 1] == 0, fres[k, a, rhoS, delS, 2] == 0}, {{rhoS, 0.9993}, {delS, 2.315}}, WorkingPrecision -> 20, AccuracyGoal -> 14];
   Ue = Transpose[eigsorted[Cm[rhoS, delS] + Pm[k, a] /. sol][[2]]];
   {rv, nv} = eigsorted[Nh[Pi/6 - xL]]; Un = Transpose[nv]; V = ConjugateTranspose[Ue] . Un; P2 = Abs[V]^2;
   s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
   mu2 = Sqrt[dm31/(rv[[3]]^4 - rv[[1]]^4)]; mm = mu2 rv^2 1000;
   mbb[eta_] := Abs[Total[V[[1]]^2 mm eta]];
   N[{s13, s12, s23, mbb[{1, 1, 1}], mbb[Sign[rv]], mbb[If[# < 0, I, 1] & /@ rv], mbb[If[# < 0, I, 1] & /@ (-rv)]}, 6]];
Print["C/D Spalten: {sin2th13, sin2th12, sin2th23, m_bb(+++), m_bb(Vorzeichen), m_bb(Spinor), m_bb(Spinor nach r -> -r)} meV"];
dnu = Pi/6 - xL;
Print["C/D a = -delta_nu, Regel iii: ", run[Tan[xL] Sqrt[2]/Cos[dnu], -dnu]];
Print["C/D a = -delta_nu, Regel ii:  ", run[Tan[xL] Sqrt[2], -dnu]];
Print["C/D a = -Pi/6,     Regel iii: ", run[Tan[xL] Sqrt[2]/Cos[Pi/6], -Pi/6]];
