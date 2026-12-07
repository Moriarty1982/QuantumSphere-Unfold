(* Exakte Gegenprobe der Holonomie-Befunde von tools/framematrix (07.12.2026), Wolfram Language.
   Höhenlinie t (r70, H285): R 0, M b, T 1/b, P 1; b = beta_sym als Symbol, 0 < b < 1.
   Schub S: t -> (t + b)/(1 + b t); Dualitätsdrehung d[tau]: t -> (t + tau)/(1 - tau t); J_B: t -> 1/t. *)
S = {{1, b}, {b, 1}}/Sqrt[1 - b^2];
d[tau_] := {{1, tau}, {-tau, 1}}/Sqrt[1 + tau^2];
DRT = d[1/b]; DMT = d[(1 - b^2)/(2 b)]; JB = {{0, 1}, {1, 0}};
mult[P_] := Module[{L = Inverse[P] . DRT}, Simplify[Det[L]/L[[2, 2]]^2, 0 < b < 1]];
g = (1 + b^2)/(1 - b^2);
Print["S.D_MT: ", mult[DMT . S], "  minus gammaL: ", Simplify[mult[DMT . S] - g, 0 < b < 1]];
Print["S.J_B: ", mult[JB . S], "  plus gammaL: ", Simplify[mult[JB . S] + g, 0 < b < 1]];
L0 = Inverse[DMT] . JB;
Print["Schleife an M (D_MT^-1 J_B): ", Simplify[L0/Sqrt[Abs[Det[L0]]], 0 < b < 1],
  " Fixpunkt b? ", Simplify[(L0[[1, 1]] b + L0[[1, 2]])/(L0[[2, 1]] b + L0[[2, 2]]) - b, 0 < b < 1]]
