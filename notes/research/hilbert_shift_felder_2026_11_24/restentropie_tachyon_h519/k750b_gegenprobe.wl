(* k750b: Gegenprobe zu H519 (Wolfram Language). Ausgabe in k750b_out.txt *)
a[j_] := Sqrt[j (j + 1)];
z[x_, n1_: 1, n2_: 600] := Sum[2 Exp[-x a[n/2]], {n, n1, n2}];
xM = x /. FindRoot[z[x] == 1, {x, 3/2}, WorkingPrecision -> 30];
xT = Log[2]/a[1/2]; gL = xM/N[xT, 30]; beta = Sqrt[(gL - 1)/(gL + 1)];
Print["x_M = ", xM, "  gamma_L = ", gL, "  beta = ", beta];
(* K1 exakt: Grenzwert der Entropie je Flaeche, Abschnitt n <= 6 genuegt fuer den Grenzwert *)
zz[x_] := Sum[2 Exp[-x a[n/2]], {n, 1, 6}];
am[x_] := Sum[2 a[n/2] Exp[-x a[n/2]], {n, 1, 6}]/zz[x];
sig[x_] := (Log[zz[x]] + x am[x])/am[x];
Print["K1 Limit sigma(x), x->Infinity = ", FullSimplify[Limit[sig[x], x -> Infinity]], "   ln2/a(1/2) = ", FullSimplify[Log[2]/a[1/2]]];
p = Table[2 Exp[-xM a[n/2]], {n, 1, 600}]; amM = Sum[p[[n]] a[n/2], {n, 1, 600}];
s = xM amM; hst = -Total[p Log[p]];
Print["s = ", s, "  s - H_Stufen - ln2 = ", s - hst - Log[2], "  sigma(x_M)/x_T = ", (s/amM)/xT];
Print["K3b ln2/s = ", Log[2]/s, "  H/s = ", hst/s, "  p_1/2 = ", p[[1]], "  Flaechenanteil = ", p[[1]] a[1/2]/amM];
xe = x /. FindRoot[z[x, 2] == 1, {x, 11/10}, WorkingPrecision -> 30];
Print["K3a gamma_exc = ", xe/(2 Pi), "  gamma_M - gamma_T = ", (xM - xT)/(2 Pi)];
Print["K2b Beteiligung Grenzwert (1+b^2)/(1-b^2) = ", (1 + beta^2)/(1 - beta^2)];
Print["KB2 gamma(j_max): ", Table[{n/2, N[(x /. FindRoot[z[x, 1, n] == 1, {x, 12/10}, WorkingPrecision -> 30])/(2 Pi), 9]}, {n, {1, 2, 4, 6, 10, 20}}]];
(* K3c: Abel-Summe auf der imaginaeren Achse *)
zc[y_, e_] := Module[{n = N[Range[Ceiling[100/e]]]}, 2 Total[Exp[-(e + I y) 0.5 Sqrt[n (n + 2)]]]];
best = First@MinimalBy[Table[{Abs[zc[y, 0.003] - 1], y}, {y, 0.01, 4 Pi - 0.01, 0.005}], First];
Print["K3c min |Z-1| (eps = 0.003) = ", best];
(* KB3 SdS, Lambda = 3 *)
rat[mu_?NumericQ] := Module[{m = mu/(3 Sqrt[3]), r}, r = Sort@Select[r /. NSolve[r^3 - r + 2 m == 0, r, Reals, WorkingPrecision -> 30], # > 0 &];
   {(r[[2]]/r[[1]])^2, Abs[2 m/r[[1]]^2 - 2 r[[1]]]/Abs[2 m/r[[2]]^2 - 2 r[[2]]]}];
ratA[mu_?NumericQ] := rat[mu][[1]]; ratT[mu_?NumericQ] := rat[mu][[2]];
Print["KB3 mu(A) = ", mu /. FindRoot[ratA[mu] == gL, {mu, 0.9, 0.99}], "  mu(T) = ", mu /. FindRoot[ratT[mu] == gL, {mu, 0.7, 0.8}]];
Print["Kontrolle mu = 0.5: ", rat[0.5`30]];
