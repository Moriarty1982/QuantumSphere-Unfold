(* k551b: Gegenprobe zu k551 (Test H324), Wolfram Language, exakt wo moeglich; eigenes Produkt, eigene Mischungsrechnung *)
Print["=== Teil A ==="];
ap = A (1 + e)/2; bp = A (1 - e)/2; am = bp; bm = ap;
as = ap + Exp[I c] am; bs = bp + Exp[I c] bm;
Print["A1 |a|^2 - |b|^2 der Ueberlagerung: ", FullSimplify[ComplexExpand[as Conjugate[as] - bs Conjugate[bs]], Element[{A, e, c}, Reals]]];
Print["   |a|^2: ", FullSimplify[ComplexExpand[as Conjugate[as]], Element[{A, e, c}, Reals]]];
Print["A2 Q/omega = ", Factor[ap^2 - bp^2], "; E/omega^2 = ", Factor[ap^2 + bp^2], "; zweite Ableitung bei 0: ", D[ap^2 + bp^2, {e, 2}] /. e -> 0];

Print["=== Teil B ==="];
kp = DiagonalMatrix[{Sqrt[(1 + m)/2], Sqrt[(1 - m)/2]}]; km = DiagonalMatrix[{Sqrt[(1 - m)/2], Sqrt[(1 + m)/2]}];
hs0 = {1, 1}/Sqrt[2];
up = kp . hs0; um = km . hs0;
Print["B1 Gewichte fuer HS(0): ", Simplify[{up . up, um . um}], "; Ausgang - ist Spiegel von +: ", Simplify[up - Reverse[um]]];
epsPlus = Simplify[(up[[1]] - up[[2]])/(up[[1]] + up[[2]]), 0 < m < 1];
Print["   eps nach + : ", epsPlus, "; mit m = 2 eps/(1 + eps^2): ", FullSimplify[epsPlus /. m -> 2 x/(1 + x^2), 0 < x < 1]];
Print["   sqrt(1 - m^2) bei eps = beta gegen 1/gamma_L = (1 - beta^2)/(1 + beta^2): ", FullSimplify[Sqrt[1 - (2 b/(1 + b^2))^2] - (1 - b^2)/(1 + b^2), 0 < b < 1]];
(* allgemeiner Zustand mit z = <sigma_z>: Gewichte und neues z *)
psi = {Sqrt[(1 + z)/2], Sqrt[(1 - z)/2]};
wp = Simplify[(kp . psi) . (kp . psi)]; wm = Simplify[(km . psi) . (km . psi)];
zp = Simplify[((kp . psi)[[1]]^2 - (kp . psi)[[2]]^2)/wp]; zm = Simplify[((km . psi)[[1]]^2 - (km . psi)[[2]]^2)/wm];
Print["B3 Gewichte: ", {wp, wm}, "; z nach +/-: ", {zp, zm}, "; Geschwindigkeitsaddition: ", Simplify[{zp - (z + m)/(1 + m z), zm - (z - m)/(1 - m z)}]];
Print["   Erwartungswert von z nach einem Schritt minus z (Martingal): ", Simplify[wp zp + wm zm - z]];
Print["   eps = 1/2: m = ", 2 (1/2)/(1 + 1/4), ", Gewichte ", {(1 + 4/5)/2, (1 - 4/5)/2}, ", Kohaerenz ", Sqrt[1 - 16/25], ", Rapiditaet von z: ", FullSimplify[ArcTanh[4/5]]];
beta = 0.5494056410`20;
Print["   eps = beta_sym: m = ", N[2 beta/(1 + beta^2), 10], ", (1 - m)/2 = ", N[(1 - 2 beta/(1 + beta^2))/2, 8]];

Print["=== Teil C ==="];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16];
lm[v_] := Transpose[Table[mul[v, ee[[k]]], {k, 16}]]; rm[v_] := Transpose[Table[mul[ee[[k]], v], {k, 16}]];
l8 = lm[ee[[9]]]; r8 = rm[ee[[9]]]; g = -l8/2 - r8; jj = Inverse[l8] . r8;
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; kk = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
Print["C G C + G = 0: ", cc0 . g . cc0 + g == 0 g, "; C L8 C = -L8: ", cc0 . l8 . cc0 == -l8, "; C J C = J: ", cc0 . jj . cc0 == jj];
Print["K L8 K = -R8: ", kk . l8 . kk == -r8, "; K G K = L8 + R8/2: ", kk . g . kk == l8 + r8/2, "; C K G K C = -L8 - R8/2: ", cc0 . kk . g . kk . cc0 == -l8 - r8/2];
Print["K G K = +-G? ", {kk . g . kk == g, kk . g . kk == -g}];
u[t_, i_] := Cos[t] ee[[i + 1]] + Sin[t] ee[[i + 9]];
Print["C L(u_theta) C = L(u_-theta): ", Simplify[cc0 . lm[u[t, 1]] . cc0 - lm[u[-t, 1]]] == 0 l8, "; K L(u_theta) K = -R(u_theta): ", Simplify[kk . lm[u[t, 1]] . kk + rm[u[t, 1]]] == 0 l8];
Print["C Exp[x G] C = Exp[-x G]: ", Simplify[cc0 . MatrixExp[x g] . cc0 - MatrixExp[-x g]] == 0 l8];
Print["Eigenwerte von G: ", Tally[Eigenvalues[g]]];
Print["G auf Kern und Richtung in Einheiten von L8: ", {(g . ee[[1]]) . (l8 . ee[[1]]), (g . ee[[2]]) . (l8 . ee[[2]])}, "; Hand-Bild: ", {(kk . g . kk . ee[[1]]) . (l8 . ee[[1]]), (kk . g . kk . ee[[2]]) . (l8 . ee[[2]])}];

Print["=== Teil D (volles Mischungsmodell, eigene Rechnung) ==="];
phi = 0.0395773407`30; kK = 2/3; me = 0.51099895`30; mmu = 105.6583755`30; mtau = 1776.93`30;
tt = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; t2 = tt . tt;
em[i_, j_] := SparseArray[{{i, j} -> 1}, {3, 3}] // Normal;
k2 = I (-em[1, 2] + em[2, 1] + em[2, 3] - em[3, 2])/Sqrt[2]; e1 = k2/Sqrt[2];
e2 = I (em[1, 2] - em[2, 1] + em[2, 3] - em[3, 2])/(2 Sqrt[3]) - I (em[1, 3] - em[3, 1])/Sqrt[3];
cm[rho_, d_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] tt + Exp[-I d] t2);
br[d_] := Table[1 + Sqrt[6 kK - 2] Cos[d + 2 Pi k/3], {k, 0, 2}];
nhat[dn_] := Module[{l = SortBy[N[br[dn], 30], Abs], cq, bq}, cq = l[[1]] - 1; bq = Sqrt[((l[[2]] - l[[3]])^2 - cq^2)/8]; {{1, bq, cq}, {bq, 1, -bq}, {cq, -bq, 1}}];
esort[mat_] := Module[{v, w, o}, {v, w} = Eigensystem[N[mat, 30]]; o = Ordering[Abs[v]]; w = Orthogonalize[w[[o]]]; {v[[o]], Transpose[w]}];
kap = (2/3) 6 Sqrt[2/3] Sin[phi/2]; a0 = -30 Degree - phi/2;
pp[s_] := s kap (Cos[a0] e1 + Sin[a0] e2);
tgt = Sqrt[{me, mmu}/mtau];
fit[pmat_, sgn_] := Module[{f, sol, r, d},
   f[r_?NumericQ, d_?NumericQ] := Module[{ev = Sort[Abs[Eigenvalues[N[cm[r, d] + pmat, 30]]]]}, ev[[;; 2]]/ev[[3]] - tgt];
   sol = FindRoot[f[r, d] == {0, 0}, {{r, 1}, {d, sgn (Pi/12 - phi + 2 Pi/3)}}, WorkingPrecision -> 25, MaxIterations -> 200];
   {r, d} /. sol];
ang[pmat_, sgn_] := Module[{rd, ue, un, v, p2, s13, s12, s23, jar},
   rd = fit[pmat, sgn]; ue = esort[cm[rd[[1]], rd[[2]]] + pmat][[2]]; un = esort[nhat[Pi/6 - phi]][[2]];
   v = ConjugateTranspose[ue] . un; p2 = Abs[v]^2; s13 = p2[[1, 3]]; s12 = p2[[1, 2]]/(1 - s13); s23 = p2[[2, 3]]/(1 - s13);
   jar = Im[v[[1, 1]] v[[2, 2]] Conjugate[v[[1, 2]]] Conjugate[v[[2, 1]]]];
   {N[s12, 8], N[s13, 8], N[s23, 8], N[p2[[1, 1]], 6], N[jar/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13)), 8], N[rd[[2]], 8]}];
Print["Spalten: sin2 th12, sin2 th13, sin2 th23, |U_e1|^2, sin delta_CP, gefundene Phase delta"];
Print["Zweig, s = +1:   ", ang[pp[1], 1]];
Print["Spiegel, conj P: ", ang[Conjugate[pp[1]], -1]];
Print["Zweig, s = -1:   ", ang[pp[-1], 1]];
Print["Spiegel, s = -1: ", ang[Conjugate[pp[-1]], -1]];
