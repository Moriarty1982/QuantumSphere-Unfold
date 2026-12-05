(* k697b (H467) Gegenprobe in Wolfram Language: exakte/symbolische Kontrolle der Kernaussagen von k697.
   Modell wie k696b: pro Richtung n_m eine Ebene; u(th) = {Cos th, Sin th}, I = Drehung um Pi/2, G auf den Richtungen = -I/2.
   herm(a,b) = a.b + i (I a).b.  Komplexe Sprache H290: R_m = e^{i a_m} p_m, I_m = e^{i b_m} p_m (gleiche reelle Richtung p_m), Kernanteil von R_m I_m = -h(R_m, I_m) = -Exp[i (b_m - a_m)].
   Nicht in Wolfram: Sedenionenprodukt, Pruefgleichung, 16x16-Symmetrien (nur Python). *)
rot[x_] := RotationMatrix[x];
u[th_] := {Cos[th], Sin[th]};
Iop = rot[Pi/2]; Gd = -Iop/2;
herm[a_, b_] := a.b + I (Iop.a).b;
al[eps_, j_, s_, d0_, m_] := 2 Pi (eps m + j)/3 - s d0;
be[d_, m_] := 2 Pi m/3 - d;
hs[eps_, j_, s_, d0_, d_] := Sum[herm[u[al[eps, j, s, d0, m]], u[be[d, m]]], {m, 0, 2}];
Wf[eps_, j_, s_, d0_, d_] := Sum[herm[u[al[eps, j, s, d0, m]], Gd.u[be[d, m]]], {m, 0, 2}];
ovs[eps_, j_, s_, d0_, d_] := Sum[u[al[eps, j, s, d0, m]].u[be[d, m]], {m, 0, 2}];
SKm[eps_, j_, s_, d0_, d_] := -Sum[Exp[I (be[d, m] - al[eps, j, s, d0, m])], {m, 0, 2}];
Print["A  Identitaeten (symbolisch in d0, d; s = 1):"];
Do[Print["  eps = +1, j = ", j, ": ov - 3 Cos[2 Pi j/3 - d0 + d] = ", FullSimplify[ExpToTrig[ovs[1, j, 1, d0, d] - 3 Cos[2 Pi j/3 - d0 + d]]],
  " ; ov + Re S_K = ", FullSimplify[ExpToTrig[ovs[1, j, 1, d0, d] + ComplexExpand[Re[SKm[1, j, 1, d0, d]], {d0, d}]]],
  " ; W - (I/2) S_K = ", FullSimplify[ExpToTrig[Wf[1, j, 1, d0, d] - (I/2) SKm[1, j, 1, d0, d]]]], {j, 0, 2}];
Print["  Sum herm + S_K (j = 0..2, erwartet 0) = ", Table[FullSimplify[ExpToTrig[hs[1, j, 1, d0, d] + SKm[1, j, 1, d0, d]]], {j, 0, 2}], " ; Sum herm - S_K (j = 0, nicht Null erwartet) = ", FullSimplify[ExpToTrig[hs[1, 0, 1, d0, d] - SKm[1, 0, 1, d0, d]]]];
Print["  eps = -1, j = 0,1,2: ov = ", Table[FullSimplify[ExpToTrig[ovs[-1, j, 1, d0, d]]], {j, 0, 2}], " ; S_K = ", Table[FullSimplify[ExpToTrig[SKm[-1, j, 1, d0, d]]], {j, 0, 2}], " ; W = ", Table[FullSimplify[ExpToTrig[Wf[-1, j, 1, d0, d]]], {j, 0, 2}]];
Print["  Im W + ov/2 (eps = +1, j = 0..2) = ", Table[FullSimplify[ExpToTrig[ComplexExpand[Im[Wf[1, j, 1, d0, d]], {d0, d}] + ovs[1, j, 1, d0, d]/2]], {j, 0, 2}], " (d0, d reell)"];
Print["  s = -1: ov - 3 Cos[2 Pi j/3 + d0 + d] = ", Table[FullSimplify[ExpToTrig[ovs[1, j, -1, d0, d] - 3 Cos[2 Pi j/3 + d0 + d]]], {j, 0, 2}]];
phi = 0.0395773`30; dR = (Pi/6 - phi)/2; dI = Pi/12;
Print["B  Sechs Elemente, 20 Stellen (Z01-Lesart d0 = (Pi/6 - phi)/2, dI = Pi/12, s = 1): ov, E0(|ov|) kollektiv (K), E_P pro Bond (P); c = 1 und c = 4, Gam = 1"];
E0f[J_, G_: 1] := -Sqrt[J^2 + 4 G^2];
ovm[e_, j_, s_: 1, d0_: dR, d_: dI] := Table[N[u[al[e, j, s, d0, m]].u[be[d, m]], 20], {m, 0, 2}];
Do[Print["  (", e, ", ", j, "): ov_m = ", NumberForm[ovm[e, j], 8], ", ov = ", NumberForm[Total[ovm[e, j]], 8],
   " ; c=1: E_K = ", NumberForm[E0f[Abs[Total[ovm[e, j]]]], 8], ", E_P = ", NumberForm[Total[E0f[Abs[#]] & /@ ovm[e, j]], 8],
   " ; c=4: E_K = ", NumberForm[E0f[4 Abs[Total[ovm[e, j]]]], 8], ", E_P = ", NumberForm[Total[E0f[4 Abs[#]] & /@ ovm[e, j]], 8]], {e, {1, -1}}, {j, 0, 2}];
Print["C  Eindeutigkeitsbereich von (+,0): Abs[Cos[x]] gegen Abs[Cos[x +- 2 Pi/3]] (x = dI - s d0)"];
Print["  Tie bei x = Pi/6: Cos[Pi/6]^2 - Cos[Pi/6 + 2 Pi/3]^2 = ", FullSimplify[Cos[Pi/6]^2 - Cos[Pi/6 + 2 Pi/3]^2], " ; bei x = -Pi/6 (j = 2): ", FullSimplify[Cos[-Pi/6]^2 - Cos[-Pi/6 - 2 Pi/3]^2]];
uni[x_] := Cos[x]^2 > Cos[x + 2 Pi/3]^2 && Cos[x]^2 > Cos[x - 2 Pi/3]^2;
xs = Table[x, {x, -Pi/2, Pi/2, Pi/1800}];
good = Select[xs, uni[N[#]] &];
Print["  Gitter 0,1 Grad, x in [-90, 90] Grad: (+,0) strikt tiefstes fuer x in [", N[Min[good] 180/Pi, 6], ", ", N[Max[good] 180/Pi, 6], "] Grad (erwartet |x| < 30)"];
Print["  Z01 s = +1: x = dI - dR = ", N[(dI - dR) 180/Pi, 8], " Grad; s = -1: x = dI + dR = ", N[(dI + dR) 180/Pi, 8], " Grad (< 30: eindeutig, Luecke klein); Baum s = -1: x = Pi/6 (Tie)"];
Print["D  Gam-Reihe: Series[-Sqrt[J^2 + 4 G^2], {G, Infinity, 1}] = ", Series[-Sqrt[J^2 + 4 G^2], {G, Infinity, 1}] // Normal, " ; Luecke E0(J') - E0(J) = ", Series[-Sqrt[Jp^2 + 4 G^2] + Sqrt[J^2 + 4 G^2], {G, Infinity, 1}] // Normal];
Print["   Relaxationsendpunkt: max_chi |ov(chi)| = 3 (bei chi = d0 - d): E0 = ", N[E0f[3], 10], " ; Z3-Start j: |ov| = ", N[Abs[3 Cos[2 Pi # /3 - dR + dI]] & /@ {0, 1, 2}, 8], " (Rest vor Relaxation)"];
Print["E  H440: H = -G (XI + IX) + J ZZ, Eigenwerte (G, J > 0 symbolisch) = ", Eigenvalues[-G (KroneckerProduct[PauliMatrix[1], IdentityMatrix[2]] + KroneckerProduct[IdentityMatrix[2], PauliMatrix[1]]) + J KroneckerProduct[PauliMatrix[3], PauliMatrix[3]]] // FullSimplify];
Print["   Zweig ++ (H465): Spinmittel d2-Form (3 d2(x) + d2(3x))/4 > 0: ", Reduce[ForAll[{M, x}, M > 0 && x > 0, (3 x^2/(Sqrt[M^2 + x^2] + M) + 9 x^2/(Sqrt[M^2 + 9 x^2] + M))/4 > 0], Reals]];
