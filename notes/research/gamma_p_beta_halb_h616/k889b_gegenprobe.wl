(* H616 k889b: Gegenprobe gamma-Werte und Abstaende r0, r1 *)
a[n_] := Sqrt[n/2 (n/2 + 1)]; rr[n_] := 2^(-a[n]/a[1]);
fM[x_?NumericQ] := Sum[2 rr[n]^x, {n, 1, 400}] - 1; fP[x_?NumericQ] := Sum[(n + 1) rr[n]^x, {n, 1, 400}] - 1;
dm = x /. FindRoot[fM[x], {x, 2}, WorkingPrecision -> 40]; dp = x /. FindRoot[fP[x], {x, 2}, WorkingPrecision -> 40];
gT = Log[2]/(Pi Sqrt[3]); b = Sqrt[(dm - 1)/(dm + 1)];
Print[{N[gT, 25], N[dm gT, 25], N[dp gT, 25], N[b, 25], N[Abs[2 dp gT/b - 1], 15], N[Abs[2 dm/(Sqrt[3] dp) - 1], 15]}];
