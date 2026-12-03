(* H407 (k635b): unabhaengige Wolfram-Gegenprobe der Kerngroessen zu k635_test_h407.py. Exakte Arithmetik. Ohne Urteil. *)
(* Aufruf: wolframscript -file k635b_gegenprobe.wl  (oder Evaluator); Print-Ausgabe -> k635b_out.txt *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mulRek[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulRek[a, c] - mulRek[conj[d], b], mulRek[d, a] + mulRek[b, conj[c]]]];
nn = 16; e[i_] := UnitVector[nn, i + 1];
Lm[x_] := Transpose[Table[mulRek[x, e[j]], {j, 0, 15}]];
Rm[x_] := Transpose[Table[mulRek[e[j], x], {j, 0, 15}]];
Id16 = IdentityMatrix[16];
L8 = Lm[e[8]]; R8 = Rm[e[8]]; G = -L8/2 - R8; L7 = Lm[e[7]]; R7 = Rm[e[7]];
K = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; KGK = K.G.K;
cm[A_, B_] := A.B - B.A;
fn[M_] := Sqrt[Tr[ConjugateTranspose[M].M]] // Simplify;
Print["=== H407 k635b Wolfram ==="];
(* ---- Teil A *)
idxOf[v_] := Module[{k = First[Flatten[Position[v, _?(# != 0 &), 1]]]}, {k - 1, v[[k]]}];
sub[M_, n_] := M[[;; n, ;; n]];
verfl[pairs_, u_, n_, order_] := Module[{X, vars, eqs, A, B, k, s, v},
  X = Array[xx, {n, n}]; vars = Flatten[X]; eqs = {};
  Do[v = If[order == "xu", mulRek[e[a], e[u]], mulRek[e[u], e[a]]];
   {k, s} = idxOf[v]; A = sub[Lm[e[a]], n]; B = s*sub[Lm[e[k]], n];
   eqs = Join[eqs, Flatten[X.A - A.X - B]], {a, pairs}];
  A = sub[Lm[e[u]], n]; eqs = Join[eqs, Flatten[X.A - A.X]];
  {X, vars, eqs}];
solveDims[pairs_, u_, n_, order_] := Module[{X, vars, eqs, b0, M, rk, sol, XA, eqsA, solA, anti},
  {X, vars, eqs} = verfl[pairs, u, n, order];
  {b0, M} = CoefficientArrays[eqs, vars]; rk = MatrixRank[M];
  sol = Quiet[Check[LinearSolve[M, -b0], $Failed]];
  eqsA = Join[eqs, Flatten[X + Transpose[X]]];
  {b0, M} = CoefficientArrays[eqsA, vars]; Module[{rkA = MatrixRank[M], s2},
   s2 = Quiet[Check[LinearSolve[M, -b0], $Failed]];
   anti = If[s2 === $Failed, $Failed, Partition[s2, n]];
   {n*n - rk, sol =!= $Failed, rkA, anti}]];
Do[
 Print["--- Verflechter auf O (8x8), u = e7, Paare ", pr, ", Reihenfolge ", od];
 r = solveDims[pr, 7, 8, od];
 G7 = -sub[L7, 8]/2 - sub[R7, 8];
 Print["Loesungsdimension (affin, voller Raum) = ", r[[1]], "; konsistent: ", r[[2]]];
 Print["antisymmetrische Loesungen: affine Dimension ", 64 - r[[3]], "; eine davon: ", r[[4]] =!= $Failed];
 Module[{X, vars, eqs}, {X, vars, eqs} = verfl[pr, 7, 8, od];
  Print["G_e7 loest (x*u): ", AllTrue[eqs /. Thread[vars -> Flatten[G7]], # == 0 &], "; -G_e7 loest (u*x): ", AllTrue[eqs /. Thread[vars -> Flatten[-G7]], # == 0 &], "; eindeutig antisym: ", 64 - r[[3]] == 0]];
 , {pr, {{1, 2, 3}, {1, 4, 5}, {2, 4, 6}, {3, 5, 6}, {1, 2, 3, 4, 5, 6}}}, {od, {"xu", "ux"}}];
Print["--- Verflechter auf S (16x16), u = e8, x = e1..e7"];
Do[r = solveDims[Range[1, 7], 8, 16, od];
 Print["Reihenfolge ", od, ": Loesungsdimension (affin) = ", r[[1]], "; konsistent: ", r[[2]], "; antisym. affine Dimension ", 256 - r[[3]], "; antisym. Loesung = G: ", r[[4]] === G, "; = -G: ", r[[4]] === -G], {od, {"xu", "ux"}}];
Print["--- Dimension 4: C in H, u = e2, x = e1"];
Do[r = solveDims[{1}, 2, 4, od]; Print[od, ": Loesungsdimension (affin) = ", r[[1]], "; konsistent: ", r[[2]], "; antisym. affine Dimension ", 16 - r[[3]]], {od, {"xu", "ux"}}];
Print["--- Bestandsturm H in O, u = e4, x = e1,e2,e3"];
r = solveDims[{1, 2, 3}, 4, 8, "xu"]; Print["Loesungsdimension (affin) = ", r[[1]], "; konsistent: ", r[[2]], "; antisym. affine Dimension ", 64 - r[[3]]];
(* Ansatz span{L(u),R(u)} auf O: a L + b R *)
Do[Module[{X, vars, eqs, a, b, sol},
  {X, vars, eqs} = verfl[pr, 7, 8, od];
  eqs = Flatten[eqs /. Thread[vars -> Flatten[a sub[L7, 8] + b sub[R7, 8]]]];
  sol = Solve[And @@ Thread[eqs == 0], {a, b}];
  Print["Ansatz aL+bR, H' ", pr, ", ", od, ": ", sol]], {pr, {{1, 2, 3}, {1, 2, 3, 4, 5, 6}}}, {od, {"xu", "ux"}}];
Print["--- Dimension 4 Ansatz aL(e2)+bR(e2), x = e1:"];
Do[Module[{X, vars, eqs, a, b, sol},
  {X, vars, eqs} = verfl[{1}, 2, 4, od];
  eqs = Flatten[eqs /. Thread[vars -> Flatten[a sub[Lm[e[2]], 4] + b sub[Rm[e[2]], 4]]]];
  sol = Solve[And @@ Thread[eqs == 0], {a, b}]; Print[od, ": ", sol]], {od, {"xu", "ux"}}];
(* Q(e7) auf O *)
Q7o = IdentityMatrix[8]/2 - I/6 sub[L7, 8] - I/3 sub[R7, 8]; G7 = -sub[L7, 8]/2 - sub[R7, 8];
Print["Q(e7) - 1/2 - (i/3) G_e7 == 0: ", Simplify[Q7o - IdentityMatrix[8]/2 - I/3 G7] === ConstantArray[0, {8, 8}], "; Q(e7) - 1/2 + (i/3) G_e7 == 0: ", Simplify[Q7o - IdentityMatrix[8]/2 + I/3 G7] === ConstantArray[0, {8, 8}]];
Print["[Q(e7), G_e7] == 0: ", Simplify[cm[Q7o, G7]] === ConstantArray[0, {8, 8}]];
Print["Eigenwerte Q(e7) auf O: ", Tally[Eigenvalues[Q7o]]];
Do[Module[{V = Orthogonalize[NullSpace[Q7o - q IdentityMatrix[8]]]},
  Print["G_e7 auf Q(e7)-Sektor q=", q, ": Eigenwerte ", Tally[Simplify[Eigenvalues[Conjugate[V].G7.Transpose[V]]]]]], {q, {0, 1/3, 2/3, 1}}];
(* ---- Teil C: Ladungen auf S *)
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
Print["Raenge P3, P3bar, P0: ", Tr[P3] // Simplify, ", ", Tr[P3b] // Simplify, ", ", Tr[P0], "; P3 Projektor: ", Simplify[P3.P3 - P3] === 0 Id16];
QLf[u_] := P0.(Id16/2 - I/2 Lm[u]).P0 + 2/3 P3 + 1/3 P3b;
QRf[u_] := P0.(Id16/2 - I/2 Rm[u]).P0 + 2/3 P3 + 1/3 P3b;
Qs = QLf[e[8]];
z16 = ConstantArray[0, {16, 16}];
Do[Print["[", p[[1]], ", G] == 0: ", Simplify[cm[p[[2]], G]] === z16, "; Norm [Q,G] = ", fn[cm[p[[2]], G]], "; Norm [Q,KGK] = ", fn[cm[p[[2]], KGK]]],
 {p, {{"Q_*=QL_e8", Qs}, {"QR_e8", QRf[e[8]]}, {"QL_e7", QLf[e[7]]}, {"QR_e7", QRf[e[7]]}, {"QL_e15", QLf[e[15]]}, {"QR_e15", QRf[e[15]]}, {"Q(e7)_S", Q7S}, {"Q(e8)_S", Id16/2 - I/6 L8 - I/3 R8}, {"psi Q(e7)_S psi^-1", psi.Q7S.Inverse[psi]}}}];
Print["G Eigenwerte: ", Tally[Eigenvalues[G]]];
sectorG[nm_, Qm_] := (Print["--- G auf den Sektoren von ", nm];
  Do[Module[{V = Orthogonalize[Simplify[NullSpace[Qm - q Id16]]]},
    Print["q=", q, " dim ", Length[V], " Eigenwerte von G auf dem Sektor (i*g): ", Tally[Simplify[Eigenvalues[Simplify[Conjugate[V].G.Transpose[V]]]]]]], {q, {0, 1/3, 2/3, 1}}]);
sectorG["Q_*", Qs]; sectorG["QR_e8", QRf[e[8]]]; sectorG["Q(e8)_S", Id16/2 - I/6 L8 - I/3 R8];
(* Turm-Hebung *)
G7S1 = -L7/2 - R7; G7S2 = ArrayFlatten[{{G7, 0}, {0, G7}}];
Print["Hebung 1 (S-Multiplikation): |[G^,G]| = ", fn[cm[G7S1, G]], "; Hebung 2 (diag): |[G^,G]| = ", fn[cm[G7S2, G]]];
Do[Print["Q^ = 1/2 + ", sg, " (i/3) G^ , Regel ", lf[[1]], ": Spektrum ", Tally[Eigenvalues[Id16/2 + sg I/3 lf[[2]]]], "; Abstand zu QL_e7: ", fn[Id16/2 + sg I/3 lf[[2]] - QLf[e[7]]], "; zu QR_e7: ", fn[Id16/2 + sg I/3 lf[[2]] - QRf[e[7]]]],
 {lf, {{1, G7S1}, {2, G7S2}}}, {sg, {1, -1}}];
Print["Ende k635b."];
