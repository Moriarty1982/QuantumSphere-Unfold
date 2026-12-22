(* H623 (k897b): Wolfram-Gegenprobe zu k897 *)
bsym = 549405640974529/10^15; phi = 395773407/10^10; sphi = 78/10^8;
phi1 = 3 ArcCos[1 - 1/Sqrt[2]] - Pi;
rest = 3 phi - (Pi/4 - phi1); R0 = phi1 - 2/3;
R = (bsym - 1/2)/rest; eps = Abs[R/4 - 1];
Print["phi1 = ", N[phi1, 20]];
Print["Rest = ", N[rest, 15], "  R0 = ", N[R0, 20]];
Print["R = ", N[R, 12], "  eps = ", N[eps, 8]];
Print["a1 Abstand/sigma = ", N[Abs[(bsym - 1/2) - 4 rest]/(12 sphi), 6]];
Print["beta4 = ", N[1/2 + 4 rest, 15], "  beta4(R0) = ", N[1/2 + 4 R0, 15]];
meas[S_, e_] := Module[{iv = Sort[{Max[1, # (1 - e)], Min[12, # (1 + e)]} & /@ S]},
  Total[Log[#[[2]]/#[[1]]] & /@ (Interval @@ iv)[[All]]]/Log[12]];
S1 = Union[Flatten[Table[p/q, {q, 1, 4}, {p, q, 12 q}]]]; S2 = Range[12];
e = N[eps, 20];
p1a = meas[S1, e]; p1b = meas[S2, e];
Print["|S1| = ", Length[S1], "  p1(N1) = ", N[p1a, 6], "  p_global = ", N[1 - (1 - p1a)^5, 6]];
Print["|S2| = ", Length[S2], "  p1(N2) = ", N[p1b, 6], "  p_global = ", N[1 - (1 - p1b)^5, 6]];
