(* k688b: Wolfram-Gegenprobe zu k688 (Test H458). Eigene Mischungsrechnung (Muster k574b, nicht aus k525 uebernommen), Maschinengenauigkeit, ein zustandsloser Lauf unter 60 s, kein LeviCivita.
   Geprueft: t = 0 (Z01, Kontrolle K1), t = 2 mit Reihenfolge +1 (Feld-Lesart, a = +88,87 Grad, alle 4 (s, s_b)), t = 2 mit Reihenfolge -1 (a = -148,87 Grad, s_b = -1 Partner), t = 1 (Z11).
   Konvention: model[a0H, edgeH, s, sb]: a = -a0H Grad - edgeH phi/2 (H454); entspricht full_model mit edge = -edgeH. *)
me = 0.51099895; mmu = 105.6583755; mtau = 1776.93; K = 2/3; phi = 0.0395773407; lam = 2/3;
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; T2 = T . T;
em[i_, j_] := Normal[SparseArray[{{i, j} -> 1}, {3, 3}]];
K2m = I (-em[1, 2] + em[2, 1] + em[2, 3] - em[3, 2])/Sqrt[2]; E1 = K2m/Sqrt[2];
E2 = I (em[1, 2] - em[2, 1] + em[2, 3] - em[3, 2])/(2 Sqrt[3]) - I (em[1, 3] - em[3, 1])/Sqrt[3];
cm[rho_, d_] := N[IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] T + Exp[-I d] T2)];
br[delta_, KK_] := Table[1 + Sqrt[6 KK - 2] Cos[delta + 2 Pi k/3], {k, 0, 2}];
nh[dnu_, sb_, KK_] := Module[{l = SortBy[br[dnu, KK], Abs], c, b}, c = l[[1]] - 1; b = sb Sqrt[Max[((l[[2]] - l[[3]])^2 - c^2)/8, 0]]; N[{{1, b, c}, {b, 1, -b}, {c, -b, 1}}]];
eigS[M_] := Module[{v, u, o}, {v, u} = Eigensystem[(M + ConjugateTranspose[M])/2]; o = Ordering[Abs[v]]; Transpose[u[[o]]]];
tgt = Sqrt[{me, mmu, mtau}]/Sqrt[mtau];
resC[rho_?NumericQ, d_?NumericQ, P_] := Module[{f = Sort[Abs[Eigenvalues[cm[rho, d] + P]]]}, {f[[1]]/f[[3]] - tgt[[1]], f[[2]]/f[[3]] - tgt[[2]]}];
startD = Pi/12 - phi + 2 Pi/3;
model[a0H_, edgeH_, s_, sb_] := Module[{kap, a, P, sol, ue, un, V, P2, s13, s12, s23, J, sd, cd, c12, c23, dcp, rho, d},
   kap = lam 6 Sqrt[2/3] Sin[phi/2]; a = -a0H Degree - edgeH phi/2; P = N[s kap (Cos[a] E1 + Sin[a] E2)];
   sol = FindRoot[resC[rho, d, P] == {0, 0}, {{rho, 1., 1.1}, {d, startD, startD + 0.01}}, AccuracyGoal -> 12];
   ue = eigS[cm[rho, d] + P /. sol]; un = eigS[nh[Pi/6 - phi, sb, K]];
   V = ConjugateTranspose[ue] . un; P2 = Abs[V]^2; s13 = P2[[1, 3]]; s12 = P2[[1, 2]]/(1 - s13); s23 = P2[[2, 3]]/(1 - s13);
   J = Im[V[[1, 1]] V[[2, 2]] Conjugate[V[[1, 2]]] Conjugate[V[[2, 1]]]];
   sd = J/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
   c12 = Sqrt[1 - s12]; c23 = Sqrt[1 - s23];
   cd = (P2[[2, 1]] - s12 c23^2 - c12^2 s23 s13)/(2 Sqrt[s12 c12^2 s23 c23^2 s13]);
   dcp = Mod[ArcTan[cd, sd]/Degree, 360];
   {s12, s13, s23, dcp}];
zz[m_, d_, su_, sd_] := (m - d)/If[m > d, su, sd];
dat = {0.3036, 0.02248, 0.470};
zs[m_] := {zz[m[[1]], 0.3036, 0.0064, 0.0064], zz[m[[2]], 0.02248, 0.00056, 0.00056], zz[m[[3]], 0.470, 0.017, 0.014]};
rep[lab_, a0H_, edgeH_, s_, sb_] := Module[{m = model[a0H, edgeH, s, sb], z},
   z = zs[m]; Print[lab, " | a0H=", a0H, " edgeH=", edgeH, " s=", s, " sb=", sb, " | s12,s13,s23,dCP = ", m, " | z12,z13,z23 = ", Round[z, 0.01], " | chi2_2 = ", Round[z[[1]]^2 + z[[2]]^2, 0.01], " chi2_3 = ", Round[z . z, 0.01]]; m];
Print["K1 Kontrolle gegen Register (0.30405, 0.02180, 0.49449, 101.5):"];
c = rep["t=0 eps=+1 Z01      ", 30, 1, 1, 1];
Print["max Abweichung gegen k525-Rundung (5 Stellen): ", Max[Abs[Round[c[[1 ;; 3]], 10^-5] - {0.30405, 0.0218, 0.49449}]], " ; dCP gerundet 0.1: ", Round[c[[4]], 0.1]];
Print["--- t = 0, eps = +1, weitere (s, sb) ---"];
Do[rep["t=0 eps=+1", 30, 1, s, sb], {s, {1, -1}}, {sb, {1, -1}}];
Print["--- t = 2, eps = +1 (Feld-Lesart, Lage +88.87) ---"];
Do[rep["t=2 eps=+1", -90, 1, s, sb], {s, {1, -1}}, {sb, {1, -1}}];
Print["--- t = 2, eps = -1 (Lage -148.87, sb = -1 Partner) ---"];
Do[rep["t=2 eps=-1", 150, -1, s, sb], {s, {1, -1}}, {sb, {1, -1}}];
Print["--- t = 1 ---"];
rep["t=1 eps=+1 sb=-1", 150, 1, 1, -1]; rep["t=1 eps=-1 sb=+1", 30, -1, 1, 1];
Print["Meldungen: ", $MessageList];
