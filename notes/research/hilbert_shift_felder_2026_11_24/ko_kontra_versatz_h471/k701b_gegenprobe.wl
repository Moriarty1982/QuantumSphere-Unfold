(* k701b Gegenprobe zu H471 (Wolfram, exakt; ohne Sedenionen, die stehen in k505/k505b) *)
Print["A1 Kern-Moden und Kelvin-Partner in R^4:"];
w0 = x1 + I x2; r2 = x1^2 + x2^2 + x3^2 + x4^2; vars = {x1, x2, x3, x4};
Do[u = w0^k; kel = r2^(-(k + 1)) w0^k;
 Print["k=", k, " Lap=", Simplify[Total[D[u, {#, 2}] & /@ vars]], ",", Simplify[Total[D[kel, {#, 2}] & /@ vars]],
  " Euler=", Simplify[Total[# D[u, #] & /@ vars]/u], ",", Simplify[Total[# D[kel, #] & /@ vars]/kel]], {k, 1, 4}];
Print["A2 Kontraktion - (k+1)^2 + (1-w)^2 = ", Simplify[-(k + w) (-(k + 2 - w)) - (k + 1)^2 + (1 - w)^2]];
Print["A2 halber Abstand = ", Simplify[((k + w) + (k + 2 - w))/2]];
Print["A2 Casimir <=> w: ", Solve[(1 - w)^2 == 1, w]];
beta[s_] := Module[{x, g, sol}, sol = x /. FindRoot[Sum[2 x^(Sqrt[(kk + 1)^2 - s]/Sqrt[4 - s]), {kk, 1, 3000}] == 1, {x, 27/100}, WorkingPrecision -> 30];
  g = -Log[2, sol]; N[{sol, g, Sqrt[(g - 1)/(g + 1)]}, 10]];
Print["A3 (x,gamma,beta) w=0: ", beta[1], "  w=1: ", beta[0], "  w=3/2: ", beta[1/4]];
Print["A4 Howe-Casimir d=4,8,16 minus k(k+2)/4: ", Table[Simplify[((k + d/2)/2) ((k + d/2)/2 - 1) - k (k + 2)/4], {d, {4, 8, 16}}]];
Print["B Invarianz von a^2-b^2 unter Schub: ", Simplify[(a Cosh[p] + b Sinh[p])^2 - (a Sinh[p] + b Cosh[p])^2 - (a^2 - b^2)]];
Print["C K(p) = 1/(3p): glatt ", 1/(3*1/2), "  Casimir ", N[1/(3*2^(1 - 1.8646998)), 8]];
Print["C K = 2/3 - Nn/(3 a^2) mit Nn = a^2-b^2, R=b^2/a^2: ", Simplify[(1 + b^2/a^2)/3 - (2/3 - (a^2 - b^2)/(3 a^2))]];
mnu = {0.379, 8.81, 50.11}; Print["K_nu = ", Total[mnu]/Total[Sqrt[mnu]]^2];
