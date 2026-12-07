(* k760b (H528): Gegenprobe zu k760_auftauen.py in Wolfram Language *)
a[j_] := Sqrt[j (j + 1)];
z[x_, jm_] := Sum[2 Exp[-x a[k/2]], {k, 1, 2 jm}];
xM = x /. FindRoot[z[x, 1000] == 1, {x, 1.49}, WorkingPrecision -> 30];
xT = Log[4]/Sqrt[3]; gL = xM/xT;
Print["x_M = ", N[xM, 15], "  gamma_L = ", N[gL, 13], "  beta = ", N[Sqrt[(gL - 1)/(gL + 1)], 12]];
Do[r = If[jm == 1/2, 1, (x /. FindRoot[z[x, jm] == 1, {x, 1.4}, WorkingPrecision -> 30])/xT];
  Print["D1 j_max = ", N[jm], ": R = ", N[r, 14], "  1-R/gL = ", N[1 - r/gL, 4], "  sin2thW = ", N[1/(1 + r^2), 6]],
  {jm, {1/2, 1, 2, 5, 10, 11, 15}}];
cC = 1/(xM Sum[2 a[k/2] Exp[-xM a[k/2]], {k, 1, 1000}]);
Print["C = ", N[cC, 10], "  ln C = ", N[Log[cC], 9], "  lnC/s = ", N[Log[cC]/xM, 7]];
ClearAll[cnt]; av = Table[N[a[k/2], 40], {k, 1, 40}];
cnt[A_] := cnt[A] = If[A < 0, 0, 1 + Sum[If[av[[k]] <= A, 2 cnt[A - av[[k]]], 0], {k, 1, 40}]];
Do[nn = cnt[N[A0, 40]]; nT = 2^(Floor[A0/(Sqrt[3]/2)] + 1) - 1;
  Print["D2 exakt A = ", N[A0], ": N = ", nn, "  ln N = ", N[Log[nn], 8], "  N_T = ", nT, "  R = ", N[Log[nn]/Log[nT], 9]],
  {A0, {9/10, 3/2, 2, 3, 5, 8}}];
Do[xx = x /. FindRoot[Sum[2 Exp[-x a[k/2]] Exp[-(a[k/2] - Sqrt[3]/2)/tau], {k, 1, 600}] == 1, {x, 1.0}, WorkingPrecision -> 30];
  Print["D3 tau = ", N[tau], ": R = ", N[xx/xT, 10]], {tau, {1/10, 1, 20}}];
