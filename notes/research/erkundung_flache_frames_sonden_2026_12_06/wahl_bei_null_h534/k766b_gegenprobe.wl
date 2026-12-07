(* H534 Gegenprobe: erster Treffer Saat 534, Regel R*: an jeder Nullstelle von J das k (1..15) mit größtem J nach W_k.
   Python: Wahlen {9, 9, 6, 9, 1, 15, 7, 10}, Taktzeiten {2.418211, 4.072532, 4.69531, 4.819903, 5.13938, 5.759241, 6.106739, 6.934004}, J(8) = 0.02416671 *)
S = {{0, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, -1, -1, -1, 1}, {1, -1, 0, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1}, {1, -1, 1, 0, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1}, {1, 1, 1, -1, 0, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1, -1}, {1, 1, -1, 1, 1, 0, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1}, {1, 1, 1, 1, -1, 1, 0, -1, -1, -1, -1, -1, 1, -1, 1, 1}, {1, -1, -1, 1, -1, -1, 1, 0, -1, 1, 1, -1, 1, 1, -1, 1}, {1, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1}, {1, 1, -1, -1, 1, 1, 1, -1, -1, 0, 1, 1, -1, -1, -1, 1}, {1, -1, -1, 1, 1, -1, 1, -1, 1, -1, 0, 1, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 0, -1, 1, 1, 1}, {1, 1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 0, 1, -1, -1}, {1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, 0, 1, -1}, {1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1}, {1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0}}; tau = {0, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1};
idx = {0, 9, 2, 4, 3, 6, 5, 7, 8, 1, 10, 12, 11, 14, 13, 15} + 1;
Wk[k_] := Module[{W = IdentityMatrix[16], i0 = idx[[1]], ik = idx[[k + 1]]}, W[[i0, i0]] = 0; W[[ik, ik]] = 0; W[[ik, i0]] = 1; W[[i0, ik]] = -1; W];
u0 = ConstantArray[0. + 0. I, {16, 2}]; u0[[3, 1]] = 1.; u0[[2, 2]] = 0.9938195954629266; u0[[9, 2]] = -0.06151482223631915 - 0.09240421158766976 I;
Cm = DiagonalMatrix[tau]/4; M0 = N[I S/Sqrt[15]];
Jof[u_] := Re[Tr[ConjugateTranspose[u].Cm.u]];
seg[u_, a_] := Module[{v0 = Flatten[Transpose[u]], A = KroneckerProduct[IdentityMatrix[2], M0], Cb = KroneckerProduct[IdentityMatrix[2], Cm], tau2 = Join[tau, tau], res, te},
  te = {}; res = NDSolveValue[{y'[x] == -I (A + Cb/x^3).y[x], y[a] == v0,
     WhenEvent[Total[tau2/4 Abs[y[x]]^2] < 0, AppendTo[te, x]; "StopIntegration"]}, y, {x, a, 8}, AccuracyGoal -> 11, PrecisionGoal -> 11, MaxSteps -> 10^7];
  {res, te}];
Print["W_k orthogonal, W_k^4 = 1 (k = 1..15): ", And @@ Table[Wk[k].Transpose[Wk[k]] == IdentityMatrix[16] && MatrixPower[Wk[k], 4] == IdentityMatrix[16], {k, 15}]];
tt = 0.5; u = u0; kicks = {}; ch = {}; tz = None; it = 0;
While[tz === None && tt < 8 && it < 40, it++;
  {f, te} = seg[u, tt];
  If[te === {}, u = Transpose[Partition[f[8.], 16]]; tt = 8,
    tt = First[te]; u = Transpose[Partition[f[tt], 16]];
    k = First[Ordering[Table[{-Jof[Wk[q].u], q}, {q, 15}], 1]]; u = Wk[k].u; AppendTo[kicks, tt]; AppendTo[ch, k];
    If[Jof[u] <= 10^-12, tz = tt]]];
Print["Wahlen: ", ch, "; Taktzeiten: ", NumberForm[kicks, 7], "; t0 = ", If[tz === None, 8, tz], "; J(8) = ", NumberForm[Jof[u], 8]];
