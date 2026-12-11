(* k839b: Wolfram-Gegenprobe zu k839 (Test H569). Eigenstaendig, exakt/symbolisch bzw. 30 Stellen.
   Fallstrick: N vor Sort. *)
ClearAll["Global`*"];
e[i_, j_] := Normal[SparseArray[{i, j} -> 1, {3, 3}]];
jm[a_, b_] := I (e[a, b] - e[b, a]);                       (* j_ab = i(E_ab - E_ba), 1-basiert *)
E1m = (-jm[1, 2] + jm[2, 3])/2;
E2m = (jm[1, 2] + jm[2, 3])/(2 Sqrt[3]) - jm[1, 3]/Sqrt[3];
fro[M_] := Sqrt[Simplify[Tr[ConjugateTranspose[M].M], Assumptions -> Element[x, Reals]]];
Print["E1, E2 hermitesch: ", ConjugateTranspose[E1m] == E1m, " ", ConjugateTranspose[E2m] == E2m,
      "; ||E1||^2 = ", Tr[ConjugateTranspose[E1m].E1m], ", ||E2||^2 = ", Simplify[Tr[ConjugateTranspose[E2m].E2m]], ", <E1,E2> = ", Simplify[Tr[ConjugateTranspose[E1m].E2m]]];
(* Kantenstroeme gegenueber Ort k (zyklisch): L0 = i(E23 - E32), L1 = i(E31 - E13), L2 = i(E12 - E21) *)
Lk = {jm[2, 3], I (e[3, 1] - e[1, 3]), jm[1, 2]};
Print["Gram(L_k) = ", Simplify[Table[Tr[ConjugateTranspose[Lk[[a]]].Lk[[b]]], {a, 3}, {b, 3}]]];
dBaum = Pi/6;
do[k_] := Cos[dBaum - x + 2 Pi k/3] - Cos[dBaum + 2 Pi k/3];     (* k = 0,1,2 *)
doo = Table[do[k], {k, 0, 2}];
Print["Delta o_k = ", FullSimplify[doo, 0 < x < Pi/2]];
Print["||Delta o||^2 = ", FullSimplify[doo.doo, 0 < x < Pi/2], "  (= 6 sin^2(x/2)?) ", FullSimplify[doo.doo - 6 Sin[x/2]^2, 0 < x < Pi/2] === 0];
(* Modell-P (k525 full_model, Z01, edge = -1, s = +1): a = -30 Grad - x/2, kappa = lam 2 Sqrt[6] Sin[x/2] *)
a[x_] := -Pi/6 - x/2;
Pm[x_, lam_] := lam 2 Sqrt[6] Sin[x/2] (Cos[a[x]] E1m + Sin[a[x]] E2m);
(* Zuordnung der Python-Suche: Ort 0 -> +j12, Ort 1 -> +j02 (= -L1), Ort 2 -> +j01 *)
Q = doo[[1]] Lk[[1]] - doo[[2]] Lk[[2]] + doo[[3]] Lk[[3]];
res = FullSimplify[Pm[x, 2/3] - Sqrt[2] (2/3) Q, 0 < x < Pi/2];
Print["T1 exakte Identitaet P_model(lam=2/3) = Sqrt[2] (2/3) (Do0 L0 - Do1 L1 + Do2 L2): Rest = ", res, " ; Nullmatrix: ", res === ConstantArray[0, {3, 3}]];
Print["   ohne Vorzeichen (rein zyklisch, alle +): Rest = ", MatrixForm[FullSimplify[Pm[x, 2/3] - Sqrt[2] (2/3) (doo.Lk), 0 < x < Pi/2] /. x -> 1/10 // N]];
(* lam_R *)
frob[M_] := Sqrt[Simplify[Tr[ConjugateTranspose[M].M], 0 < x < Pi/2]];
lamR[cR_] := FullSimplify[cR frob[Q]/(2 Sqrt[6] Sin[x/2]), 0 < x < Pi/2];
rules = {"R0" -> Sqrt[2] 2/3, "R1" -> Sqrt[2], "R2" -> 1, "R3" -> 2, "R5" -> 1/Sqrt[2], "R2a" -> 2/3, "R3a" -> 4/3, "R5a" -> 2/(3 Sqrt[2])};
Do[Print["T1 lam_", r[[1]], " = ", lamR[r[[2]]], " = ", N[lamR[r[[2]]], 20]], {r, rules}];
(* R4: Brannen-Zirkulante *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[rho_, d_] := IdentityMatrix[3] + rho/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
Print["Cm hermitesch: ", FullSimplify[ConjugateTranspose[Cm[1, d0]] - Cm[1, d0], Element[d0, Reals]] // MatrixForm];
Print["Eigenwerte C(1,d): ", FullSimplify[Sort[Eigenvalues[Cm[1, d0]]], Element[d0, Reals]] // Simplify, "  (1 + Sqrt[2] Cos[d + 2 Pi k/3]: Brannen-Faktor Sqrt[2])"];
Print["Eigenwerte numerisch d0=0.3: ", N[Sort[Eigenvalues[N[Cm[1, 3/10], 30]]], 15], " gegen ", N[Sort[Table[1 + Sqrt[2] Cos[3/10 + 2 Pi k/3], {k, 0, 2}]], 15]];
dC = Cm[1, dBaum - x] - Cm[1, dBaum];
lamR4 = FullSimplify[frob[dC]/(2 Sqrt[6] Sin[x/2]), 0 < x < Pi/2];
Print["T1 lam_R4 = ||C(pi/6 - x) - C(pi/6)||_F/(2 Sqrt6 Sin[x/2]) = ", lamR4, " = ", N[lamR4, 20]];
d0g = 2 Pi/3 + Pi/12;
lamR4g = FullSimplify[frob[Cm[1, d0g - x] - Cm[1, d0g]]/(2 Sqrt[6] Sin[x/2]), 0 < x < Pi/2];
Print["T1 lam_R4 (delta0 = 2Pi/3 + Pi/12) = ", lamR4g];
(* T3: X = ad(C0)^-1 P exakt: unbekannte komplexe 3x3 X, i[X,C0] = P1, Tr(T^k^dagger X) = 0 (senkrecht zum Kommutanten span{1,T,T^2}) *)
Xs = Table[xx[i, j], {i, 3}, {j, 3}];
Xsol[C0_, P1_] := Module[{eqs, vars, sol},
  vars = Flatten[Xs];
  eqs = Join[Flatten[I (Xs.C0 - C0.Xs) - P1], {Tr[Xs], Tr[ConjugateTranspose[T].Xs], Tr[ConjugateTranspose[T.T].Xs]}];
  sol = Solve[Thread[eqs == 0], vars];
  Xs /. First[sol]];
P1lim[lam_] := lam Sqrt[6] (Cos[-Pi/6] E1m + Sin[-Pi/6] E2m);
C3p4 = Cm[1, 3 Pi/4];
X1B = Simplify[Xsol[C3p4, P1lim[lam]], Element[lam, Reals]];
Print["T3 Variante B (C0 bei delta0 = 3Pi/4, Limes x -> 0): X1 = ", MatrixForm[X1B]];
Print["   hermitesch: ", Simplify[ConjugateTranspose[X1B] - X1B, Element[lam, Reals]] === ConstantArray[0, {3, 3}],
      "; Probe i[X1,C0] - P1 = ", Simplify[I (X1B.C3p4 - C3p4.X1B) - P1lim[lam]] === ConstantArray[0, {3, 3}]];
Print["   ||X1||_F^2 = ", FullSimplify[Tr[ConjugateTranspose[X1B].X1B], Element[lam, Reals]], "  => ||X1||_F = 2 Sqrt[2] lam"];
Print["   Eigenwerte X1 = ", FullSimplify[Eigenvalues[X1B], lam > 0]];
(* Variante A: C0 bei delta0(phi) mit phi = 0.0395773407, 30 Stellen *)
phi = SetPrecision[0.0395773407, 30];
C0A = N[Cm[1, 2 Pi/3 + Pi/12 - phi], 30];
Do[
  X1A = Xsol[C0A, N[P1lim[lam0], 30]];
  Print["T3 Variante A lam = ", lam0, ": ||X1||_F = ", N[Sqrt[Tr[ConjugateTranspose[X1A].X1A]], 25], ", Eigenwerte = ", N[Sort[Re[Eigenvalues[X1A]]], 20]],
  {lam0, {1/3, Sqrt[2]/3, 1/2, 2/3, 1/Sqrt[2], 2 Sqrt[2]/3, 1, Sqrt[2]}}];
(* Variante A bei x = phi, lam = 2/3: ||X||_HS (H498: 0.08687099) *)
Pphi = N[Pm[phi, 2/3], 30];
XA = Xsol[C0A, Pphi];
Print["T3 H498-Kontrolle ||X||_HS (lam = 2/3, x = phi) = ", N[Sqrt[Tr[ConjugateTranspose[XA].XA]], 15], " (H498: 0.08687099)"];
(* Messwerte s13-Pull-Kontrolle des Modells wird in Python gerechnet (Massenfit); hier nicht. *)
Print["Ende k839b."];
