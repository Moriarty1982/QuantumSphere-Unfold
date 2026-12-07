(* k755b (H523): Gegenprobe K1 und K2 symbolisch; ausgefuehrt ueber den Wolfram-MCP-Evaluator, 07.12.2026 *)
c = 3 Sqrt[3]/2;
rb[mu_] := 2/Sqrt[3] Cos[(ArcCos[-mu] + 4 Pi)/3]; rc[mu_] := 2/Sqrt[3] Cos[ArcCos[-mu]/3];
kap[mu_, r_] := Abs[2 (mu/(3 Sqrt[3]))/r^2 - 2 r];
T[mu_] := kap[mu, rb[mu]]/kap[mu, rc[mu]]; A[mu_] := (rc[mu]/rb[mu])^2;
gam[b_] := (1 + b)/(1 - b);
fp[f_, r_, b0_] := Module[{s = b /. FindRoot[r[f[b]] == gam[b], {b, b0}, WorkingPrecision -> 30]}, N[{Sqrt[s], f[s]}, 10]];
m1[b_] := c b; m2[b_] := c b Sqrt[1 - b]; m4[b_] := c b/(1 + b);
k1 = {fp[m1, T, 3/10], fp[m1, T[#]^4 &, 37/100], fp[m1, A, 36/100], fp[m2, T, 3/10], fp[m2, T[#]^4 &, 1/2], fp[m2, A, 48/100], fp[m4, T, 35/100], fp[m4, T[#]^4 &, 55/100], fp[m4, A, 52/100]};
exact2 = FullSimplify[T[1/Sqrt[2]]];
mp = MinimalPolynomial[RootReduce[Sqrt[3] r /. First[Solve[r^3 - r + 2 (3/4)/(3 Sqrt[3]) == 0, r]]], x];
q = {N[rb[3/4]/rc[3/4], 12], N[1/A[3/4], 12], N[rb[3/4]^2 + rc[3/4]^2, 12], N[T[3/4], 12]};
tbh[mu_] := kap[mu, rb[mu]]/(2 Pi Sqrt[1 - 3 (mu/(3 Sqrt[3]))^(2/3)]);
tcbh[mu_] := kap[mu, rc[mu]]/(2 Pi Sqrt[1 - 3 (mu/(3 Sqrt[3]))^(2/3)]);
ext = NMinimize[{tbh[mu], 1/100 < mu < 99/100}, mu, WorkingPrecision -> 20];
Print[{k1, exact2, mp, q, ext, D[1/A[mu], mu] /. mu -> 0.75, N[{tcbh[1/100], tcbh[3/4], tcbh[99/100]}, 8]}]
