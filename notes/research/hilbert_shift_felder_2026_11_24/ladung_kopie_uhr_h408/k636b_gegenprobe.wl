(* H408 (k636b): unabhaengige Wolfram-Gegenprobe zu k636_test_h408.py. Exakte Arithmetik, Kopie O_0 (u_0 = e7) und Uhr G, I-Kontrolle, Achse e8. Ohne Urteil. *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mulRek[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulRek[a, c] - mulRek[conj[d], b], mulRek[d, a] + mulRek[b, conj[c]]]];
nn = 16; e[i_] := UnitVector[nn, i + 1];
Lm[x_] := Transpose[Table[mulRek[x, e[j]], {j, 0, 15}]];
Rm[x_] := Transpose[Table[mulRek[e[j], x], {j, 0, 15}]];
Id16 = IdentityMatrix[16]; z16 = ConstantArray[0, {16, 16}];
L8 = Lm[e[8]]; R8 = Rm[e[8]]; G = -L8/2 - R8; L7 = Lm[e[7]]; R7 = Rm[e[7]];
K = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; KGK = K.G.K;
cm[A_, B_] := A.B - B.A;
fn[M_] := Sqrt[Tr[ConjugateTranspose[M].M]] // Simplify;
Print["=== H408 k636b Wolfram ==="];
(* a) *)
Print["a) G^2 diagonal: ", DiagonalMatrixQ[G.G], "; Diagonale G^2: ", Diagonal[G.G]];
Print["a) (KGK)^2 diagonal: ", DiagonalMatrixQ[KGK.KGK], "; Diagonale: ", Diagonal[KGK.KGK]];
Pkern = DiagonalMatrix[Table[If[i == 0 || i == 8, 1, 0], {i, 0, 15}]];
Print["a) [K, Pkern] == 0: ", cm[K, Pkern] === z16, "; K Pkern K == Pkern: ", K.Pkern.K === Pkern, "; K Pdir K == Pdir: ", K.(Id16 - Pkern).K === Id16 - Pkern, "; KGK^2 == G^2: ", KGK.KGK === G.G];
(* Bausteine Bestandsladungen *)
c3 = -1/2; s3 = Sqrt[3]/2;
psi = Id16; Do[psi[[i + 1, i + 1]] = c3; psi[[i + 1, i + 9]] = -s3; psi[[i + 9, i + 1]] = s3; psi[[i + 9, i + 9]] = c3, {i, 1, 7}];
Print["psi^3 == 1: ", Simplify[psi.psi.psi] === Id16];
Q7S = Id16/2 - I/6 L7 - I/3 R7;
ev3 = NullSpace[Q7S[[2 ;; 7, 2 ;; 7]] - 2/3 IdentityMatrix[6]];
vs = Map[Join[{0}, #, ConstantArray[0, 9]] &, ev3];
V3 = Join[vs, Map[psi.# &, vs], Map[psi.psi.# &, vs]];
V3o = DeleteCases[Orthogonalize[Map[Simplify, V3]], {0 ..}];
P3 = Simplify[Sum[Outer[Times, v, Conjugate[v]], {v, V3o}]];
HNi = {0, 7, 8, 15}; P0 = DiagonalMatrix[Table[If[MemberQ[HNi, i], 1, 0], {i, 0, 15}]];
Pc = Id16 - P0; P3b = Pc - P3;
Print["Raenge P3, P3bar, P0: ", Tr[P3] // Simplify, ", ", Tr[P3b] // Simplify, ", ", Tr[P0]];
QLf[u_] := P0.(Id16/2 - I/2 Lm[u]).P0 + 2/3 P3 + 1/3 P3b;
QRf[u_] := P0.(Id16/2 - I/2 Rm[u]).P0 + 2/3 P3 + 1/3 P3b;
(* d) *)
Do[Print["d) [", p[[1]], ", G] == 0: ", Simplify[cm[p[[2]], G]] === z16, "; Norm [Q,G] = ", fn[cm[p[[2]], G]], "; Norm [Q,KGK] = ", fn[cm[p[[2]], KGK]]],
 {p, {{"Q_*=QL_e8", QLf[e[8]]}, {"QR_e8", QRf[e[8]]}, {"QL_e7", QLf[e[7]]}, {"QR_e7", QRf[e[7]]}}}];
(* b), c) Kopie O_0 *)
P = DiagonalMatrix[Table[If[i <= 7, 1, 0], {i, 0, 15}]];
Q8v = {{"Q8 Hand 1 direkt (u = e7)", Id16/2 - I/6 L7 - I/3 R7}, {"Q8 Hand 2 direkt", Id16/2 - I/3 L7 - I/6 R7}, {"Q^L_e7", QLf[e[7]]}, {"Q^R_e7", QRf[e[7]]}};
e0v = e[0];
Do[Module[{Q8 = P.q[[2]].P, v}, v = Q8.e0v;
  Print["b) ", q[[1]], ": Mischung |(1-|1><1|) Q8 e0| = ", Simplify[Norm[v - v[[1]] e0v]], "; <e0|Q8|e0> = ", v[[1]], "; Leck |(1-P)Q P| = ", fn[(Id16 - P).q[[2]].P]]], {q, Q8v}];
idn = IdentityMatrix[16];
cmat[A_] := KroneckerProduct[idn, Transpose[A]] - KroneckerProduct[A, idn];
sysM[X_] := ArrayFlatten[{{cmat[X]}, {cmat[P]}, {KroneckerProduct[P, Transpose[P]]}}];
feas[X_, Q8_] := Module[{M = sysM[X], b, x, rM, rA, res},
  b = Join[ConstantArray[0, 512], Flatten[Q8, 1]];
  rM = MatrixRank[M]; rA = MatrixRank[Join[M, Transpose[{b}], 2]];
  x = LinearSolve[ConjugateTranspose[M].M, ConjugateTranspose[M].b];
  res = Simplify[Norm[M.x - b]];
  {res, rM, rA}];
Do[Module[{r = feas[G, P.q[[2]].P]}, Print["c) X = G, O_0, ", q[[1]], ": Rest = ", r[[1]], " = ", N[r[[1]], 10], "; Rang M = ", r[[2]], "; Rang [M|b] = ", r[[3]]]], {q, Q8v}];
Do[Module[{r = feas[KGK, P.q[[2]].P]}, Print["c) X = KGK, O_0, ", q[[1]], ": Rest = ", r[[1]], " = ", N[r[[1]], 10], "; Rang M = ", r[[2]], "; Rang [M|b] = ", r[[3]]]], {q, Q8v}];
Do[Module[{r = feas[R8, P.q[[2]].P]}, Print["c) Kontrolle X = I = R(e8), O_0, ", q[[1]], ": Rest = ", r[[1]], "; Rang M = ", r[[2]], "; Rang [M|b] = ", r[[3]]]], {q, Q8v}];
Print["Ende k636b."];
