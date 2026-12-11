(* k835b: Wolfram-Gegenprobe zu H566 (exakt). Bau der Sedenionen wie k835/k619 (Cayley-Dickson). *)
cj[x_] := Join[{First[x]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y,
  Module[{h = Length[x]/2, a, b, c, d}, {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
n = 16; e = IdentityMatrix[n];
Lm[i_] := Transpose[Table[mul[e[[i + 1]], e[[k]]], {k, n}]];
Rm[i_] := Transpose[Table[mul[e[[k]], e[[i + 1]]], {k, n}]];
L8 = Lm[8]; R8 = Rm[8]; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; X = R8 . C16; JL = Inverse[L8] . R8; J = JL;
rot[d_] := Module[{M = IdentityMatrix[n]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d];
    M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
psi = rot[2 Pi/3]; psii = Inverse[psi];
Print["J^2=1: ", J . J == e, "  Spur J: ", Tr[J], "  psi^3=1: ", Simplify[MatrixPower[psi, 3]] == e];
Do[Module[{h = cand[[2]], hi}, hi = Inverse[h];
   Print["h = ", cand[[1]], ": [h,J]=0 ", h . J == J . h, "; h psi h^-1 = psi ", Simplify[h . psi . hi] == psi,
    "; = psi^-1 ", Simplify[h . psi . hi] == Simplify[psii]]],
  {cand, {{"1", e}, {"J_B", JB}, {"C16", C16}, {"X", X}, {"J_L", JL}}}];
vars = Array[nn, {n, n}];
eqJ = Flatten[J . vars . J + vars]; eqP = Flatten[psi . vars - vars . psi];
dimOf[eqs_] := n^2 - MatrixRank[Simplify[CoefficientArrays[eqs, Flatten[vars]][[2]]]];
Print["dim J-ungerade: ", dimOf[eqJ]];
Print["dim J-ungerade & psi-vertauschend: ", dimOf[Join[eqJ, eqP]]];
Print["dim Kommutant psi: ", dimOf[eqP], ";  davon J-gerade: ", dimOf[Join[Flatten[J . vars . J - vars], eqP]]];
Print["q(1/2) = ", (1 + 1/2)/(1 - 1/2), ", q(2/3) = ", (1 + 2/3)/(1 - 2/3)];
