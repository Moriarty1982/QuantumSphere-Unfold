(* k517b (H300): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k517b_gegenprobe.wl > k517b_out.txt
   Ausgefuehrt am 30.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
TT = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . TT);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
com[a_, b_] := p[a, b] - p[b, a];
fld[d_, tr_] := Table[uu[2 Pi k/3 - d, tr[[k + 1]]], {k, 0, 2}];
tN = {ee[1], ee[2], ee[4]};
(* lineare Abbildung als 16x16-Matrix M (Spalten = Bilder); Automorphismus: M.(ei ej) == (M ei)(M ej) *)
isAutM[M_] := And @@ Flatten[Table[Simplify[M . TT[[i, j]] - p[M[[All, i]], M[[All, j]]]] == ConstantArray[0, 16], {i, 16}, {j, 16}]];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
psi = rot[2 Pi/3];
pr["k517b (H300): Gegenprobe Wolfram, exakt"];
pr["A psi (Phase 2 Pi/3 auf den Richtungen, Kern fest) ist Automorphismus: ", isAutM[psi], "; psi^3 = 1: ", MatrixPower[psi, 3] == IdentityMatrix[16]];
pr["A Phase Pi/3 ist Automorphismus: ", isAutM[rot[Pi/3]], "; Phase Pi/2: ", isAutM[rot[Pi/2]], "; Phase Pi: ", isAutM[rot[Pi]]];
(* g in (N): bestimmt durch e1 -> e2 -> e4 -> e1 *)
img = Association[]; img[0] = ee[0]; img[1] = ee[2]; img[2] = ee[4]; img[4] = ee[1];
prod8[i_, j_] := Module[{v = p[ee[i], ee[j]], k}, k = First[Flatten[Position[v, _?(# != 0 &)]]]; {k - 1, v[[k]]}];
Do[Module[{r = prod8[pair[[1]], pair[[2]]]}, img[r[[1]]] = r[[2]] p[img[pair[[1]]], img[pair[[2]]]]], {pair, {{1, 2}, {1, 4}, {2, 4}}}];
Module[{r = prod8[1, 2], r2}, r2 = prod8[r[[1]], 4]; img[r2[[1]]] = r2[[2]] p[img[r[[1]]], img[4]]];
g8 = Transpose[Table[img[i][[;; 8]], {i, 0, 7}]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
pr["B g (N): Bilder von e1..e7: ", Table[Module[{v = g . ee[i], k}, k = First[Flatten[Position[v, _?(# != 0 &)]]]; v[[k]] "e"[k - 1]], {i, 1, 7}]];
pr["B g ist Automorphismus von S: ", isAutM[g], "; g^3 = 1: ", MatrixPower[g, 3] == IdentityMatrix[16], "; Eigenwerte auf Im O: ", Tally[Eigenvalues[g8[[2 ;;, 2 ;;]]]]];
tau = psi . g;
pr["B tau = psi g ist Automorphismus: ", isAutM[tau], "; tau^3 = 1: ", MatrixPower[tau, 3] == IdentityMatrix[16]];
U = fld[d, tN];
pr["B Bahn: tau U_0 - U_1 und tau^2 U_0 - U_2 (symbolisch in delta): ", Simplify[TrigReduce[{tau . U[[1]] - U[[2]], tau . tau . U[[1]] - U[[3]]}]] /. {0 ..} -> "0"];
(* C: Massen-Operator *)
cop[dd_] := Module[{A = rot[dd] . g}, IdentityMatrix[16] + (A + Transpose[A])/Sqrt[2]];
B6 = Transpose[Flatten[Table[{n, Join[ConstantArray[0, 8], n[[;; 8]]]}, {n, tN}], 1]];
M6 = Simplify[Transpose[B6] . cop[dd] . B6];
pr["C Spann der drei Richtungen invariant: ", Simplify[cop[dd] . B6 - B6 . M6] == ConstantArray[0, {16, 6}]];
pr["C charakteristisches Polynom auf dem Spann minus Produkt (x - 1 - Sqrt[2] Cos[dd + 2 Pi k/3])^2: ",
   Simplify[TrigReduce[Expand[CharacteristicPolynomial[M6, x] - Product[(x - 1 - Sqrt[2] Cos[dd + 2 Pi k/3])^2, {k, 0, 2}]]]]];
dirs = Join[Range[2, 8], Range[10, 16]];
pr["C auf allen 14 Richtungen: charakteristisches Polynom minus (x - l0)^6 (x - l1)^4 (x - l2)^4 mit l_k = 1 + Sqrt[2] Cos[dd + 2 Pi k/3]: ",
   Simplify[TrigReduce[Expand[CharacteristicPolynomial[cop[dd][[dirs, dirs]], x] - (x - 1 - Sqrt[2] Cos[dd])^6 (x - 1 - Sqrt[2] Cos[dd + 2 Pi/3])^4 (x - 1 - Sqrt[2] Cos[dd - 2 Pi/3])^4]]]];
pr["C g-fester Raum in Im O (Basis): ", NullSpace[g8[[2 ;;, 2 ;;]] - IdentityMatrix[7]]];
sgP = DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, If[MemberQ[{3, 5, 6, 11, 13, 14}, i], 1, -1]], {i, 0, 15}]];
pr["C gemeinsame Paritaet P (e1, e2, e4, e7 -> -1; e3, e5, e6 -> +1) ist Automorphismus: ", isAutM[sgP], "; vertauscht mit C(1, d): ", Simplify[sgP . cop[dd] - cop[dd] . sgP] == ConstantArray[0, {16, 16}]];
(* D: Umlauf-Strom *)
Y = {com[U[[1]], U[[2]]], com[U[[2]], U[[3]]], com[U[[1]], U[[3]]]}/2; J = Y[[1]] + Y[[2]] - Y[[3]];
LJ = Transpose[Table[p[J, ee[i]], {i, 0, 15}]];
pr["D |J|^2 = ", Simplify[TrigReduce[J . J]], "; tau J = J: ", Simplify[TrigReduce[tau . J - J]] == ConstantArray[0, 16]];
pr["D Eigenwerte von L(J)^2/|J|^2 bei delta = 1/7 (numerisch, gerundet): ", Tally[Round[Chop[N[Eigenvalues[N[(LJ . LJ)/3 /. d -> 1/7, 30]], 10]], 10^-8]]];
(* E: Strom-Tripel *)
W = {Y[[2]], -Y[[3]], Y[[1]]};
pr["E Strom-Tripel ist tau-Bahn: ", Simplify[TrigReduce[{tau . W[[1]] - W[[2]], tau . W[[2]] - W[[3]]}]] == ConstantArray[0, {2, 16}]];
pr["E Stroeme (N) als Felder: W_0 = ", Simplify[TrigReduce[W[[1]]]]];
Z = {com[W[[1]], W[[2]]], com[W[[2]], W[[3]]], com[W[[1]], W[[3]]]}/2;
pr["E Strom der Stroeme Z_01 = ", Simplify[TrigReduce[Z[[1]]]]];
StringRiffle[out, "\n"]
