(* k728b (H497) Gegenprobe in Wolfram Language: K0, K1, K2 (unabhaengige Implementierung der Sedenionen, rekursiv ueber Listen) *)
(* Aufruf: wolframscript -file k728b_gegenprobe.wl > k728b_out.txt  oder im Wolfram-Evaluator; Ausgaben mit Print *)
conj[x_List] := Prepend[-Rest[x], First[x]];
mul[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L8 = Transpose[Table[mul[e[8], e[k]], {k, 0, 15}]];
R8 = Transpose[Table[mul[e[k], e[8]], {k, 0, 15}]];
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . Cm; G = -L8/2 - R8; Id = IdentityMatrix[16];
Print["K0: L8^2+1 = 0: ", Norm[L8 . L8 + Id, "Frobenius"], "; JB^2=1: ", Norm[JB . JB - Id, "Frobenius"], "; Kernblock: ", JB[[{1, 9}, {1, 9}]]];
Print["K0: Eigenwerte JB (+1 / -1): ", Count[Eigenvalues[JB], 1], " / ", Count[Eigenvalues[JB], -1], "; Spur Kern, Richtungen: ", Tr[JB[[{1, 9}, {1, 9}]]], ", ", Tr[JB] - Tr[JB[[{1, 9}, {1, 9}]]]];
Print["K0: JB G JB^-1 + G: ", Norm[JB . G . Inverse[JB] + G, "Frobenius"], "; JB G JB^-1 - G: ", Norm[JB . G . Inverse[JB] - G, "Frobenius"]];
Print["K0: {JB,L8}: ", Norm[JB . L8 + L8 . JB, "Frobenius"]];
(* Spuren *)
Es[i_, j_] := Normal[SparseArray[{i + 1, j + 1} -> 1, {3, 3}]];
j01 = I (Es[0, 1] - Es[1, 0]); j12 = I (Es[1, 2] - Es[2, 1]); j02 = I (Es[0, 2] - Es[2, 0]);
E1 = (-j01 + j12)/2; E2 = (j01 + j12)/(2 Sqrt[3]) - j02/Sqrt[3];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cc = IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] T + Exp[-I d] T . T);
Pp = kap (Cos[a] E1 + Sin[a] E2); Mm = Cc + Pp;
Print["K0: Spur C, P, CP, P^2, M^2: ", FullSimplify[ComplexExpand[{Tr[Cc], Tr[Pp], Tr[Cc . Pp], Tr[Pp . Pp], Tr[Mm . Mm]}], Assumptions -> {rho, d, kap, a} \[Element] Reals]];
(* K1 *)
u[th_, n_] := Join[Cos[th] n[[;; 8]], Sin[th] n[[;; 8]]]; (* n: Vektor, dessen erste 8 Eintraege die Richtung tragen *)
nn = {e[1], e[2], e[4]};
nnIm = Map[Join[#[[;; 8]], ConstantArray[0, 8]] &, nn];
Ufield[k_, del_] := u[2 Pi k/3 - del, nnIm[[k + 1]]];
Ycomm[ab_, del_] := (mul[Ufield[ab[[1]], del], Ufield[ab[[2]], del]] - mul[Ufield[ab[[2]], del], Ufield[ab[[1]], del]])/2;
par[v_] := Module[{nv = v . v, jj = v . (JB . v)}, {Simplify[nv], Simplify[(nv + jj)/2], Simplify[(nv - jj)/2], Simplify[v[[1]]^2 + v[[9]]^2]}];
Print["K1 (N), delta = Pi/12: {|v|^2, Anteil J_B=+1, Anteil J_B=-1, Kernanteil}"];
Do[Print["  U_", k, ": ", par[Ufield[k, Pi/12]]], {k, 0, 2}];
edges = {{0, 1}, {1, 2}, {0, 2}};
Do[Print["  Y_", ab[[1]], ab[[2]], ": ", par[Ycomm[ab, Pi/12]]], {ab, edges}];
Print["K1: J_B Y_ab - u(-theta_c - Pi/2, m_c): ", Table[With[{c = 3 - ab[[1]] - ab[[2]], m = Join[mul[nn[[ab[[1]] + 1]], nn[[ab[[2]] + 1]]][[;; 8]], ConstantArray[0, 8]]},
   Simplify[Norm[JB . Ycomm[ab, Pi/12] - u[-(2 Pi c/3 + Pi/6) - Pi/2, m]]]], {ab, edges}]];
Print["K1: Y_ab - u(2 Pi c/3 + 2 delta, n_a n_b): ", Table[With[{c = 3 - ab[[1]] - ab[[2]], m = Join[mul[nn[[ab[[1]] + 1]], nn[[ab[[2]] + 1]]][[;; 8]], ConstantArray[0, 8]]},
   Simplify[Norm[Ycomm[ab, Pi/12] - u[2 Pi c/3 + Pi/6, m]]]], {ab, edges}]];
(* K2: p(a), W, Reste *)
pv[aa_] := {-Cos[aa]/2 + Sin[aa]/(2 Sqrt[3]), Cos[aa]/2 + Sin[aa]/(2 Sqrt[3]), -Sin[aa]/Sqrt[3]};
kapv = N[2/3*6*Sqrt[2/3] Sin[0.0395773407/2], 30];
Print["K2: kappa = ", kapv, ", |p|^2 = ", Simplify[pv[a] . pv[a]], ", Summe p = ", Simplify[Total[pv[a]]]];
Wvec[del_, aa_, nu_] := Sqrt[2] nu kapv Sum[pv[aa][[i]] Ycomm[edges[[i]], del], {i, 3}]; (* sigma = +1 (N) *)
Do[With[{W = Wvec[del, aa, 1]},
  Print["K2 D2 (N) nu=1, delta=", N[del, 6], ", a=", N[aa, 6], ": |W|^2 = ", N[W . W, 10], ", <W,JB W>/|W|^2 = ", N[W . (JB . W)/(W . W), 10], ", Rest strikt 2(|W|^2 - <W,JB W>) = ", N[2 (W . W - W . (JB . W)), 10]]],
  {del, {Pi/12, Pi/12 - 0.0395773407`40}}, {aa, {-Pi/6, -Pi/6 - 0.0395773407`40/2}}];
Print["K2 D1: Kern (Sqrt[3], Sqrt[3 rho^2+kappa^2]): strikter Rest |(1-JB)Psi|^2 = 2 (a_K - b_K)^2; bei rho^2 = 1 - kappa^2/3: ", N[2 (Sqrt[3] - Sqrt[3 (1 - kapv^2/3) + kapv^2])^2, 5], "; bei rho = 1: ", N[2 (Sqrt[3] - Sqrt[3 + kapv^2])^2, 8]];
Print["K2 Kern bis auf Phase: Maximum ueber beta von <Psi_beta, JB Psi_beta> = Sqrt[A^2+B^2] mit A = 2 kc ks, B = ks^2 - kc^2 => = kc^2 + ks^2: ", Simplify[Sqrt[(2 kc ks)^2 + (ks^2 - kc^2)^2], Assumptions -> {kc, ks} \[Element] Reals && kc > 0 && ks > 0]];
(* K3: Q *)
Qf[del_, aa_] := Sum[2 pv[aa][[i]]^2 Cos[2 (2 Pi (3 - edges[[i, 1]] - edges[[i, 2]])/3 + 2 del)], {i, 3}];
Print["K3: Q(delta=Pi/12, a=-Pi/6) = ", Simplify[Qf[Pi/12, -Pi/6]], "; Q(delta=Pi/12-phi, a=-30deg-phi/2) = ", N[Qf[Pi/12 - 0.0395773407`40, -Pi/6 - 0.0395773407`40/2], 12],
  "; rho_min (nu=1) = ", N[Sqrt[1 + kapv^2 Qf[Pi/12 - 0.0395773407`40, -Pi/6 - 0.0395773407`40/2]/3], 12]];
Print["FERTIG"];
