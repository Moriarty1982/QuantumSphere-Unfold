(* k696b (H466) Gegenprobe in Wolfram Language: exakte/symbolische Kontrolle der Kernaussagen von k696.
   Modell: pro Richtung n_m eine Ebene; u(th) = {Cos th, Sin th}, I = Drehung um Pi/2, G auf den Richtungen = -I/2, Kern: G = -(3/2) I.
   herm(a,b) = a.b + i (I a).b.  Nicht in Wolfram: Pruefgleichung, Sedenionenprodukt, 16x16-Symmetrien (nur Python). *)
rot[x_] := RotationMatrix[x];
u[th_] := {Cos[th], Sin[th]};
Iop = rot[Pi/2]; Gd = -Iop/2; Gk = -(3/2) Iop;
herm[a_, b_] := a.b + I (Iop.a).b;
Wf[eps_, j_, s_, d0_, d_] := Sum[herm[u[2 Pi (eps m + j)/3 - s d0], Gd.u[2 Pi m/3 - d]], {m, 0, 2}];
Print["A  W[G] symbolisch (generisches d0, d), eps = +1:"];
Do[Print["  j = ", j, ": W - (-(I/2) 3 Exp[-I (2 Pi j/3 - d0 + d)]) = ", FullSimplify[ExpToTrig[Wf[1, j, 1, d0, d] + (I/2) 3 Exp[-I (2 Pi j/3 - d0 + d)]]]], {j, 0, 2}];
Print["  eps = -1, j = 0,1,2: W = ", Table[FullSimplify[ExpToTrig[Wf[-1, j, 1, d0, d]]], {j, 0, 2}]];
phi = 0.0395773`30; dR = (Pi/6 - phi)/2; dI = Pi/12;
Print["B  S3-Tabelle (numerisch aus exakter Formel, 20 Stellen): (eps, j): W, |ReW|, |ImW|, ov = Sum a.b"];
ov[eps_, j_] := Sum[u[2 Pi (eps m + j)/3 - dR].u[2 Pi m/3 - dI], {m, 0, 2}];
E0[J_] := -Sqrt[J^2 + 4];
Do[w = N[Wf[e, j, 1, dR, dI], 20]; o = N[ov[e, j], 20];
  Print["  (", e, ", ", j, "): W = ", NumberForm[w, 8], ", |ReW| = ", NumberForm[Abs[Re[w]], 8], ", |ImW| = ", NumberForm[Abs[Im[w]], 8], ", ov = ", NumberForm[o, 8],
    ", E0(|ImW|) = ", NumberForm[E0[Abs[Im[w]]], 8], ", E0(|ov|) = ", NumberForm[E0[Abs[o]], 8]], {e, {1, -1}}, {j, 0, 2}];
Print["  F3 |ImW| und F4 |ov| exakt: |ImW|(j=0) = 3/2 Cos[dI - dR] = ", N[3/2 Cos[dI - dR], 12], "; ov(j=0) = 3 Cos[dI - dR] = ", N[3 Cos[dI - dR], 12]];
Print["   Numerisch |ImW| j=0,1,2: ", Table[Abs[Im[N[Wf[1, j, 1, dR, dI]]]], {j, 0, 2}], " ; ", Table[Abs[N[ov[1, j]]], {j, 0, 2}]];
Print["C  Holonomie: MatrixExp[2 Pi G] auf Richtungsblock und Kernblock: ", MatrixExp[2 Pi Gd], " ; ", MatrixExp[2 Pi Gk], " ; Gegenphase u[th + Pi] + u[th] = ", Simplify[u[th + Pi] + u[th]]];
Print["   W[-R, -I] - W[R, I] = ", FullSimplify[Sum[herm[-u[a[m]], Gd.(-u[b[m]])] - herm[u[a[m]], Gd.u[b[m]]], {m, 0, 2}]]];
Print["D  Windung: Summe der Phasenspruenge 3 * (2 Pi/3)/(2 Pi) = ", 3 (2 Pi/3)/(2 Pi), " (eps = +1); eps = -1: ", 3 (-2 Pi/3)/(2 Pi)];
Print["E  Brannen-Massenoperator, Spektrum 1 + Sqrt[2] Cos[d + 2 Pi k/3]: d = Pi/12 und d + Pi (X -> -X):"];
Print["   d = Pi/12: ", N[Table[1 + Sqrt[2] Cos[Pi/12 + 2 Pi k/3], {k, 0, 2}], 10], " ; d = 13 Pi/12: ", N[Table[1 + Sqrt[2] Cos[13 Pi/12 + 2 Pi k/3], {k, 0, 2}], 10],
  " ; gleiche Mengen: ", Sort[N[Table[1 + Sqrt[2] Cos[Pi/12 + 2 Pi k/3], {k, 0, 2}]]] == Sort[N[Table[1 + Sqrt[2] Cos[13 Pi/12 + 2 Pi k/3], {k, 0, 2}]]]];
b2[d_] := Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2;
Print["   H245 A: b^2(Pi/6 - phi) = ", N[b2[Pi/6 - phi], 8], ", b^2(Pi/6 + phi) = ", N[b2[Pi/6 + phi], 8]];
Print["F  HC-Martingal: ", Simplify[(1 + m z)/2 (z + m)/(1 + m z) + (1 - m z)/2 (z - m)/(1 - m z) - z], " ; Gewicht bei z = 0: ", (1 + m 0)/2];
d2[M_, x_] := x^2/(Sqrt[M^2 + x^2] + M);
Print["   Kontrolle H465: Zweig ++ Spinmittel (3 d2(x) + d2(3x))/4 > 0 fuer M, x > 0: ", Reduce[ForAll[{M, x}, M > 0 && x > 0, (3 d2[M, x] + d2[M, 3 x])/4 > 0], Reals]];
Print["G  Gauss-Verschlingungszahl der Orbits (a e^{i q1 t}, b e^{i q2 t}) (stereographisch), N = 240 Stuetzstellen:"];
lk[q1_, q2_, n_] := Module[{c, c1, c2, d1, d2v, m1, m2, tot},
  c[a_, b_] := Table[With[{t = 2 Pi k/n, z1 = a Exp[I q1 2 Pi k/n], z2 = b Exp[I q2 2 Pi k/n]}, {Re[z1], Im[z1], Re[z2]}/(1 - Im[z2])], {k, 0, n - 1}];
  c1 = c[Cos[0.5], Sin[0.5]]; c2 = c[Cos[1.1], Sin[1.1]];
  d1 = RotateLeft[c1] - c1; d2v = RotateLeft[c2] - c2; m1 = c1 + d1/2; m2 = c2 + d2v/2;
  tot = Sum[Cross[d1[[i]], d2v[[k]]].(m1[[i]] - m2[[k]])/Norm[m1[[i]] - m2[[k]]]^3, {i, n}, {k, n}]/(4 Pi); tot];
Print["   Gewichte (3,1): ", lk[3, 1, 240], " ; (-3,-1): ", lk[-3, -1, 240], " ; (3,-1): ", lk[3, -1, 240]];
