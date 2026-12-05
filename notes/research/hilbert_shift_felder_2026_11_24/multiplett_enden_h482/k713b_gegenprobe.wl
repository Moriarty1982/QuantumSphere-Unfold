(* k713b Gegenprobe H482, Wolfram Language (WolframLanguageEvaluator, zustandslos). Vier Stuecke, getrennt ausgefuehrt
   (Stueck 1: K1, K2(a) mit Konvention Det[m - x], K2(c); Stueck 2: K2(a) mit Det[lam 1 - M] und K6; Stueck 3: F_p-Werte; Stueck 4: Fixpunkte).
   Stuecke ohne Erfolg (Zeitueberschreitung 60 s bzw. Syntaxfehler) sind nicht enthalten; dieselben Rechnungen wurden mit kmax = 300 bzw. mit
   0^0-Ausdruck vorab versucht und liefen in die Zeitgrenze (siehe Bericht). out = wörtliche Ausgaben, siehe k713b_out.txt. *)

(* ===== Stueck 1 ===== *)
rep[k_, u_] := Table[Module[{m = x0^(k - i) xe^i, ux = u . {x0, xe}}, Coefficient[Expand[-(D[m, x0] ux[[1]] + D[m, xe] ux[[2]])], #] & /@ Table[x0^(k - r) xe^r, {r, 0, k}]], {i, 0, k}] // Transpose;
mI = {{0, -1}, {1, 0}}; mJ = {{1, 0}, {0, -1}}; mK = {{0, 1}, {1, 0}};
fall = {"J+I" -> mJ + mI, "J-I" -> mJ - mI, "K+I" -> mK + mI, "K-I" -> mK - mI, "J" -> mJ, "K" -> mK, "I" -> mI, "N+" -> mK + I mJ, "N-" -> mK - I mJ};
Print["u^2 allg: ", MatrixForm[Simplify[(a mI + b mJ + c mK) . (a mI + b mJ + c mK)]]];
Print["N+^2=", (mK + I mJ) . (mK + I mJ), " N-^2=", (mK - I mJ) . (mK - I mJ)];
Do[Print[nm[[1]], " k=", k, " dim=", Length[NullSpace[rep[k, nm[[2]]]]], " Basis: ", Factor[(Table[x0^(k - i) xe^i, {i, 0, k}] . #) & /@ NullSpace[rep[k, nm[[2]]]], Extension -> I]], {nm, fall}, {k, 1, 6}];
Do[Print["k=", k, " CharPoly: ", Factor[CharacteristicPolynomial[rep[k, a mI + b mJ + c mK], lam] /. c -> Sqrt[s + a^2 - b^2]], " ; Differenz zu Prod: ", Simplify[Expand[(CharacteristicPolynomial[rep[k, a mI + b mJ + c mK], lam] /. c -> Sqrt[s + a^2 - b^2]) - Product[lam - (k - 2 mm) Sqrt[s], {mm, 0, k}]]]], {k, 1, 4}];
Do[Print[nm[[1]], " k=", k, " (Laplace, Wellen) pro Kernvektor: ", ((Expand[D[#, {x0, 2}] + D[#, {xe, 2}]] === 0) & /@ ((Table[x0^(k - i) xe^i, {i, 0, k}] . #) & /@ NullSpace[rep[k, nm[[2]]]])), ((Expand[D[#, {x0, 2}] - D[#, {xe, 2}]] === 0) & /@ ((Table[x0^(k - i) xe^i, {i, 0, k}] . #) & /@ NullSpace[rep[k, nm[[2]]]]))], {nm, fall}, {k, 1, 4}];

(* ===== Stueck 2 ===== *)
rep[k_, u_] := Table[Module[{m = x0^(k - i) xe^i, ux = u . {x0, xe}}, Coefficient[Expand[-(D[m, x0] ux[[1]] + D[m, xe] ux[[2]])], #] & /@ Table[x0^(k - r) xe^r, {r, 0, k}]], {i, 0, k}] // Transpose;
mI = {{0, -1}, {1, 0}}; mJ = {{1, 0}, {0, -1}}; mK = {{0, 1}, {1, 0}};
Do[Print["k=", k, " Det[lam 1 - rho] - Prod = ", Simplify[Expand[(Det[lam IdentityMatrix[k + 1] - rep[k, a mI + b mJ + c mK]] /. c -> Sqrt[s + a^2 - b^2]) - Product[lam - (k - 2 mm) Sqrt[s], {mm, 0, k}]]]], {k, 1, 4}];
kmax = 120;
fx[k_] := Sqrt[k (k + 2)]/Sqrt[3];
zaehlBeta[Nf_] := Module[{x, sol},
  sol = x /. FindRoot[Sum[Nf[k] x^fx[k], {k, 1, kmax}] == 1, {x, 0.25, 0.2, 0.3}, WorkingPrecision -> 30, MaxIterations -> 100];
  With[{g = -Log[2, sol]}, Sqrt[(g - 1)/(g + 1)]]];
Print["K6 (kmax=120): N=2: beta = ", N[zaehlBeta[2 &], 12], "; N=k+1: beta = ", N[zaehlBeta[(# + 1) &], 12]];

(* ===== Stueck 3 (Stueck 4 beginnt mit denselben drei Definitionen) ===== *)
kmax = 120;
nb[k_, bt_, p_] := Module[{t = (1 - bt^2)^p}, Sum[If[m2 == k || m2 == -k, 1, t^((k - Abs[m2])/2)], {m2, -k, k, 2}]];
fx[k_] := Sqrt[k (k + 2)]/Sqrt[3];
Fp[bt_, p_] := Module[{x, sol, g, nl = Table[nb[k, SetPrecision[bt, 30], p], {k, 1, kmax}]},
  sol = x /. FindRoot[Sum[nl[[k]] N[x, 30]^fx[k], {k, 1, kmax}] == 1, {x, 0.25, 0.2, 0.3}, WorkingPrecision -> 30, MaxIterations -> 80];
  g = -Log[2, sol]; Sqrt[(g - 1)/(g + 1)]];
Do[Print["F_", p, "(0)=", N[Fp[0, p], 10], " F_", p, "(1)=", N[Fp[1, p], 10], " F_", p, "(0.5494056)=", N[Fp[5494056/10^7, p], 10]], {p, 1, 2}];

(* ===== Stueck 4 ===== *)
Do[Module[{bs},
  bs = bt /. FindRoot[Fp[bt, p] == bt, {bt, 0.55, 0.6}, WorkingPrecision -> 30, AccuracyGoal -> 14, PrecisionGoal -> 14, MaxIterations -> 60];
  Print["p=", p, ": Fixpunkt beta* = ", N[bs, 14], "; F_p(beta*) = ", N[Fp[bs, p], 14], "; im Fenster [0.549074,0.549784]: ", 0.549074 <= bs <= 0.549784]], {p, 1, 2}];
