(* H515 Gegenprobe (Wolfram Language). S(-1): Originalmatrix aus linken Kanten mit gedrehtem Eintrag e0-e8 (Indizes 1 und 9). *)
Sm = {{0, -1, -1, -1, -1, -1, -1, -1, 1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, -1, -1, -1, 1}, {1, -1, 0, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1}, {1, -1, 1, 0, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1}, {1, 1, 1, -1, 0, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1, -1}, {1, 1, -1, 1, 1, 0, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1}, {1, 1, 1, 1, -1, 1, 0, -1, -1, -1, -1, -1, 1, -1, 1, 1}, {1, -1, -1, 1, -1, -1, 1, 0, -1, 1, 1, -1, 1, 1, -1, 1}, {-1, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1}, {1, 1, -1, -1, 1, 1, 1, -1, -1, 0, 1, 1, -1, -1, -1, 1}, {1, -1, -1, 1, 1, -1, 1, -1, 1, -1, 0, 1, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 0, -1, 1, 1, 1}, {1, 1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 0, 1, -1, -1}, {1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, 0, 1, -1}, {1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1}, {1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0}};
tau = {0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
P = Permute[IdentityMatrix[16], Cycles[{{1,9}}]];
S1 = Sm; S1[[1,9]] = -1; S1[[9,1]] = 1;            (* Original, lambda = 1 *)
Print["Original Vierteldrehung: ", (S1/Sqrt[15]).(S1/Sqrt[15]) == -IdentityMatrix[16]];
TS = S1; Do[If[j != 1 && j != 9, TS[[1,j]] = S1[[9,j]]; TS[[9,j]] = S1[[1,j]]; TS[[j,1]] = -TS[[1,j]]; TS[[j,9]] = -TS[[9,j]]], {j,16}];
Print["P.S(-1).P == T_S (H514): ", P.Sm.P == TS];
Print["P.diag(tau).P == diag(tau): ", P.DiagonalMatrix[tau].P == DiagonalMatrix[tau]];
(* Gleiche Muster (beide tau): Tausch e0<->e8 dreht lambda *)
Stau[l_] := Module[{A = S1}, Do[If[j != 1 && j != 9, A[[1,j]] = S1[[9,j]]; A[[j,1]] = -S1[[9,j]]], {j,16}]; A[[1,9]] = -l; A[[9,1]] = l; A];
Print["gleiche Muster: P.S(l).P == S(-l): ", Simplify[P.Stau[l].P == Stau[-l]]];
(* Treffer 108 fuer lambda = -1, Kern e0: A = Index 3, B = Index 2, K = Index 1 (C ist geschuetzt, daher cC) *)
th = 0.017387262749714746; ph = 4.588584142130928;
mM = N[I Sm/Sqrt[15]]; cC = N[DiagonalMatrix[tau]/4];
u0 = ConstantArray[0., {16,2}]; u0[[3,1]] = 1.; u0[[2,2]] = Cos[th]; u0[[1,2]] = Exp[I ph] Sin[th];
sol = First@NDSolve[{I w'[s] == (mM + cC/s^3).w[s], w[1/2] == u0}, w, {s, 1/2, 8}, MaxSteps -> 10^6, PrecisionGoal -> 10, AccuracyGoal -> 12];
jj[x_?NumericQ] := Re[Tr[ConjugateTranspose[w[x]].cC.w[x]] /. sol];
Print["J(1/2) = ", jj[1/2]];
Print["t0 = ", s /. FindRoot[jj[s] == 0, {s, 3.6, 3.4, 3.9}]];
Print["Gram(8) - 1 = ", Norm[(ConjugateTranspose[w[8]].w[8] /. sol) - IdentityMatrix[2]]];
