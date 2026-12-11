(* k847b Gegenprobe (Wolfram, exakt): Dimensionen der N-Raeume; sigma = cos + sin*R8 vertauscht mit N genau dann, wenn R8 es tut (sin != 0) *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mr[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mr[a, c] - mr[cj[d], b], mr[d, a] + mr[b, cj[c]]]]];
e = IdentityMatrix[16];
L8 = Transpose[Table[mr[e[[9]], e[[k]]], {k, 16}]]; R8 = Transpose[Table[mr[e[[k]], e[[9]]], {k, 16}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16; X = R8 . C16; JL = Inverse[L8] . R8; J = JL; G = -L8/2 - R8;
A = (e - J)/2; Cc = (e + J)/2;
di = Complement[Range[16], {1, 9}]; Id = ConstantArray[0, {16, 16}]; Id[[di, di]] = 2 G[[di, di]];
Print["J^2=1: ", J . J == e, " ; Tr J = ", Tr[J], " ; [R8,J]=0: ", R8 . J == J . R8, " ; [L8,J]=0: ", L8 . J == J . L8, " ; Id^2 = -1 auf Richtungen: ", Id . Id == -DiagonalMatrix[ReplacePart[ConstantArray[1, 16], {1 -> 0, 9 -> 0}]]];
con[P_, s_] := KroneckerProduct[Transpose[Inverse[P]], P] - s IdentityMatrix[256];
comm[P_] := KroneckerProduct[IdentityMatrix[16], P] - KroneckerProduct[Transpose[P], IdentityMatrix[16]];
blk = KroneckerProduct[Transpose[Cc], A] - IdentityMatrix[256];
dim[cons_] := 256 - MatrixRank[Join @@ cons];
Print["dim N = A X C: ", dim[{blk}]];
Print["dim mit [R8,N]=0: ", dim[{blk, comm[R8]}], " ; mit [L8,N]=0: ", dim[{blk, comm[L8]}], " ; mit [Id,N]=0 (psi): ", dim[{blk, comm[Id]}]];
hs = {"1" -> e, "J_B" -> JB, "C16" -> C16, "X" -> X, "J_L" -> JL};
Do[Print["h = ", h[[1]], ": [h,J]=0: ", h[[2]] . J == J . h[[2]], " ; h R8 h^-1 = R8: ", h[[2]] . R8 . Inverse[h[[2]]] == R8, ", = -R8: ", h[[2]] . R8 . Inverse[h[[2]]] == -R8, " ; h L8 h^-1 = L8: ", h[[2]] . L8 . Inverse[h[[2]]] == L8, ", = -L8: ", h[[2]] . L8 . Inverse[h[[2]]] == -L8, " ; dim(R8; +,-) = ", {dim[{blk, comm[R8], con[h[[2]], 1]}], dim[{blk, comm[R8], con[h[[2]], -1]}]}, " ; dim(L8; +,-) = ", {dim[{blk, comm[L8], con[h[[2]], 1]}], dim[{blk, comm[L8], con[h[[2]], -1]}]}], {h, hs}];
F = e + J/2; Nt = A . Array[x, {16, 16}] . Cc; Print["(1+J/2) N (1+J/2)^-1 = N/3: ", Simplify[F . Nt . Inverse[F] - Nt/3] == ConstantArray[0, {16, 16}], " ; N^2 = 0: ", Simplify[Nt . Nt] == ConstantArray[0, {16, 16}]];
