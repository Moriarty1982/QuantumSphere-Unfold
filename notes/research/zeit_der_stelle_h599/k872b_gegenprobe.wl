(* H599 (k872b): Wolfram-Gegenprobe, exakt. Sedenionen wie k871b. Z1 = Fluss von G, Z2 = D_theta mit aeusserem i, realifiziert (k, -k). *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e = IdentityMatrix[n]; Z = 0 e;
LB = Table[Transpose[Table[mul[e[[i]], e[[k]]], {k, n}]], {i, n}];
RB = Table[Transpose[Table[mul[e[[k]], e[[i]]], {k, n}]], {i, n}];
L8 = LB[[9]]; R8 = RB[[9]]; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; JL = Inverse[L8] . R8; G = -L8/2 - R8; HS = R8 . G;
units[t_] := Append[Table[Cos[t] LB[[i + 1]] + Sin[t] LB[[i + 9]], {i, 7}], L8];
Print["W0 R8^2 = -1, R8 = L8.J_L: ", {R8 . R8 == -e, R8 == L8 . JL}];
Print["W1 e^{sG} L(e_1) e^{-sG} = L_1(theta = s) symbolisch, und fuer alle sieben Einheiten bei s = 1/3: ",
  {FullSimplify[MatrixExp[s G] . LB[[2]] . MatrixExp[-s G] - (Cos[s] LB[[2]] + Sin[s] LB[[10]])] == Z,
   And @@ Table[FullSimplify[MatrixExp[G/3] . LB[[i + 1]] . MatrixExp[-G/3] - (Cos[1/3] LB[[i + 1]] + Sin[1/3] LB[[i + 9]])] == Z, {i, 7}]}];
Print["W2 Eigenwerte von G und H_S positiv definit: ", {Sort[Eigenvalues[G]], PositiveDefiniteMatrixQ[HS]}];
rS[H_] := ArrayFlatten[{{Re[H], -Im[H]}, {Im[H], Re[H]}}];
Om1 = ArrayFlatten[{{Z, e}, {-e, Z}}]; Om = ArrayFlatten[{{Om1, 0 Om1}, {0 Om1, Om1}}];
S0[t_, k_, Nx_] := Module[{K = Sum[k[[j]] units[t][[j]], {j, 8}]}, ArrayFlatten[{{rS[I K + Nx], 0 Om1}, {0 Om1, rS[-I K + Nx]}}]];
Vanti[M_, g_] := Module[{V = ConstantArray[0, {64, 64}]}, V[[33 ;; 48, 1 ;; 16]] = g M; V[[1 ;; 16, 33 ;; 48]] = g Transpose[M];
   V[[49 ;; 64, 17 ;; 32]] = -g M; V[[17 ;; 32, 49 ;; 64]] = -g Transpose[M]; V];
e1 = UnitVector[8, 1]; e8 = UnitVector[8, 8]; Z16 = 0 e;
A0 = Om . S0[0, e1, Z16]; Sx = S0[0, e1, Z16];
B = NullSpace[A0 - I IdentityMatrix[64]]; Gm = ConjugateTranspose[Transpose[B]] . Sx . Transpose[B];
ev = Eigenvalues[(Gm + ConjugateTranspose[Gm])/2];
Print["W3 b1: Dimension des Eigenraums zu +i und Traegheit der Energieform (positiv, negativ): ", {Length[B], Count[N[ev], x_ /; x > 10^-9], Count[N[ev], x_ /; x < -10^-9]}];
maxRe[A_] := Max[Re[N[Eigenvalues[A], 30]]];
Print["W4 b3: J_B antilinear, theta = 0, k = e1, g = 1/5: max Re = ", maxRe[Om . (Sx + Vanti[JB, 1/5])], " ; Einheit 1 als Kopplung: ", maxRe[Om . (Sx + Vanti[e, 1/5])]];
Smu = S0[0, e1, e/2];
Print["W5 d: mu = 1/2 (gesetzt), J_B: max Re bei g = 2/5, 1/2, 3/5: ", Table[maxRe[Om . (Smu + Vanti[JB, g])], {g, {2/5, 1/2, 3/5}}]];
A5 = Om . (Smu + Vanti[JB, 1/2]); ev5 = Eigenvalues[A5];
u5 = Union[ev5]; Print["   bei g = 1/2: verschiedene Eigenwerte ", u5, " ; (algebraisch, geometrisch) je Eigenwert: ", Table[{Count[ev5, x], Length[NullSpace[A5 - x IdentityMatrix[64]]]}, {x, u5}]];
SG = S0[0, e8, I G/2];
Print["W6 d2: Fluss von G (mu = 1/2), k = e8, J_B: max Re bei g = 1/5, 1/4, 3/10: ", Table[maxRe[Om . (SG + Vanti[JB, g])], {g, {1/5, 1/4, 3/10}}]];
A6 = Om . (SG + Vanti[JB, 1/4]); ev6 = Eigenvalues[A6]; u6 = Union[ev6];
Print["   bei g = 1/4: verschiedene Eigenwerte ", u6, " ; (algebraisch, geometrisch) je Eigenwert: ", Table[{Count[ev6, x], Length[NullSpace[A6 - x IdentityMatrix[64]]]}, {x, u6}]];
SG1 = S0[0, e1, I G/2];
Print["W7 d2: k = e1 (k_8 = 0), mu = 1/2, J_B, g = 1/100: max Re = ", maxRe[Om . (SG1 + Vanti[JB, 1/100])]];
