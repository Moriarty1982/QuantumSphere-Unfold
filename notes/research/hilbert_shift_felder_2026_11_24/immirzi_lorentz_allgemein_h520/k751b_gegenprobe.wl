(* k751b: Gegenprobe zu H520 (Vorab_H520.md, Commit 1cc2bdec). Teil a symbolisch, Katalog-Signatur, ein Punkt von Teil c. *)
(* Teil a: det M fuer M_ij = Produkt der a_k zwischen i und j, a_k > 1 *)
mat[n_] := Table[Product[a[k], {k, Min[i, j], Max[i, j] - 1}], {i, n}, {j, n}];
Do[Print["n=", n, ": det - (-1)^(n-1) Prod(a_k^2-1) = ",
   Simplify[Det[mat[n]] - (-1)^(n - 1) Product[a[k]^2 - 1, {k, n - 1}]]], {n, 2, 6}];
Print["cosh(a+b) - cosh a cosh b = ", FullSimplify[Cosh[x + y] - Cosh[x] Cosh[y] - Sinh[x] Sinh[y]], " + sinh a sinh b"];
(* Katalog *)
cas[j_] := Sqrt[j (j + 1)]; lin[j_] := j + 1/2;
gam[ar_, w_] := g /. FindRoot[NSum[w[n/2] Exp[-2 Pi g ar[n/2]], {n, 1, Infinity}, WorkingPrecision -> 30] == 1, {g, 1/5}, WorkingPrecision -> 30];
cat = {Log[2]/(Pi Sqrt[3]), gam[lin, 1 &], gam[cas, 1 &], gam[lin, 2 &], gam[cas, 2 &], gam[lin, 2 # + 1 &], gam[cas, 2 # + 1 &]};
Print["Katalog (ABCK, E1, S1, E2, S2, E3, S3): ", N[cat, 9]];
Print["gamma_L = ", N[cat[[5]]/cat[[1]], 12]];
gs = Sort[N[cat, 30]];
Do[m = Table[Max[gs[[i]]/gs[[j]], gs[[j]]/gs[[i]]], {i, n}, {j, n}]; ev = Eigenvalues[m];
  Print["n=", n, ": Signatur (+", Count[ev, _?Positive], ", -", Count[ev, _?Negative], "), det = ", N[Det[m], 7]], {n, 2, 7}];
(* Teil c, ein Punkt: k = 1/2, eta = artanh 0.5494056, rho = gamma (k+1), selbstkonsistent *)
k = 1/2; eta = ArcTanh[0.5494056`20]; jmax = k + 60;
kmat[rho_] := Module[{js = Range[k, jmax], n, K}, n = Length[js]; K = ConstantArray[0, {n, n}];
   Do[K[[i, i]] = k rho k/(js[[i]] (js[[i]] + 1));
    If[i < n, With[{jp = js[[i]] + 1}, K[[i + 1, i]] = -(I/jp) Sqrt[(jp^2 - k^2) (jp^2 + rho^2)/(4 jp^2 - 1)] Sqrt[jp^2 - k^2];
      K[[i, i + 1]] = Conjugate[K[[i + 1, i]]]]], {i, n}]; K];
pop[rho_?NumericQ] := Abs[MatrixExp[-I eta N[kmat[rho], 20]][[All, 1]]]^2;
js = Range[k, jmax];
f[gm_?NumericQ] := 2 Total[pop[gm (k + 1)] Exp[-2 Pi gm Sqrt[js (js + 1)]]] - 1;
sol = gm /. FindRoot[f[gm], {gm, 0.10, 0.12}];
g0 = Log[2]/(Pi Sqrt[3]);
Print["c1: gamma_1/2(eta_sym) = ", N[sol, 10], ", q1 = ", N[g0/sol, 8]];
Print["c2: q2 = ", N[Total[pop[g0 (k + 1)] Sqrt[js (js + 1)]]/Sqrt[k (k + 1)], 8], ", cosh eta = ", N[Cosh[eta], 8], ", Summe P - 1 = ", N[Total[pop[g0 (k + 1)]] - 1, 3]];
