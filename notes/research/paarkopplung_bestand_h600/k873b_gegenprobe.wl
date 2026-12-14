(* H600 (k873b): Wolfram-Gegenprobe, exakt. Aufbau wie k872b. Strafe lam ||F - J_B conj F||^2 im Z2-Paar (k, -k). *)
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
rS[H_] := ArrayFlatten[{{Re[H], -Im[H]}, {Im[H], Re[H]}}];
Om1 = ArrayFlatten[{{Z, e}, {-e, Z}}]; Om = ArrayFlatten[{{Om1, 0 Om1}, {0 Om1, Om1}}];
S0[t_, k_, Nx_] := Module[{K = Sum[k[[j]] units[t][[j]], {j, 8}]}, ArrayFlatten[{{rS[I K + Nx], 0 Om1}, {0 Om1, rS[-I K + Nx]}}]];
Vanti[M_, g_] := Module[{V = ConstantArray[0, {64, 64}]}, V[[33 ;; 48, 1 ;; 16]] = g M; V[[1 ;; 16, 33 ;; 48]] = g Transpose[M];
   V[[49 ;; 64, 17 ;; 32]] = -g M; V[[17 ;; 32, 49 ;; 64]] = -g Transpose[M]; V];
Pen[lam_] := Module[{Rm = ArrayFlatten[{{e, Z, -JB, Z}, {Z, e, Z, JB}, {-JB, Z, e, Z}, {Z, JB, Z, e}}]}, lam Transpose[Rm] . Rm];
Print["W1 a: J_B symmetrisch, J_B^2 = 1: ", {JB == Transpose[JB], JB . JB == e}];
Print["W2 a: Strafe = 2 lam 1 + Vanti(J_B, -2 lam) (symbolisch in lam): ", Simplify[Pen[lam] - (2 lam IdentityMatrix[64] + Vanti[JB, -2 lam])] == 0 IdentityMatrix[64]];
Z16 = 0 e;
Do[Module[{k = kv, A, Id64 = IdentityMatrix[64]},
   A = Om . (S0[0, k, Z16] + Pen[lam]);
   Print["W3 b: theta = 0, k = ", kv, ", lam = ", lam, ": charakteristisches Polynom = ", Factor[CharacteristicPolynomial[A, x]],
     " ; dim Kern(A - i) = ", Length[NullSpace[A - I Id64]], ", dim Kern(A - i)^2 = ", Length[NullSpace[(A - I Id64) . (A - I Id64)]]]],
  {kv, {{1, 0, 0, 0, 0, 0, 0, 0}, {1, 2, 2, 0, 0, 0, 0, 4}/5, {2, 0, 1, 0, 0, 2, 0, 4}/5}}, {lam, {1/5, 3}}];
maxRe[A_] := Max[Re[Eigenvalues[N[A, 30]]]];
kq = {1, 2, 2, 0, 0, 0, 0, 4}/5;
Print["W4 b: theta = Pi/6, k = ", kq, ", lam = 1/2: max Re = ", maxRe[Om . (S0[Pi/6, kq, Z16] + Pen[1/2])], " ; theta = Pi/4: ", maxRe[Om . (S0[Pi/4, kq, Z16] + Pen[1/2])]];
