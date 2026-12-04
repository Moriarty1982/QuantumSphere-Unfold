(* k641b (H413): unabhaengige Wolfram-Gegenprobe zu k641_test_h413.py. Kein wolframscript lokal; Lauf ueber den Wolfram-Language-Evaluator (Cloud-Kern, zustandslos). *)
Print["H413 k641b Gegenprobe (Wolfram)"];
r[d_, k_] := 1 + Sqrt[2] Cos[d + 2 Pi k/3];
b2c[d_] := Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2;
Print["A1 b2c - Cos[d]Cos[d+Pi/3] = ", FullSimplify[b2c[d] - Cos[d] Cos[d + Pi/3]]];
Print["A1 Wurzeln bei Pi/6 exakt: ", Table[FullSimplify[r[Pi/6, k]], {k, 0, 2}], "; b2c[Pi/6] = ", FullSimplify[b2c[Pi/6]]];
Print["A1 Nullstellen von b2c in [0,Pi/3]: ", Solve[b2c[d] == 0 && 0 <= d <= Pi/3, d]];
Print["A1 b2c Pi/6 -+ x (x=0.0395773407): ", N[b2c[Pi/6 - 0.0395773407], 10], " ", N[b2c[Pi/6 + 0.0395773407], 10]];
(* A2 Symmetrien, N vor Sort *)
sp[d_] := Sort[N[Table[r[d, k], {k, 0, 2}], 20]];
tests = Table[With[{d = RandomReal[{0, 6}, WorkingPrecision -> 30]}, {Max[Abs[sp[d] - sp[-d]]] < 10^-15, Max[Abs[sp[d] - sp[d + 2 Pi/3]]] < 10^-15, Max[Abs[Sort[2 - sp[d]] - sp[d + Pi/3]]] < 10^-15}], {20}];
Print["A2 d->-d, d->d+2Pi/3 erhalten Spektrum; d->d+Pi/3 gibt r->2-r: ", And @@@ Transpose[tests]];
Print["A2 Spiegelung um Baum Pi/6: Spektrum gleich? ", Max[Abs[sp[Pi/6 - 0.0395773407] - sp[Pi/6 + 0.0395773407]]] < 10^-10, "; um Pi/12: ", Max[Abs[sp[Pi/12 - 0.0395773407] - sp[Pi/12 + 0.0395773407]]] < 10^-10];
Print["A3 Versatz unter eps: o' = eps o: ", Simplify[(-(Pi/6 - x) + 2 Pi k/3) - (-(Pi/6) + 2 Pi k/3)], " ; Z2 Re: ", Simplify[(Pi/3 - (Pi/6 - x)) - Pi/6], " ; Z2 Im: ", Simplify[(Pi/3 - (Pi/12 - x)) - Pi/12]];
(* reelle Loesung *)
x0 = 0.0395773407`30;
lam = SortBy[N[Table[r[Pi/6 - x0, k], {k, 0, 2}], 30], Abs];
a = Total[lam]/3; c = lam[[1]] - a; bb2 = ((lam[[2]] - lam[[3]])^2 - c^2)/8;
Nh = {{a, Sqrt[bb2], c}, {Sqrt[bb2], a, -Sqrt[bb2]}, {c, -Sqrt[bb2], a}};
Print["K2 reelle Loesung: Eigenwerte ", Sort[Eigenvalues[Nh], Abs[#1] < Abs[#2] &] // N[#, 10] &, " ; b2 = ", N[bb2, 10], " ; b2 geschlossen ", N[b2c[Pi/6 - x0], 10]];
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
w3 = Exp[2 Pi I/3];
Ue = Transpose[{First@NullSpace[T - IdentityMatrix[3]], First@NullSpace[T - w3 IdentityMatrix[3]], First@NullSpace[T - Conjugate[w3] IdentityMatrix[3]]}];
Ue = Transpose[Normalize /@ Transpose[Ue]];
obs[W_] := Module[{V = ConjugateTranspose[Ue].W, P, s13, s12, s23},
  P = Abs[V]^2; s13 = P[[1, 3]]; s12 = P[[1, 2]]/(1 - s13); s23 = P[[2, 3]]/(1 - s13); {N[s13, 8], N[s12, 8], N[s23, 8]}];
ev = Eigensystem[N[Nh, 30]]; ord = Ordering[Abs[ev[[1]]]];
Wr = Transpose[Normalize /@ ev[[2, ord]]];
Print["K2 reelle Loesung (s13, s12, s23): ", obs[Wr], " ; geschlossen s13 = Sin[phi]^2/3 mit tan 2phi = ", N[Sqrt[3 Tan[Pi/6 - x0 + 2 Pi/3]^2 - 1], 8]];
(* Familie: m = W diag(|r|) W^T, A-Invarianz exakt *)
A = {{0, 0, -1}, {0, 1, 0}, {-1, 0, 0}};
wv = {1, 0, 1}/Sqrt[2]; uv = {1, 0, -1}/Sqrt[2]; vv = {0, 1, 0};
ab = Abs[lam];
fam[th_, eta_, p0_, p1_, p2_] := Module[{W2 = {{Cos[th], Sin[th] Exp[I eta]}, {-Sin[th] Exp[-I eta], Cos[th]}}, W, M},
  W = Transpose[{wv Exp[I p0], (uv W2[[1, 1]] + vv W2[[2, 1]]) Exp[I p1], (uv W2[[1, 2]] + vv W2[[2, 2]]) Exp[I p2]}];
  {W, W.DiagonalMatrix[ab].Transpose[W]}];
{Wt, Mt} = fam[0.7, 0.9, 0.3, 1.1, -0.4];
Print["K2 Familie: M symmetrisch ", Chop[Mt - Transpose[Mt], 10^-12] === ConstantArray[0, {3, 3}], ", A-invariant ", Chop[Transpose[A].Mt.A - Mt, 10^-12] === ConstantArray[0, {3, 3}], ", Singulaerwerte ", N[SingularValueList[Mt], 8], " gegen ", N[Sort[ab], 8]];
Print["K2 Beobachtung (s13,s12,s23) fuer 5 Parameterpunkte der Familie (ohne |f|=|d|): ", Table[obs[fam[th, eta, 0, 0, 0][[1]]], {th, {0.2, 0.7}}, {eta, {0, 0.9, 2.0}}]];
fd[th_, eta_, p0_, p1_, p2_] := Module[{M = fam[th, eta, p0, p1, p2][[2]]}, Abs[M[[1, 1]]]^2 - Abs[M[[2, 2]]]^2];
sampleSol = Table[Module[{th = tt, eta = ee, sol, W},
   sol = Quiet@Check[FindRoot[fd[th, eta, 0.3, p, -0.4], {p, 1.0}], $Failed];
   If[sol === $Failed, Nothing, W = fam[th, eta, 0.3, p /. sol, -0.4][[1]]; {th, eta, Abs[fd[th, eta, 0.3, p /. sol, -0.4]] < 10^-9, obs[W]}]], {tt, {0.3, 0.8, 1.2}}, {ee, {0, 1.0, 2.2}}];
Print["K2 Punkte mit |f|=|d| (th, eta, erfuellt, {s13,s12,s23}): "]; Scan[Print, Flatten[sampleSol, 1]];
(* K3 *)
V[d_] := Cos[2 (d + Pi/3)];
Print["K3 V' / Cos[d+Pi/3] = ", FullSimplify[D[V[d], d]/Cos[d + Pi/3]], " ; b2c / Cos[d+Pi/3] = ", FullSimplify[b2c[d]/Cos[d + Pi/3]], " ; V - (2Cos[d+Pi/3]^2-1) = ", FullSimplify[V[d] - (2 Cos[d + Pi/3]^2 - 1)]];
Print["K3 Stationaritaet V' = 0 auf [0,Pi/3]: ", Solve[D[V[d], d] == 0 && 0 <= d <= Pi/3, d], "; b2=0: ", Solve[b2c[d] == 0 && 0 <= d <= Pi/3, d]];
q = -0.0852;
eRe[ph_] := -1 + q Abs[Sin[3 ph]];
Print["K3 e_Re(phi) LO: Minimum auf [0,Pi/3] bei ", NMinimize[{eRe[ph], 0 <= ph <= Pi/3}, ph, Method -> "DifferentialEvolution"], " ; Pi/6 = ", N[Pi/6], " ; e_Re(0) = ", eRe[0], " ; b2 bei delta=Pi/6-Pi/6=0: ", b2c[0], " ; b2 bei phi=0 (delta=Pi/6): ", FullSimplify[b2c[Pi/6]]];
Print["K3 K-Abhaengigkeit: b2 = -(a^2/2) o_p o_q, Nullstelle r=1 <=> Cos[d+2Pi k/3]=0, K-frei: ", Solve[Cos[d + 4 Pi/3] == 0 && 0 <= d <= Pi/3, d]];
