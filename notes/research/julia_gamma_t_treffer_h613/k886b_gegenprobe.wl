(* H613 k886b: Gegenprobe gamma_T-Treffer, Wolfram Language *)
cyc[g_?NumericQ] := Module[{c = -1 + I g, F, z, sol, z0, orb},
  F[w_] := 1/Conjugate[w^2 + c];
  z = Nest[F, N[1/10 + I/10, 50], 400];
  sol = FindRoot[{Re[F[F[F[x + I y]]] - (x + I y)] == 0, Im[F[F[F[x + I y]]] - (x + I y)] == 0},
     {{x, Re[z]}, {y, Im[z]}}, WorkingPrecision -> 45];
  z0 = (x + I y) /. sol; orb = NestList[F, z0, 2];
  Times @@ (2 Abs[#]/Abs[#^2 + c]^2 & /@ orb)];
gT = Log[2]/(Pi Sqrt[3]);
muT = cyc[N[gT, 45]];
Print["gamma_T = ", N[gT, 30]];
Print["|mu(gamma_T)| = ", N[muT, 30]];
Print["|mu|^(1/3) - 1/4 = ", N[muT^(1/3) - 1/4, 12]];
gs = g /. FindRoot[cyc[g] == 1/64, {g, N[gT, 45]}, WorkingPrecision -> 40];
Print["gamma* = ", N[gs, 30]];
Print["gamma* - gamma_T = ", N[gs - gT, 12]];
