(* H597 (k870b): Wolfram-Gegenprobe, exakt. Sedenionen wie k253: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d}, {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e = IdentityMatrix[n];
LB = Table[Transpose[Table[mul[e[[i]], e[[k]]], {k, n}]], {i, n}];
RB = Table[Transpose[Table[mul[e[[k]], e[[i]]], {k, n}]], {i, n}];
L8 = LB[[9]]; R8 = RB[[9]]; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; G = -L8/2 - R8;
units[t_] := Append[Table[Cos[t] LB[[i + 1]] + Sin[t] LB[[i + 9]], {i, 7}], L8];
Print["W1 J_B^2 = 1, J_B symmetrisch: ", {JB . JB == IdentityMatrix[n], JB == Transpose[JB]}];
Print["W2 {J_B, L(e_i)} = 0 (i=1..7): ", Table[JB . LB[[i + 1]] + LB[[i + 1]] . JB == 0 e[[1 ;; 16, 1 ;; 16]], {i, 7}]];
Print["W3 [J_B, L(e_{i+8})] = 0 (i=1..7): ", Table[JB . LB[[i + 9]] - LB[[i + 9]] . JB == 0 IdentityMatrix[n], {i, 7}]];
Print["W4 {J_B, L8} = 0: ", JB . L8 + L8 . JB == 0 IdentityMatrix[n]];
Print["W5 {J_B, L(u_theta(e_i))} - 2 Sin[theta] J_B.L(e_{i+8}) = 0 (symbolisch): ",
  Table[Simplify[JB . units[th][[i]] + units[th][[i]] . JB - 2 Sin[th] JB . LB[[i + 9]]] == 0 IdentityMatrix[n], {i, 7}]];
S = Array[s, {n, n}]; eqs[t_] := Flatten[Table[S . L + L . S, {L, units[t]}]];
sol0 = Solve[Thread[eqs[0] == 0], Flatten[S]];
S0 = S /. First[sol0]; fv = Variables[Flatten[S0]];
Print["W6 Dimension der Matrizen S mit {S, L_j(0)} = 0: ", Length[fv], "; Loesung Vielfaches von J_B: ", MatrixRank[{Flatten[S0 /. Thread[fv -> 1]], Flatten[JB]}] == 1];
solB = Solve[Thread[Join[eqs[0], eqs[Pi/6]] == 0], Flatten[S]];
Print["W7 gemeinsame Loesung theta = 0 und pi/6: nur S = 0? ", Union[Flatten[S /. First[solB]]] == {0}];
St[t_] := MatrixExp[t G];
Print["W8 J_B(theta) = S J_B S^T antikommutiert mit allen Einheiten (theta = pi/6, pi/4, 2pi/3, exakt): ",
  Table[Module[{J = Simplify[St[t] . JB . Transpose[St[t]]]}, And @@ Table[Simplify[J . L + L . J] == 0 IdentityMatrix[n], {L, units[t]}]], {t, {Pi/6, Pi/4, 2 Pi/3}}]];
Hk = I Sum[k[j] units[0][[j]], {j, 8}];
Print["W9 H(k)^2 = |k|^2 (symbolisch): ", Simplify[Hk . Hk - Sum[k[j]^2, {j, 8}] IdentityMatrix[n]] == 0 IdentityMatrix[n],
  "; J_B H J_B = -H: ", Simplify[JB . Hk . JB + Hk] == 0 IdentityMatrix[n]];
Print["W10 K J_B: J_B conj(H(k)) J_B = -H(-k)?  ", Simplify[JB . ComplexExpand[Conjugate[Hk]] . JB + (Hk /. k[j_] :> -k[j])] == 0 IdentityMatrix[n]];
SeedRandom[870]; v = RandomInteger[{-3, 3}, n] + I RandomInteger[{-3, 3}, n]; kv = {1, 2, -1, 0, 3, 1, -2, 1};
H0 = Hk /. k[j_] :> kv[[j]]; Hm = -H0;
Print["W11 E1 = <a,H a> + <J_B conj a, H(-k) J_B conj a> = 0 (Majorana-Paar, exakt): ", Simplify[Conjugate[v] . H0 . v + Conjugate[JB . Conjugate[v]] . Hm . (JB . Conjugate[v])]];
