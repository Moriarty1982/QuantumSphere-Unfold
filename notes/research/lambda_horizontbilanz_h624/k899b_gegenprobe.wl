(* H624 (k899b): unabhaengige Gegenprobe in Wolfram Language. Einheiten 8 Pi G/3 = c = 1, H_Lambda = 1. *)
(* Teil A: Teil a symbolisch. *)
tS = (h/(2 Pi)) (Pi/(g h^2));
eM = om (3 h^2/(8 Pi g)) (4 Pi/3)/h^3;
Print["a1 E_M/(T S) - Omega_M = ", Simplify[eM/tS - om]];
sol = y[a] /. First[DSolve[y'[a] == -8 Pi g rho0/a^4, y[a], a]];
Print["a2 H^2(a) = ", InputForm[sol]];
Print["a3 C>0: ", InputForm[With[{i = Integrate[1/(u^2 Sqrt[1 + u^-3]), {u, 1, Infinity}]}, {i, N[i, 30]}]]];
Print["a3 C=0: ", InputForm[Integrate[1/(u^2 Sqrt[u^-3]), {u, 1, Infinity}]]];
(* Teil B: Katalog. *)
wp = 30;
hu[u_] := Sqrt[1 + u^-3]; xu[u_] := 1/(1 + u^3); tt[u_] := 2/3 ArcSinh[u^(3/2)];
re[u_?NumericQ] := u NIntegrate[1/Sqrt[v^4 + v], {v, u, Infinity}, WorkingPrecision -> 40, PrecisionGoal -> 32, MaxRecursion -> 30];
rp[u_?NumericQ] := u NIntegrate[1/Sqrt[v^4 + v], {v, 0, u}, WorkingPrecision -> 40, PrecisionGoal -> 32, MaxRecursion -> 30];
f3[u_?NumericQ] := hu[u] tt[u] - 1;
f4[u_?NumericQ] := rp[u] - re[u];
(* B5: u-Ableitung von R_E (H R_E - 1), mit dR_E/du = (H R_E - 1)/(u H) und H'(u) = -3/(2 u^4 H) *)
f5[u_?NumericQ] := Module[{r = re[u], h = hu[u], dr}, dr = (h r - 1)/(u h); dr (2 h r - 1) - r^2 3/(2 u^4 h)];
f7[u_?NumericQ] := xu[u] hu[u]^2 re[u]^2 - 1;
f8[u_?NumericQ] := xu[u] hu[u]^2 rp[u]^2 - 1;
f9[u_?NumericQ] := tt[u] - re[u];
f10[u_?NumericQ] := re[u]^2 - 1/2;
grid = 10^(Range[-60, 40, 4]/20);
Do[Module[{vals, br, xs},
   vals = N[s[[2]] /@ N[grid, 40], 20];
   br = Select[Range[Length[grid] - 1], Sign[vals[[#]]] != Sign[vals[[# + 1]]] &];
   xs = Table[xu[u /. FindRoot[s[[2]][u], {u, N[grid[[i]], 40], N[grid[[i + 1]], 40]}, Method -> "Brent", WorkingPrecision -> wp, AccuracyGoal -> 24, PrecisionGoal -> 24]], {i, br}];
   Print[s[[1]], " x* = ", InputForm[N[xs, 18]]]],
  {s, {{"B3", f3}, {"B4", f4}, {"B5", f5}, {"B7", f7}, {"B8", f8}, {"B9", f9}, {"B10", f10}}}];
(* B6: d(rho_M R_E^3)/dt = 0 <=> (H R_E - 1) - H R_E = 0 *)
Print["B6 (H R_E - 1) - H R_E = ", Simplify[(h r - 1) - h r]];
(* B4 exakt: u = 1/2, mit t = 1/v wird dv/Sqrt[v^4+v] zu dt/Sqrt[t^3+1]; Kurve y^2 = t^3+1. *)
dbl[{x_, y_}] := With[{m = 3 x^2/(2 y)}, With[{x3 = m^2 - 2 x}, {x3, -(y + m (x3 - x))}]];
Print["B4 Punkte: (2,3) auf Kurve ", 3^2 == 2^3 + 1, ", 2(2,3) = ", dbl[{2, 3}], ", 2(0,1) = ", dbl[{0, 1}]];
i1 = NIntegrate[1/Sqrt[v^4 + v], {v, 0, 1/2}, WorkingPrecision -> 50, PrecisionGoal -> 40, MaxRecursion -> 40];
i2 = NIntegrate[1/Sqrt[v^4 + v], {v, 1/2, Infinity}, WorkingPrecision -> 50, PrecisionGoal -> 40, MaxRecursion -> 40];
Print["B4 bei u=1/2: R_P/u = ", N[i1, 35], "  R_E/u = ", N[i2, 35], "  Differenz = ", N[i1 - i2, 5], "  x = ", 1/(1 + (1/2)^3)];
(* Teil D: acht Groessen bei x = beta^2. *)
beta = 0.549405640974529`30; x = beta^2; u = ((1 - x)/x)^(1/3);
hD = Sqrt[1 + u^-3]; tD = 2/3 ArcSinh[u^(3/2)];
reD = u NIntegrate[1/Sqrt[v^4 + v], {v, u, Infinity}, WorkingPrecision -> 30, MaxRecursion -> 30];
rpD = u NIntegrate[1/Sqrt[v^4 + v], {v, 0, u}, WorkingPrecision -> 30, MaxRecursion -> 30];
Print["beta^2 = ", N[x, 15]];
Do[Print[q[[1]], " = ", InputForm[N[q[[2]], 15]]], {q, {{"H t", hD tD}, {"H R_E", hD reD}, {"H R_P", hD rpD}, {"R_P/R_E", rpD/reD}, {"t/R_E", tD/reD}, {"x H^2 R_E^2", x hD^2 reD^2}, {"x H^2 R_P^2", x hD^2 rpD^2}, {"R_E^2", reD^2}}}];
