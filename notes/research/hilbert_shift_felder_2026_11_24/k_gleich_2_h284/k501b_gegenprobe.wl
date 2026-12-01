(* k501b: Gegenprobe zu H284 in eigener 2x2-Darstellung (j = sigma_z, k = sigma_x, i = {{0,1},{-1,0}}).
   Aufruf: wolframscript -file k501b_gegenprobe.wl  (keine Argumente). Ausgabe: k501b_out.txt
   Gelaufen am 29.11.2026 ueber den Wolfram-Language-Evaluator in vier Bloecken (W0-W2, W3 und W7 a = b, W4, W5-W9). *)
id = IdentityMatrix[2]; jj = {{1, 0}, {0, -1}}; ii = {{0, 1}, {-1, 0}}; kk = jj . ii;
Print["W0 Algebra: j^2 = ", jj . jj == id, ", i^2 = -1: ", ii . ii == -id, ", k = j i, k^2 = 1: ", kk . kk == id,
  ", i k + k i = 0: ", ii . kk + kk . ii == 0 id];
p0 = Log[3]/2;

(* A1 *)
Print["W1 A1: K fuer K p0 = Pi/2, Pi, 2 Pi: ", N[{Pi/2, Pi, 2 Pi}/p0, 8], "; Kettenbruch ln(3)/Pi: ", ContinuedFraction[Log[3]/Pi, 8]];
les[q2_, p_] := If[q2 > 0, Tanh[Sqrt[q2] p]/Sqrt[q2], Tan[Sqrt[-q2] p]/Sqrt[-q2]];
Print["       Lesarten bei p0: ", N[les[1 - #^2/4, p0] & /@ ({Pi/2, Pi, 2 Pi}/p0), 6]];

(* M1 und A2: exakte Loesung im Laborsystem, Monodromie *)
ueff = m jj + (K/2) ii;
psi[s_] := MatrixExp[-K s ii/2] . MatrixExp[s ueff];
rest = FullSimplify[D[psi[s], s] - m (jj Cos[K s] + kk Sin[K s]) . psi[s], Assumptions -> {m > 0, K > 0, s > 0}];
Print["W2 Laborsystem: psi' - m (j cos Ks + k sin Ks) psi = ", rest];
Print["   u_eff^2 = ", FullSimplify[ueff . ueff], " (mal Einheit)"];
mono = Simplify[MatrixExp[-2 Pi ii/2] . MatrixExp[Pi (jj + ii)]];
Print["   Monodromie bei K = 2 m (m = 1): ", mono, "; Eigenwerte ", Eigenvalues[mono], "; Jordan-Form: ", JordanDecomposition[mono][[2]]];
sp = FullSimplify[Tr[psi[2 Pi/K]] /. m -> 1, K > 2];
Print["   Spur der Monodromie fuer K > 2 (m = 1): ", sp, "; Grenzwert K -> 2: ", Limit[sp, K -> 2, Direction -> "FromAbove"],
  "; Werte bei K = 2.1, 3, 8, 100: ", N[sp /. K -> {21/10, 3, 8, 100}, 6]];

(* B *)
Print["W3 B: Det[u_eff] = ", Expand[Det[ueff]], "; Kern fuer K = 2 m: ", NullSpace[ueff /. K -> 2 m], "; Kern bei m = 1, K = 21/10: ", NullSpace[ueff /. {m -> 1, K -> 21/10}]];
fm = (id - kk)/2;
Print["   (j + i).(1 - k)/2 = ", (jj + ii) . fm, "; f-^2 = f-: ", fm . fm == fm];

(* C1 *)
lam[K_] := Sqrt[m^2 - K^2/4];
dl = D[lam[K], K];
Print["W4 C1: lambda'(K) = ", dl, "; bei K = 2 m - d, m = 1, d = 10^-2, 10^-4, 10^-6: ", N[dl /. m -> 1 /. K -> {2 - 10^-2, 2 - 10^-4, 2 - 10^-6}, 6]];
k2 = 4 m^2 - b^2/(16 a^2);
Print["   innerer stationaerer Punkt K^2 = 4 m^2 - b^2/(16 a^2): Ableitung von a K^2 + b lambda dort: ",
  Simplify[(2 a K + b dl) /. K -> Sqrt[k2], {a > 0, b > 0, m > 0, 8 a m > b}],
  "; E dort - E(2m) = ", Simplify[(a K^2 + b lam[K] /. K -> Sqrt[k2]) - 4 a m^2, {a > 0, b > 0, m > 0, 8 a m > b}], " (> 0: Maximum)"];
Print["   E(0) - E(2m) = b m - 4 a m^2: Minimum am Rand genau fuer b > 4 a m"];
Print["   Kontrolle b/a = 3.9, 4.1, 10 (m = 1), Minimum auf Gitter 0..6, Schritt 1/1000: ",
  Table[First[MinimalBy[Table[{kx, kx^2 + ba Sqrt[Max[1 - kx^2/4, 0]]}, {kx, 0, 6, 1/1000}], Last]][[1]], {ba, {39/10, 41/10, 10}}]];

(* C2: Rand der Stabilitaet fuer andere Wendeln, 2x2-Monodromie mit NDSolve *)
spur[K_?NumericQ, mj_, mk_, eps_] := Module[{sol, th},
  th[s_] := K s + eps Sin[K s];
  sol = NDSolveValue[{y'[s] == (mj Cos[th[s]] jj + mk Sin[th[s]] kk) . y[s], y[0] == id}, y, {s, 0, 2 Pi/K},
    PrecisionGoal -> 12, AccuracyGoal -> 12, MaxSteps -> 10^6];
  Tr[sol[2 Pi/K]]];
Print["W5 C2: Rand (Spur = -2) Kreis: ", K /. FindRoot[spur[K, 1, 1, 0] + 2 - 10^-9, {K, 1.9, 2.1}, Method -> "Brent"],
  "; elliptisch 1:1,1: ", K /. FindRoot[spur[K, 1, 1.1, 0] + 2, {K, 2.05, 2.2}, Method -> "Brent"],
  "; elliptisch 1:1,5: ", K /. FindRoot[spur[K, 1, 1.5, 0] + 2, {K, 2.3, 2.7}, Method -> "Brent"],
  "; Zusatzwelle 0,3: ", K /. FindRoot[spur[K, 1, 1, 0.3] + 2, {K, 1.85, 2.05}, Method -> "Brent"]];

(* C3 *)
lnn[K_, p_] := 1/2 Log[Abs[Cosh[Sqrt[1 - K^2/4 + 0. I] p]]^2 + (1 + K^2/4) Abs[Sinh[Sqrt[1 - K^2/4 + 0. I] p]/Sqrt[1 - K^2/4 + 0. I]]^2];
Print["W6 C3: |MatrixExp[p u].1| gegen geschlossene Form (K = 1.3, p = 0.8; K = 3.1, p = 2): ",
  {Log[Norm[Flatten[MatrixExp[0.8 (jj + 0.65 ii)]]]/Sqrt[2]] - lnn[1.3, 0.8], Log[Norm[Flatten[MatrixExp[2. (jj + 1.55 ii)]]]/Sqrt[2]] - lnn[3.1, 2.]}];
Print["   erste Rueckkehr K = 2 Sqrt[1 + (Pi/p)^2]: p0: ", N[2 Sqrt[1 + (Pi/p0)^2], 8], "; 10 Pi: ", N[2 Sqrt[1 + 1/100], 8], "; 100 Pi: ", N[2 Sqrt[1 + 1/10000], 8]];
Print["   argmin K^2 p + b ln|psi(p)| bei p = p0: b = 10: ",
  First[MinimalBy[Table[{kx, kx^2 N[p0] + 10 lnn[kx, N[p0]]}, {kx, 0.001, 14, 0.001}], Last]][[1]], "; b = 10^6: ",
  First[MinimalBy[Table[{kx, kx^2 N[p0] + 10^6 lnn[kx, N[p0]]}, {kx, 0.001, 14, 0.0005}], Last]][[1]]];

(* D *)
X = a ii + b jj;
gx[psi_] := -1/2 X . psi - psi . X;
Print["W7 D1: X^2 = ", FullSimplify[X . X], "; G_X 1 = ", gx[id] == -3/2 X, " (= -3/2 X); G_X X = ", FullSimplify[gx[X]], " (= -3/2 X^2)"];
Xn = a ii + a jj;
Print["   D1 (a = b): exp(-3/2 t X) = ", MatrixExp[-3/2 t Xn], "; minus (1 - 3/2 t X): ", Simplify[MatrixExp[-3/2 t Xn] - (id - 3/2 t Xn)]];
Print["   D4: (m j - g/2 i)^2 = ", FullSimplify[(m jj - g/2 ii) . (m jj - g/2 ii)], "; bei m = g = 1: Lesart ", N[les[3/4, p0], 6]];

(* E *)
Print["W8 E1: (a i + b k)^2 = ", FullSimplify[(a ii + b kk) . (a ii + b kk)]];
cr[n_] := {{0, -n[[3]], n[[2]]}, {n[[3]], 0, -n[[1]]}, {-n[[2]], n[[1]], 0}};
z3 = ConstantArray[0, {3, 3}]; i3 = IdentityMatrix[3];
dd = ArrayFlatten[{{z3, i3}, {-i3, z3}}];
nn[n_] := ArrayFlatten[{{z3, cr[n]}, {-cr[n], z3}}];
Print["   E2: [Dualitaetsdrehung, Schub laengs (n1, n2, n3)] = 0: ", Simplify[dd . nn[{n1, n2, n3}] - nn[{n1, n2, n3}] . dd] == ConstantArray[0, {6, 6}]];
f = FullSimplify[MatrixExp[s (dd + nn[{0, 0, 1}])] . {1, 0, 0, 1, 0, 0}];
ev = f[[1 ;; 3]]; bv = f[[4 ;; 6]]; uu = (ev . ev + bv . bv)/2;
Print["   b_C(s) = ", FullSimplify[ev . bv/uu], "; b_S(s) = ", FullSimplify[(ev . ev - bv . bv)/(2 uu)], "; Eigenwerte D + N: ", Eigenvalues[dd + nn[{0, 0, 1}]]];
gl = g /. FindRoot[NSum[2^(1 - g Sqrt[n (n + 2)/3]), {n, 1, Infinity}, WorkingPrecision -> 30] == 1, {g, 1.8647}, WorkingPrecision -> 25];
bs = Sqrt[(gl - 1)/(gl + 1)];
Print["   gamma_L = ", N[gl, 8], ", beta_sym = ", N[bs, 8], "; s* mit cos 2s / cosh 2s = 1/gamma_L: ",
  s /. FindRoot[Cos[2 s]/Cosh[2 s] == 1/gl, {s, 0.4}, WorkingPrecision -> 20], "; Fenster [0.549074; 0.549784]"];

(* Nachtraeglich: Stabilitaet als einseitige Schranke *)
Print["W9 nachtraeglich: Lesart bei K = 2, 2.0018, 2.00862: ", N[{p0, les[1 - 2.0018^2/4, p0], les[1 - 2.00862^2/4, p0]}, 7]];
