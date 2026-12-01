(* k496b: unabhaengige Gegenprobe zu H279 in Wolfram Language (ausgefuehrt ueber den Wolfram-Kernel, 29.11.2026).
   Aufruf: wolframscript -file k496b_gegenprobe.wl > k496b_out.txt *)
x0 = Pi/12 - 2222220470731/10^13;
Print["W1 L2-Fixpunkt: ", Simplify[Solve[b == (1 - (1-b)/(1+b)) Cos[2 a] b + (1-b)/(1+b) && 0 < b < 1 && 0 < a < Pi/4, b, Reals]]];
Print["W1b b*=1/(1+2 Sin a) Rest: ", FullSimplify[With[{b = 1/(1 + 2 Sin[a])}, b - ((1 - (1-b)/(1+b)) Cos[2 a] b + (1-b)/(1+b))]]];
bs[a_] := 1/(1 + 2 Sin[a]);
Print["W2 R1 Fixpunkt alpha (0,pi/2): ", Reduce[Tan[a]^2 == (1 - bs[a])/(1 + bs[a]) && 0 < a < Pi/2, a]];
Print["W2 R2 Fixpunkt alpha (0,pi/2): ", Reduce[Cos[2 a] == bs[a] && 0 < a < Pi/2, a]];
bet[b_] := Sqrt[(1 - b)/(1 + b)];
xr[b_] := (1 - b)/(1 + b);
fV2[b_, s_] := (1 - xr[b]) Cos[2 (ArcTan[Sqrt[xr[b]]] + s x0)] b + xr[b];
fV4[b_, s_] := With[{t = ArcSin[Sqrt[xr[b]]] + s x0}, (1 - Sin[t]^2) Cos[2 ArcTan[Sqrt[xr[b]]]] b + Sin[t]^2];
fV1[b_] := (1 - xr[b]) Cos[2 ArcTan[Sqrt[xr[b]]]] b + xr[b] Cos[2 x0];
Do[{nm, f} = pair; r = b /. FindRoot[f[b] == b, {b, 0.5}, WorkingPrecision -> 30];
  Print["W3 ", nm, ": b* = ", N[r, 12], ", beta = ", N[bet[r], 10], ", beta/bsym-1 = ", N[bet[r]/0.5494056410 - 1, 6]],
 {pair, {{"V1", fV1}, {"V2+", fV2[#, 1] &}, {"V2-", fV2[#, -1] &}, {"V4+", fV4[#, 1] &}, {"V4-", fV4[#, -1] &}}}];
x1 = N[x0];
step3[{vx_, vz_}] := Module[{x = xr[vx], al, c, s, wx, wz, n = {Cos[2 x1], Sin[2 x1]}, pr},
   al = ArcTan[Sqrt[x]]; c = Cos[2 al]; s = Sin[2 al];
   {wx, wz} = {c vx + s vz, -s vx + c vz}; pr = {wx, wz}.n; (1 - x) pr n + {x, 0}];
r3 = Nest[step3, {0.3, 0.}, 3000]; r3b = Nest[step3, {0.9, 0.}, 3000];
Print["W3 V3: b* = ", NumberForm[r3[[1]], 12], " (Start 0,9: ", NumberForm[r3b[[1]], 12], "), beta = ", NumberForm[Sqrt[xr[r3[[1]]]], 10],
  ", beta/bsym-1 = ", Sqrt[xr[r3[[1]]]]/0.5494056410 - 1];
Print["W4 B1 w fuer x: ", N[Sqrt[2]/(Tan[3 x0] - 1), 10]];
Print["W4b phi*(w) Grenzen: w->0 ", Limit[ArcTan[1 + Sqrt[2]/w]/3, w -> 0, Direction -> "FromAbove"], ", w->Inf ", Limit[ArcTan[1 + Sqrt[2]/w]/3, w -> Infinity]];
v[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
Print["W5 C1 Ueberlapp: ", FullSimplify[(v[d1].v[d2])/6 - Cos[(d1 - d2)/2]^2]];
Print["W5b Norm^2 = 6: ", FullSimplify[v[d].v[d]]];
e[a_, b_, lam_] := -2 - Abs[Cos[Pi/4 - 3 a]] - Abs[Sin[3 b]] - lam Cos[2 (a - b)];
sol = FindMinimum[e[a, b, 355/10], {{a, 0.389}, {b, 0.396}}, WorkingPrecision -> 20];
Print["W6 C2 lambda=35,5: ", sol, " Mittel ", N[(a + b)/2 /. sol[[2]], 10], " Delta ", N[(b - a) /. sol[[2]], 6], " pi/8 = ", N[Pi/8, 10]];
sol2 = FindMinimum[e[a, b, 10], {{a, 0.38}, {b, 0.405}}, WorkingPrecision -> 20];
Print["W6b C2 lambda=10: Delta ", N[(b - a) /. sol2[[2]], 6], " Mittel ", N[(a + b)/2 /. sol2[[2]], 10]];
Print["W7 C1 Maximum von O1 bei b - a = ", Solve[(Pi/12 - a) - (Pi/6 - b) == 0, b]];
