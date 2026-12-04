(* k640b Gegenprobe H412, Wolfram Language, exakt. Kein Urteil. *)
gL = 18646998/10^7; b = Sqrt[(gL - 1)/(gL + 1)];
Print["beta_sym = ", N[b, 10]];
(* A: Dispersion, E(v), Grenzwerte *)
Print["A1 vg = ", Simplify[D[Sqrt[k^2 - mu^2], k], Assumptions -> k > mu > 0]];
Print["A2 vg*vph = ", Simplify[(k/Sqrt[k^2 - mu^2]) (Sqrt[k^2 - mu^2]/k), Assumptions -> k > mu > 0]];
Ev = mu/Sqrt[v^2 - 1]; pv = mu v/Sqrt[v^2 - 1];
Print["A3 E^2-p^2 = ", Simplify[Ev^2 - pv^2, Assumptions -> v > 1]];
Print["A3 Limits v->1+: ", Limit[Ev, v -> 1, Direction -> "FromAbove", Assumptions -> mu > 0], " ", Limit[pv, v -> 1, Direction -> "FromAbove", Assumptions -> mu > 0]];
Print["A3 Limits v->Inf: ", Limit[Ev, v -> Infinity, Assumptions -> mu > 0], " ", Limit[pv, v -> Infinity, Assumptions -> mu > 0]];
Print["A4 dE/dv = ", Simplify[D[Ev, v], Assumptions -> v > 1], " ; dp/dv = ", Simplify[D[pv, v], Assumptions -> v > 1]];
Print["A5 E'=0: ", Solve[Ev - u pv == 0, u]];
Print["A5 E'<0 fuer: ", Reduce[(Ev - u pv < 0) && 0 < u < 1 && v > 1 && mu > 0, u]];
Print["A6 rate k<mu: ", Simplify[Sqrt[-(k^2 - mu^2)], Assumptions -> 0 < k < mu]];
(* Fierz-Pauli: Zahl der Polarisationen exakt *)
eta = DiagonalMatrix[{1, -1, -1, -1}];
hm = Table[If[a <= c, hh[a, c], hh[c, a]], {a, 4}, {c, 4}];
vars = DeleteDuplicates[Flatten[hm]];
fp[pp_] := Module[{eqs},
  eqs = Join[Table[Sum[pp[[m]] hm[[m, n]], {m, 4}], {n, 4}], {Tr[eta . hm]}];
  10 - MatrixRank[Normal[CoefficientArrays[eqs, vars][[2]]]]];
Print["A8 massiv (E=Sqrt[1+k^2], k=3/4): dim = ", fp[{Sqrt[1 + (3/4)^2], 3/4, 0, 0}]];
Print["A8 masselos: dim TT = ", fp[{1, 1, 0, 0}], " minus Eichbahn 3 = ", fp[{1, 1, 0, 0}] - 3];
Print["A8 tachyonisch (E=Sqrt[k^2-1], k=3/2): dim = ", fp[{Sqrt[(3/2)^2 - 1], 3/2, 0, 0}]];
(* C(ii) Abbildungen *)
Print["C2 JB: (w,k)->(k,w): v' = ", Simplify[w/k /. {w -> k/vv}, Assumptions -> k > 0], " (1/v)"];
Print["C2 JB: omega'^2-k'^2 = k^2-w^2 = -m^2: ", Simplify[k^2 - w^2 + (w^2 - k^2)] , " (Summe m^2 + m'^2 = 0)"];
Print["C2 Schub (v+bb)/(1+v bb) bei v=Infinity: ", Limit[(v + bb)/(1 + v bb), v -> Infinity, Assumptions -> 0 < bb < 1], "; bei bb=beta: ", N[1/b, 10]];
Print["C2 Schub v=1: ", Simplify[(1 + bb)/(1 + bb)]];
Print["C2 Schub v>1 bleibt >1: (v+bb)/(1+v bb) - 1 = ", Factor[(v + bb)/(1 + v bb) - 1], " ; positiv fuer v>1, 0<bb<1: ", Resolve[ForAll[{v, bb}, !(v > 1 && 0 < bb < 1) || (v - 1) (1 - bb)/(1 + v bb) > 0], Reals]];
Print["C2 B_k: v=9/10 -> v' = ", N[1/Sqrt[2 - 1/(9/10)^2], 10], " ; v=beta: 2-1/v^2 = ", N[2 - 1/b^2, 6], " (<0: evaneszent)"];
Print["C2 B_w: v'^2 = 2 - v^2; v=beta -> ", N[Sqrt[2 - b^2], 10]];
Print["C2 Schub(-beta) auf v=1/beta: Nenner 1 - v b = ", Simplify[1 - (1/b) b], " -> omega'=0, v'=Infinity"];
(* C(iv): w = v^2/3, Lambda-Bedingung *)
Print["C4 w = (k^2/6)/(om^2/2) mit k = v om: ", Simplify[((v om)^2/6)/(om^2/2), Assumptions -> om > 0], " = v^2/3"];
x = b^2; pp = 1/(1 + x); pm = x/(1 + x);
Print["C6 p+ - p- = ", N[pp - pm, 10], " ; 1/gamma_L = ", N[1/gL, 10]];
g[vv_] := (3 + vv^2)/(vv^2 - 1);
rho[v1_, v2_] := (1/2) (pp/(v1^2 - 1) - pm/(v2^2 - 1));
Do[s2 = Select[v2 /. Solve[pp g[v1] == pm g[v2], v2], # > 1 &]; Print["C6 w=-1 (M-Lesart) v1 = ", v1, ": v2 = ", N[s2, 8], ", rho = ", N[rho[v1, s2[[1]]], 10], " ; -(p+-p-)/8 = ", N[-(pp - pm)/8, 10]], {v1, {11/10, 3/2, 3}}];
(* C(v) mu_max exakt *)
h = 4135667696/10^24; dl = 7/10^16; h0 = 14377/10^37;
Do[Print["C5 f=", f, " Hz: mu_max = ", N[h f Sqrt[(1 + dl)^2 - 1], 8], " eV (E = ", N[h f, 6], ")"], {f, {30, 100, 300}}];
Print["C5 v-1 bei H0*hbar (1.4377e-33 eV), 100 Hz: ", N[Sqrt[1 + (h0/(h 100))^2] - 1, 4], " (Series: ", N[(h0/(h 100))^2/2, 4], ")"];

