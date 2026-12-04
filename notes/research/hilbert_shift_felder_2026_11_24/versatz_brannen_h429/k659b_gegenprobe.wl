(* k659b (H429) Gegenprobe Wolfram: T2 Kommutator D.P.D^-1 - P, Massenfit (eigenes Newton, Start = Python-Naeherung), Winkel; T3 exakt (kanonischer Fall). *)
(* Ausgabe: k659b_out.txt (Print-Ausgaben des Wolfram-Dienstes). Fallstricke: SortBy[..., Abs] braucht Abs[N[#]]& (exakte Ausdruecke sonst falsch sortiert);
   FindRoot auf den sortierten Betragsverhaeltnissen lief auf einen falschen Zweig (rho = 14.38), daher eigenes Newton mit Differenzenjacobi. *)
Print["=== k659b Gegenprobe (Wolfram): T2 Kommutator, Fit, Winkel; T3 exakt ==="];
w = Exp[2 Pi I/3]; dm = DiagonalMatrix[{1, w, w^2}]; dmb = DiagonalMatrix[{1, w^2, w}];
ee[i_, j_] := Module[{m = ConstantArray[0, {3, 3}]}, m[[i + 1, j + 1]] = 1; m];
tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
k2 = I (-ee[0, 1] + ee[1, 0] + ee[1, 2] - ee[2, 1])/Sqrt[2];
e1 = k2/Sqrt[2];
e2 = I (ee[0, 1] - ee[1, 0] + ee[1, 2] - ee[2, 1])/(2 Sqrt[3]) - I (ee[0, 2] - ee[2, 0])/Sqrt[3];
cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] tm + Exp[-I d] tm.tm);
Print["T2 C(r,d+2Pi/3) - D C D^-1 = ", Simplify[cm[r, d + 2 Pi/3] - dm.cm[r, d].Inverse[dm]]];
Print["T2 E1: max|D E1 D^-1 - E1| = ", N[Max[Abs[Flatten[dm.e1.Inverse[dm] - e1]]], 10], "; E2: ", N[Max[Abs[Flatten[dm.e2.Inverse[dm] - e2]]], 10]];
x = 39577340700/10^12; kap = (2/3) 6 Sqrt[2/3] Sin[x/2]; aa = -Pi/6 - x/2;
pm[s_] := s kap (Cos[aa] e1 + Sin[aa] e2);
Print["T2 max|D P D^-1 - P| (s=-1) = ", N[Max[Abs[Flatten[dm.pm[-1].Inverse[dm] - pm[-1]]]], 12], "; Dbar: ", N[Max[Abs[Flatten[dmb.pm[-1].Inverse[dmb] - pm[-1]]]], 12], " -> D P D^-1 != P"];
tg = Sqrt[{51099895/10^8, 1056583755/10^7, 177693/10^2}]; tg = tg/tg[[3]];
fe[s_, r_, d_] := Sort[Abs[Eigenvalues[N[cm[r, d] + pm[s], 40]]]];
res[s_, {r_, d_}] := Module[{f = fe[s, r, d]}, {f[[1]]/f[[3]] - tg[[1]], f[[2]]/f[[3]] - tg[[2]]}];
newton[s_, d0_] := Module[{q = N[{1, d0 Pi/180}, 30], h = 10^-12, jac, it}, Do[
   jac = Transpose[Table[(res[s, q + h UnitVector[2, c]] - res[s, q - h UnitVector[2, c]])/(2 h), {c, 2}]];
   q = q - LinearSolve[jac, res[s, q]], {it, 12}]; {q, Norm[res[s, q]]}];
brannen[dn_] := Table[1 + Sqrt[2] Cos[dn + 2 Pi k/3], {k, 0, 2}];
nhat[dn_] := Module[{l = SortBy[N[brannen[dn], 40], Abs], c, b2, b}, c = l[[1]] - 1; b2 = ((l[[2]] - l[[3]])^2 - c^2)/8; b = Sqrt[b2]; {{1, b, c}, {b, 1, -b}, {c, -b, 1}}];
eigs[mat_] := Module[{sys = Eigensystem[N[mat, 40]], o}, o = Ordering[Abs[sys[[1]]]]; {sys[[1]][[o]], Normalize /@ sys[[2]][[o]]}];
un = eigs[nhat[Pi/6 - x]][[2]];
angs[s_, rr_, dd_] := Module[{ue = eigs[cm[rr, dd] + pm[s]][[2]], vv, p2, s13, s12, s23, j},
  vv = Table[Conjugate[ue[[a]]].un[[b]], {a, 3}, {b, 3}]; p2 = Abs[vv]^2; s13 = p2[[1, 3]]; s12 = p2[[1, 2]]/(1 - s13); s23 = p2[[2, 3]]/(1 - s13);
  j = Im[vv[[1, 1]] vv[[2, 2]] Conjugate[vv[[1, 2]]] Conjugate[vv[[2, 1]]]];
  N[{s12, s23, s13, p2[[1, 1]], j/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13))}, 6]];
Do[Print["--- s = ", s, "   (Ausgabe: s12, s23, s13, |Ue1|^2, sin dCP)"];
 Do[{q, rn} = newton[s, d0]; Print["Start ", d0, " -> rho = ", N[q[[1]], 8], ", delta_e = ", N[Mod[q[[2]] 180/Pi, 360], 10], " Grad, Residuum ", N[rn, 3], "; ", angs[s, q[[1]], q[[2]]]],
  {d0, {12.7, 107.3, 132.6, 227.4, 252.7, 347.3}}], {s, {1, -1}}];
Print["T3 exakt: Paare {j,k} mit cos(-d - 2Pi/3 + 2Pi j/3) == cos(2Pi k/3 - d) (H422, Matrix delta_e = -d - 2Pi/3):"];
Print[Flatten[Table[If[FullSimplify[Cos[-d - 2 Pi/3 + 2 Pi j/3] - Cos[2 Pi k/3 - d]] === 0, {j, k}, Nothing], {j, 0, 2}, {k, 0, 2}], 1]];
Print["T3 exakt: H247-Text cos(d+2Pi k/3) = H422 cos(2Pi(-k)/3 - d) fuer alle k: ", And @@ Table[FullSimplify[Cos[d + 2 Pi k/3] - Cos[2 Pi (-k)/3 - d]] === 0, {k, 0, 2}]];
Print["T3 exakt: H247-Text gegen Matrix delta_e = -d - 2Pi/3, Paare {j,k}: ", Flatten[Table[If[FullSimplify[Cos[-d - 2 Pi/3 + 2 Pi j/3] - Cos[d + 2 Pi k/3]] === 0, {j, k}, Nothing], {j, 0, 2}, {k, 0, 2}], 1]];
