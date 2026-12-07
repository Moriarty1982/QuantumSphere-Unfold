(* H529 Gegenprobe: W_11 exakt (Ordnung, Quadrat = H_S) und ein Treffer (Ziehung 30, k = 11, Δ = π/2) numerisch mit Sprüngen *)
d = Import[FileNameJoin[{DirectoryName[$InputFileName], "k761_daten.json"}], "RawJSON"];
S = d["S"]; tau = d["tau"]; W = d["W11"]; u0 = d["u0re"] + I d["u0im"];
Cm = DiagonalMatrix[tau]/4; M0 = N[I S/Sqrt[15]];
Print["(S/Sqrt[15])^2 == -1: ", Simplify[(S/Sqrt[15]).(S/Sqrt[15]) == -IdentityMatrix[16]]];
Print["W orthogonal: ", W.Transpose[W] == IdentityMatrix[16], "; W^2 Diagonale: ", Diagonal[W.W], "; W^4 == 1: ", MatrixPower[W, 4] == IdentityMatrix[16]];
Print["W e0 (Sonde 1) -> Sonde ", Position[W[[All, 1]], 1]];
Jof[u_] := Re[Tr[ConjugateTranspose[u].Cm.u]];
seg[u_, a_, b_] := NDSolveValue[{U'[x] == -I (M0 + Cm/x^3).U[x], U[a] == u}, U, {x, a, b}, AccuracyGoal -> 10, PrecisionGoal -> 10, MaxSteps -> 1000000];
Delta = N[Pi/2]; tt = 0.5; u = N[u0]; tz = None;
While[tt < 8 && tz === None,
  t1 = Min[tt + Delta, 8.]; Uf = seg[u, tt, t1];
  ts = Range[tt, t1, 0.001];
  pos = FirstPosition[Jof[Uf[#]] & /@ ts, y_ /; y <= 0];
  If[pos =!= Missing["NotFound"],
    tz = s /. FindRoot[Jof[Uf[s]] == 0, {s, ts[[First[pos]]] - 0.001, ts[[First[pos]]]}],
    u = Uf[t1]; tt = t1; If[tt < 8, u = W.u; If[Jof[u] <= 0, tz = tt]]]];
Print["J(1/2) = ", Jof[N[u0]], "; t0 (k = 11, Delta = Pi/2) = ", NumberForm[tz, 8], "  (Python 2.893371)"];
