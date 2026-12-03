(* H401 k629b: Wolfram-Gegenprobe (exakt). A: L, R, Polarteil auf S; B: Kantenstroeme Lage N, Pruefgleichung; C: C, K, J_B, X_T. Sedenionen wie k512/k628. *)
conj[x_] := Join[{x[[1]]}, -x[[2 ;;]]];
mulr[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y,
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]]];
bs[i_] := UnitVector[16, i + 1];
Lmat[x_] := Transpose[Table[mulr[x, bs[i]], {i, 0, 15}]];
Rmat[x_] := Transpose[Table[mulr[bs[i], x], {i, 0, 15}]];
L8 = Lmat[bs[8]]; R8 = Rmat[bs[8]]; G = -L8/2 - R8;
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; Km = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
JB = L8 . Cm;
idxS = Join[{1, 9}, Flatten[Table[{n + 1, n + 9}, {n, {1, 2, 4}}]]];   (* Lage N: e0,e8, e1,e9, e2,e10, e4,e12 *)
sub[M_] := M[[idxS, idxS]];
Print["=== A (Lage N) ==="];
Print["G|S Antisymmetrie, [L8,R8]=0: ", Transpose[sub[G]] == -sub[G], " ", L8 . R8 == R8 . L8];
Print["L8^2=-1, R8^2=-1 auf S16: ", L8 . L8 == -IdentityMatrix[16], " ", R8 . R8 == -IdentityMatrix[16]];
Print["[L8,G]=0, [R8,G]=0: ", L8 . G == G . L8, " ", R8 . G == G . R8];
Print["S invariant unter L8,R8,G (Leck 0): ", Table[Module[{P = DiagonalMatrix[ReplacePart[ConstantArray[0, 16], Thread[idxS -> 1]]]}, (IdentityMatrix[16] - P) . M . P == ConstantArray[0, {16, 16}]], {M, {L8, R8, G}}]];
ev[M_] := Sort[N[Eigenvalues[M]], Greater];
specJG[J_] := Module[{H = sub[J . G]}, Sort[Chop[N[Eigenvalues[H]]], Greater]];
Print["Eigenwerte J G auf S (reell 8-dim, je doppelt), exakt gerundet: "];
Print["  J=L8:  ", Rationalize[specJG[L8]]];
Print["  J=R8:  ", Rationalize[specJG[R8]]];
(* Polarteil G/|G| auf S: G|S antisymmetrisch, |G| = Sqrt[-G^2] *)
Gs = sub[G]; absG = MatrixPower[-Gs . Gs, 1/2]; Jpol = Gs . Inverse[absG];
Print["  Polarteil: J^2=-1: ", Simplify[Jpol . Jpol] == -IdentityMatrix[8], "; [J,G]=0: ", Jpol . Gs == Gs . Jpol, "; J.G Eigenwerte: ", Sort[Eigenvalues[Jpol . Gs], Greater]];
Print["  Polarteil = -L8 auf Kern, +L8 auf Richtungen: ", Jpol == ArrayFlatten[{{-sub[L8][[1 ;; 2, 1 ;; 2]], 0}, {0, sub[L8][[3 ;; , 3 ;; ]]}}]];
Print["  Kern: L8=R8: ", L8[[{1, 9}, {1, 9}]] == R8[[{1, 9}, {1, 9}]], "; Richtungen L8=-R8 (alle 14): ", With[{d = Complement[Range[16], {1, 9}]}, L8[[d, d]] == -R8[[d, d]]]];
Print["  G=-3/2 L8 (Kern), G=+1/2 L8 (Richtungen): ", G[[{1, 9}, {1, 9}]] == -3/2 L8[[{1, 9}, {1, 9}]], " ", With[{d = Complement[Range[16], {1, 9}]}, G[[d, d]] == 1/2 L8[[d, d]]]];
(* H290-Struktur Jc: e_k -> e_{k+8}, e_{k+8} -> -e_k *)
Jc = Table[Which[i == j + 8 && j < 8, 1, j == i + 8 && i < 8, -1, True, 0], {i, 0, 15}, {j, 0, 15}];
Print["  Jc (H290) = R8: ", Jc == R8, "; Jc = L8: ", Jc == L8];
Print["  -2G: J^2 auf S = ", Union[Flatten[Simplify[(-2 Gs) . (-2 Gs) + IdentityMatrix[8]]]], " (nicht 0, also J^2 != -1 auf Kern)"];

Print["=== B (Lage N: e1,e2,e4 positiv, delta symbolisch) ==="];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
com[a_, b_] := mulr[a, b] - mulr[b, a];
edges = {{1, 2}, {2, 3}, {1, 3}};
Jg = Table[Module[{M = ConstantArray[0 I, {3, 3}], a = ed[[1]], b = ed[[2]]}, M[[a, b]] = I; M[[b, a]] = -I; M], {ed, edges}];
cf = Association@Flatten[Table[If[x != y, {x, y} -> Table[Re[Tr[ConjugateTranspose[I Jg[[g]]] . (Jg[[x]] . Jg[[y]] - Jg[[y]] . Jg[[x]])]]/2, {g, 3}], Nothing], {x, 3}, {y, 3}], 1];
trip = {bs[1], bs[2], bs[4]};
checkB[Iph_, Ial_, d_] := Module[{U0, U, Y, Ls, Rs, lam, rest2},
  U0 = Table[u[2 Pi k/3, trip[[k + 1]]], {k, 0, 2}];
  U = Table[Cos[d] x + Sin[d] (Iph . x), {x, U0}];
  Y = Table[com[U[[ed[[1]]]], U[[ed[[2]]]]]/2, {ed, edges}];
  Ls = Table[com[Y[[k[[1]]]], Y[[k[[2]]]]], {k, Keys[cf]}];
  Rs = Table[Sum[cf[k][[g]] (Ial . Y[[g]]), {g, 3}], {k, Keys[cf]}];
  lam = Simplify[Total[Flatten[Ls]*Flatten[Rs]]/Total[Flatten[Rs]^2]];
  rest2 = Simplify[Total[(Flatten[Ls] - lam Flatten[Rs])^2]/Total[Flatten[Ls]^2]];
  {lam, rest2}];
Do[
 {l, r2} = checkB[ip[[2]], ia[[2]], d];
 Print["Phase ", ip[[1]], ", Algebra ", ia[[1]], ", delta = ", d, ": lambda (sigma=+1) = ", l, ", Rest^2 = ", r2],
 {ip, {{"L8", L8}, {"R8", R8}}}, {ia, {{"L8", L8}, {"R8", R8}, {"2G", 2 G}}}, {d, {Pi/12, 1/5}}];
Print["Vergleich: 2 Sin[6 delta] bei Pi/12 = ", 2 Sin[6 Pi/12], "; bei 1/5: ", N[2 Sin[6/5]], "; cos^2 6 delta bei 1/5: ", N[Cos[6/5]^2]];

Print["=== C ==="];
Print["C L8 C = -L8, C R8 C = -R8, C G C = -G: ", Cm . L8 . Cm == -L8, " ", Cm . R8 . Cm == -R8, " ", Cm . G . Cm == -G];
Print["K L8 K = -R8, K R8 K = -L8, K G K = L8 + R8/2: ", Km . L8 . Km == -R8, " ", Km . R8 . Km == -L8, " ", Km . G . Km == L8 + R8/2, "; K G K = -G: ", Km . G . Km == -G];
Print["J_B = L8.C: J_B^2 = 1: ", JB . JB == IdentityMatrix[16], "; J_B L8 J_B^-1 = -L8: ", JB . L8 . Inverse[JB] == -L8, "; J_B G J_B^-1 = -G: ", JB . G . Inverse[JB] == -G, "; J_B R8 J_B^-1 = -R8: ", JB . R8 . Inverse[JB] == -R8];
Print["J_B|Kern: ", JB[[{1, 9}, {1, 9}]], "; C|Kern: ", Cm[[{1, 9}, {1, 9}]]];
XT = MatrixExp[Pi/3 G] . Cm;
Print["X_T = exp(pi/3 G).C: X_T^2 = 1: ", Simplify[XT . XT] == IdentityMatrix[16], "; X_T G X_T^-1 = -G: ", Simplify[XT . G . Inverse[XT]] == -G, "; X_T L8 X_T^-1 = -L8: ", Simplify[XT . L8 . Inverse[XT]] == -L8];
ML = L8 . G; MR = R8 . G;
Print["Spektrum L8.G auf S: ", Rationalize[Sort[Chop[N[Eigenvalues[sub[ML]]]], Greater]], "; R8.G auf S: ", Rationalize[Sort[Chop[N[Eigenvalues[sub[MR]]]], Greater]]];
Print["T M_L T^-1 = M_L (+) bzw. = M_R fuer T in {C, K, J_B, X_T}: ", Table[{Simplify[T . ML . Inverse[T]] == ML, Simplify[T . ML . Inverse[T]] == MR, Simplify[T . ML . Inverse[T]] == -MR}, {T, {Cm, Km, JB, XT}}]];
Print["Ende k629b."];
