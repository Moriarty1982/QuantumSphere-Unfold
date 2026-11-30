(* k525b: unabhängige Gegenprobe in Wolfram Language zu k525 (Erkundung).
   Teil A: geschlossene Formeln, Elastizitäten symbolisch bzw. durch implizite Ableitung.
   Teil B: volles Mischungsmodell (H261 V1, H263 Z01, SÂ) neu aufgebaut, Elastizitäten nach phi und lam numerisch.
   Teil C: Eigenvektoren von N-hat hängen nicht vom Brannen-Gewicht w ab (symbolisch). *)
el[f_, p_, p0_] := (D[Log[f], p] p) /. p -> p0;
b0 = 5494056410/10^10; gl[b_] := (1 + b^2)/(1 - b^2);
Print["A1 Omega_m=beta^2: E_beta = ", el[b^2, b, b0]];
Print["A2 H9: E_beta = ", el[b^2/(1 - s13), b, b0], ",  E_s13 (s13=0.02215) = ", N[el[b^2/(1 - s13), s13, 2215/100000]]];
mW = mZ gl[b]/Sqrt[1 + gl[b]^2];
Print["A3 m_W: Wert ", N[mW /. {b -> b0, mZ -> 911880/10000}, 10], ",  E_beta = ", N[el[mW /. mZ -> 91188/1000, b, b0], 6], ",  E_mZ = ", Simplify[el[mW, mZ, 91.188]]];
(* Brannen-Massen fuer H227 *)
w[K_] := Sqrt[6 K - 2];
q[d_, K_] := Sort[Table[(1 + w[K] Cos[d + 2 Pi k/3])^2, {k, 0, 2}]];
sumnu[phi_, K_, dm_] := Module[{qq = q[Pi/6 - phi, K]}, Sqrt[dm/(qq[[3]]^2 - qq[[1]]^2)] Total[qq] 10^3];
h = 10^-6; ph0 = 0.0395773407; K0 = 2/3; dm0 = 0.002511;
ce[f_, x0_] := (Log[f[x0 Exp[h]]] - Log[f[x0 Exp[-h]]])/(2 h);
Print["A4 H227 Sum m_nu = ", sumnu[ph0, K0, dm0], " meV;  E_phi = ", ce[sumnu[#, K0, dm0] &, ph0], ",  E_K = ", ce[sumnu[ph0, #, dm0] &, N[K0, 20]], ",  E_dm31 = ", ce[sumnu[ph0, K0, #] &, dm0]];
m1[phi_, K_] := Module[{qq = q[Pi/6 - phi, K]}, Sqrt[dm0/(qq[[3]]^2 - qq[[1]]^2)] qq[[1]] 10^3];
Print["    m1: E_phi = ", ce[m1[#, K0] &, ph0], ",  E_K = ", ce[m1[ph0, #] &, N[K0, 20]]];
(* Kette phi <- m_e/m_mu unter J: implizit *)
rat[t_?NumericQ, r2_?NumericQ] := Module[{s = Table[(1 + 2 Sqrt[r2] Cos[t + 2 Pi k/3])^2, {k, 0, 2}]}, Sort[s]/Sort[s][[2]]];
rat1[t_?NumericQ, r2_?NumericQ] := rat[t, r2][[1]];
me0 = 0.51099895; mmu0 = 105.6583755;
th[x_, r2_] := t /. FindRoot[rat1[t, r2] == x, {t, 0.222}];
phiM[me_, mmu_, K_] := Pi/12 - th[N[me/mmu], N[(3 K - 1)/2]];
Print["A5 phi aus m_e/m_mu = ", N[phiM[me0, mmu0, 2/3], 12], ";  E_me = ", N[ce[phiM[#, mmu0, 2/3] &, me0], 6], ",  E_K = ", N[ce[phiM[me0, mmu0, #] &, 2/3], 6]];
(* H102 und Koide-tau *)
gM[b_] := gl[b] Log[2]/(Pi Sqrt[3]);
mtau102[b_, me_, mmu_] := Module[{t3 = (Pi/4 - gM[b]/2)/3, r},
   r = r2 /. FindRoot[rat1[t3, r2] == me/mmu, {r2, 0.5, 0.45, 0.55}]; rat[t3, r][[3]] mmu];
Print["A6 H102 m_tau = ", N[mtau102[b0, N[me0], N[mmu0]], 10], ";  E_beta = ", N[ce[mtau102[#, N[me0], N[mmu0]] &, N[b0]], 6]];
mtauK[K_] := Module[{t = th[N[me0/mmu0], N[(3 K - 1)/2]]}, rat[t, N[(3 K - 1)/2]][[3]] mmu0];
Print["A7 Koide m_tau = ", N[mtauK[2/3], 10], ";  E_K = ", N[ce[mtauK, 2/3], 6]];

(* Teil B: volles Modell *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
e1 = I/2 {{0, -1, 0}, {1, 0, 1}, {0, -1, 0}};
e2 = I/(2 Sqrt[3]) {{0, 1, -2}, {-1, 0, 1}, {2, -1, 0}};
sq = Sqrt[{0.51099895, 105.6583755, 1776.93}]; tg = sq/sq[[3]];
sortedEV[m_] := Module[{es = Eigensystem[m]}, Transpose[SortBy[Transpose[es], Abs[First[#]] &]]];
nh[x_] := Module[{l = SortBy[Table[1 + Sqrt[2] Cos[Pi/6 - x + 2 Pi k/3], {k, 0, 2}], Abs], c, bb},
   c = l[[1]] - 1; bb = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; {{1, bb, c}, {bb, 1, -bb}, {c, -bb, 1}}];
full[x_, lam_] := Module[{kap = lam 6 Sqrt[2/3] Sin[x/2], a = -Pi/6 - x/2, P, res, sol, ue, un, V, P2, s13},
   P = kap (Cos[a] e1 + Sin[a] e2);
   res[r_?NumericQ, d_?NumericQ, i_] := Module[{ev = Sort[Abs[Eigenvalues[N[Cm[r, d] + P]]]]}, ev[[i]]/ev[[3]] - tg[[i]]];
   sol = FindRoot[{res[r, d, 1], res[r, d, 2]},
      {{r, 1.}, {d, Pi/12 - 0.0395773407 + 2 Pi/3}}];
   ue = Transpose[Normalize /@ sortedEV[N[Cm[r, d] + P /. sol]][[2]]];
   un = Transpose[Normalize /@ sortedEV[N[nh[x]]][[2]]];
   V = ConjugateTranspose[ue].un; P2 = Abs[V]^2; s13 = P2[[1, 3]];
   {P2[[1, 2]]/(1 - s13), P2[[2, 3]]/(1 - s13), s13}];
f0 = full[0.0395773407, 2/3];
Print["B1 volles Modell: sin2th12, sin2th23, sin2th13 = ", f0];
hb = 10^-5;
eB[k_, which_] := Module[{up, dn},
   up = If[k == "phi", full[0.0395773407 Exp[hb], 2/3], full[0.0395773407, 2/3 Exp[hb]]];
   dn = If[k == "phi", full[0.0395773407 Exp[-hb], 2/3], full[0.0395773407, 2/3 Exp[-hb]]];
   (Log[up[[which]]] - Log[dn[[which]]])/(2 hb)];
Print["B2 Elastizitaeten nach phi (s12, s23, s13): ", Table[eB["phi", i], {i, 3}]];
Print["B3 Elastizitaeten nach lam (s12, s23, s13): ", Table[eB["lam", i], {i, 3}]];

(* Teil C *)
Clear[ww, dd];
lC = Table[1 + ww Cos[dd + 2 Pi k/3], {k, 0, 2}];
NC[l_] := Module[{c = l[[1]] - 1, bb}, bb = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; {{1, bb, c}, {bb, 1, -bb}, {c, -bb, 1}}];
B = NC[lC] - IdentityMatrix[3];
Print["C1 N-hat - 1 ist homogen vom Grad 1 in w: ", Simplify[(B /. ww -> s ww) - s B, s > 0 && ww > 0]];
