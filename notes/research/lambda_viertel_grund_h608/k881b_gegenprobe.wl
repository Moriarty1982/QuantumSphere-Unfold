(* H608 (k881b): Wolfram-Gegenprobe zu a1, a2 und dem Fenster der gemeinsamen Strafe (Nachtrag k881c). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e = IdentityMatrix[n];
LB = Table[Transpose[Table[mul[e[[i]], e[[k]]], {k, n}]], {i, n}];
L8 = LB[[9]]; R8 = Transpose[Table[mul[e[[k]], e[[9]]], {k, n}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16;
Z = ConstantArray[0, {n, n}]; Id = IdentityMatrix[n];
realS[H_] := ArrayFlatten[{{Re[H], -Im[H]}, {Im[H], Re[H]}}];
Om1 = ArrayFlatten[{{Z, Id}, {-Id, Z}}]; Om = KroneckerProduct[IdentityMatrix[2], Om1];
unitsTh[c_, s_] := Join[Table[c LB[[i + 1]] + s LB[[i + 9]], {i, 1, 7}], {L8}];
S0[c_, s_, k_] := Module[{K = k . unitsTh[c, s], Z2 = ConstantArray[0, {2 n, 2 n}]},
   ArrayFlatten[{{realS[I K], Z2}, {Z2, realS[-I K]}}]];
pen[M_, lam_] := Module[{Rm = ArrayFlatten[{{Id, Z, -M, Z}, {Z, Id, Z, M}, {-M, Z, Id, Z}, {Z, M, Z, Id}}]}, lam Transpose[Rm] . Rm];
e1 = UnitVector[8, 1];
KR = ArrayFlatten[{{JB, Z}, {Z, -JB}}]; P = (IdentityMatrix[32] + KR)/2;
Print["W1: K^2 = 1: ", KR . KR == IdentityMatrix[32], ", P^2 = P: ", P . P == P, ", Rang P: ", MatrixRank[P],
  ", (1-K)^T(1-K) = 4 (1-P)^T(1-P): ", Transpose[IdentityMatrix[32] - KR] . (IdentityMatrix[32] - KR) == 4 Transpose[IdentityMatrix[32] - P] . (IdentityMatrix[32] - P)];
A14 = Om . (S0[0, 1, e1] + pen[JB, 1/4]);
Print["W2: lam = 1/4, theta = pi/2, e1: charpoly = ", Factor[CharacteristicPolynomial[A14, x]],
  ", dim Kern A = ", 64 - MatrixRank[A14], ", dim Kern A^2 = ", 64 - MatrixRank[A14 . A14]];
Ac[l_] := Om . (S0[1, 0, e1] + pen[JB, l] + pen[C16, l]);
cp = Factor[CharacteristicPolynomial[Ac[l], x]];
Print["W3: gemeinsame Strafe, theta = 0, e1: charpoly = ", cp];
Print["W3: Randwerte: ", Solve[Discriminant[First[Select[FactorList[cp][[All, 1]], Exponent[#, x] == 4 &]], x] == 0 && l > 0, l]];
