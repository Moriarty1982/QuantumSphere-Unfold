(* k644b (Gegenprobe H416): Wolfram Language, ueber den Evaluator gerechnet. Exakt: Teil A (G, D_theta + cG), Z2 (Kern), F3 symbolisch.
   Stichproben (30 Stellen): F1 fuer S4 (je eine Konfiguration (N) e1,e2,e4 und (G) e1,e2,e3) und S11 (Sektorphasen pi/6 -+ phi, pi/12 -+ phi, Lage (N)).
   Wolfram-Fallstrick beachtet: N vor Sort. *)
conj[x_] := Join[{x[[1]]}, -Rest[x]];
mulr[x_, y_] := If[Length[x] == 1, x*y, With[{h = Length[x]/2}, With[{a = x[[;; h]], b = x[[h + 1 ;;]], c = y[[;; h]], d = y[[h + 1 ;;]]},
   Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]]]];
e[i_] := UnitVector[16, i + 1];
Lm[x_] := Transpose[Table[mulr[x, e[k]], {k, 0, 15}]];
Rm[x_] := Transpose[Table[mulr[e[k], x], {k, 0, 15}]];
L8 = Lm[e[8]]; R8 = Rm[e[8]]; G = -L8/2 - R8;
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
Print["G antisymmetrisch: ", G + Transpose[G] == ConstantArray[0, {16, 16}]];
Print["[L8,R8]=0: ", L8 . R8 - R8 . L8 == ConstantArray[0, {16, 16}]];
Print["Charakteristisches Polynom von G: ", Factor[CharacteristicPolynomial[G, x]]];
Print["Eigenwerte von G (exakt, Vielfachheiten): ", Tally[Eigenvalues[G]]];
Print["Eigenwerte von -G: ", Tally[Eigenvalues[-G]]];
Hm = R8 . G;
Print["H = R8.G symmetrisch: ", Hm == Transpose[Hm], "; Eigenwerte: ", Tally[Eigenvalues[Hm]], "; Kernblock: ", Hm[[{1, 9}, {1, 9}]], "; Kopplung Kern-Richtungen null: ", Hm[[{1, 9}, Complement[Range[16], {1, 9}]]] == ConstantArray[0, {2, 14}]];
(* D_theta + cG symbolisch antisymmetrisch *)
Sth[t_] := MatrixExp[t G];
Print["C H C = H: ", Cm . Hm . Cm == Hm, "; C G C = -G: ", Cm . G . Cm == -G];
D0[p_] := Sum[p[[i]] Lm[e[i]], {i, 1, 7}];
(* Konjugation S(t) L(e_i) S(-t) = cos t L(e_i) + sin t L(e_(8+i)) fuer t = Pi/3 exakt *)
Print["S(t) L(e_i) S(-t) = cos t L(e_i) + sin t L(e_(8+i)), t = Pi/3, i = 1..7: ",
  And @@ Table[FullSimplify[Sth[Pi/3] . Lm[e[i]] . Sth[-Pi/3] - (Cos[Pi/3] Lm[e[i]] + Sin[Pi/3] Lm[e[8 + i]])] == ConstantArray[0, {16, 16}], {i, 1, 7}]];
pv = {1, 2, 3, 5, 7, 11, 13};
Dtm = Sth[Pi/3] . D0[pv] . Sth[-Pi/3];
M = Simplify[Dtm + G];
Print["M = D_theta(p) + G, theta = Pi/3, p = (1,2,3,5,7,11,13): antisymmetrisch: ", Simplify[M + Transpose[M]] == ConstantArray[0, {16, 16}]];
ev = Eigenvalues[N[M, 30]];
Print["max |Re| der Eigenwerte (30 Stellen): ", N[Max[Abs[Re[ev]]], 5], "; Eigenwerte Im (sortiert, 8 gerundet): ", Sort[Round[Im[ev], 10^-6]] // N];
M0 = D0[pv] + G;
Print["D_0(p) + G exakt antisymmetrisch: ", M0 + Transpose[M0] == ConstantArray[0, {16, 16}], "; charakt. Polynom: ", Factor[CharacteristicPolynomial[M0, x]]];
(* Z2 *)
z[a_] := {Cos[a], 0, 0, 0, 0, 0, 0, 0, Sin[a], 0, 0, 0, 0, 0, 0, 0};
Print["Z2: F2 = <z,Hz>/|z|^2 bei a = Pi/4: ", Simplify[z[Pi/4] . Hm . z[Pi/4]], "; a = 0: ", Simplify[z[0] . Hm . z[0]]];
Print["Z2: F1 auf span{e0,e8}: alle Produkte der Basis {e0,e8} liegen in span{e0,e8}: ", And @@ Flatten[Table[Total[Abs[Delete[mulr[e[i], e[j]], {{1}, {9}}]]] == 0, {i, {0, 8}}, {j, {0, 8}}]]];
Print["Z2: z = <C> bei a = Pi/4: ", Simplify[z[Pi/4] . Cm . z[Pi/4]], "; a = 0: ", z[0] . Cm . z[0]];
(* F3 symbolisch *)
Print["F3: Drift (Gewichte (1+m z)/2) Simplify = ", Simplify[(1 + m zz)/2 (zz + m)/(1 + m zz) + (1 - m zz)/2 (zz - m)/(1 - m zz) - zz]];
(* F1 Stichproben *)
F1[vs_] := Module[{Q, pr, res, tot = 0},
  Q = Select[Orthogonalize[vs, Tolerance -> 10^-12], Norm[#] > 10^-8 &];
  Do[pr = mulr[Q[[i]], Q[[j]]]; res = pr - Sum[(pr . Q[[k]]) Q[[k]], {k, Length[Q]}]; tot += res . res, {i, Length[Q]}, {j, Length[Q]}];
  {Length[Q], tot}];
uf[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
fl[d_, trip_] := Table[uf[2 Pi k/3 - d, trip[[k + 1]]], {k, 0, 2}];
cur[U_] := {(mulr[U[[1]], U[[2]]] - mulr[U[[2]], U[[1]]])/2, (mulr[U[[2]], U[[3]]] - mulr[U[[3]], U[[2]]])/2, (mulr[U[[1]], U[[3]]] - mulr[U[[3]], U[[1]]])/2};
sysv[d_, trip_] := Module[{U = fl[N[d, 30], trip]}, Join[{e[0], e[8]}, U, cur[U]]];
tN = {e[1], e[2], e[4]}; tG = {e[1], e[2], mulr[e[1], e[2]]};
Print["S4 F1 (N) e1,e2,e4 bei pi/12: {dim, F1} = ", F1[sysv[Pi/12, tN]], "  (Python: 24)"];
Print["S4 F1 (G) e1,e2,e1e2 bei pi/12: {dim, F1} = ", N[F1[sysv[Pi/12, tG]], 5], "  (Python: ~1e-29)"];
Print["Z2 Randrechnung (b): F1 (N) bei delta = 0: ", F1[sysv[0, tN]], "; (G) bei delta = 0: ", F1[sysv[0, tG]], " (Python 18 und 6)"];
phi = 0.0395773407`30;
Print["S11 Stichprobe F1 (N) bei Re pi/6-phi, pi/6+phi, Im pi/12-phi, pi/12+phi: ", Table[F1[sysv[x, tN]][[2]], {x, {Pi/6 - phi, Pi/6 + phi, Pi/12 - phi, Pi/12 + phi}}], " (Python Klassenmittel 18.33202, 18.33202, 23.66798, 23.66798; Einzelkonfiguration kann abweichen)"];
(* B2: Zweige +-theta, theta = Pi/6, Lage (N) e1,e2,e4: F1 und F2 *)
Sn[t_] := MatrixExp[N[t, 30] G];
br[s_] := Module[{th = s Pi/6, U, zc}, U = Table[Sn[th] . uf[2 Pi k/3, tN[[k + 1]]] // N[#, 30] &, {k, 0, 2}]; zc = Sn[th] . e[0]; {F1[Join[{e[0], e[8]}, U, cur[U]]][[2]], (zc + Total[U]) . Hm . (zc + Total[U])/((zc + Total[U]) . (zc + Total[U]))}];
Print["B2: Zweig +theta {F1, F2}: ", br[1], "; Zweig -theta: ", br[-1]];
