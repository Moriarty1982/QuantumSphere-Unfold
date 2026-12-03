(* k628b (H400): unabhaengige Gegenprobe in Wolfram Language, exakt. Teile B und C.
   Ausfuehrung ueber den MCP-Evaluator; die tatsaechliche Ausgabe steht in k628b_out.txt. *)
pr[s___] := Print[StringJoin[ToString /@ {s}]];
srt[l_] := SortBy[l, -N[#] &];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
Lm = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Rm = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -Lm/2 - Rm;
pr["k628b (H400): Gegenprobe Wolfram, exakt"];
(* ---------------- B ---------------- *)
decomp[M_] := Module[{n = Length[M], J, I2, sol},
  J = ConstantArray[1, {n, n}]; I2 = IdentityMatrix[n];
  sol = LinearSolve[{{Tr[J . J], Tr[J . I2]}, {Tr[I2 . J], Tr[I2 . I2]}}, {Tr[J . M], Tr[M]}];
  {sol[[1]], sol[[2]], Simplify[Sqrt[Total[Flatten[(M - sol[[1]] J - sol[[2]] I2)^2]]]]}];
rules[M_] := Module[{n = Length[M], I2},
  I2 = IdentityMatrix[n];
  {"R0 keine" -> M, "R1 spurfrei" -> M - Tr[M]/n I2, "R2 Diagonale weg" -> M - DiagonalMatrix[Diagonal[M]],
   "R3 -1/4" -> M - I2/4, "R4 -5/4" -> M - 5/4 I2}];
rep[name_, M_] := Do[Module[{d = decomp[r[[2]]], ev = srt[Simplify[Eigenvalues[r[[2]]]]]},
   pr[name, " | ", r[[1]], ": a,b,Rest = ", InputForm[d], "; b/a = ", If[d[[1]] === 0, "a=0", Simplify[d[[2]]/d[[1]]]], "; Spektrum ", InputForm[ev], "; Spur ", Tr[r[[2]]],
      "; W-Form c(3,-1,-1,-1): ", Simplify[Total[ev] == 0 && Length[Union[ev]] == 2]]], {r, rules[M]}];
J4 = ConstantArray[1, {4, 4}];
rep["B-1 lambda J4, lambda=1", J4];
Gq = {{1, 1/4, 5/8, 5/8}, {1/4, 1, 5/8, 5/8}, {5/8, 5/8, 1, 1/4}, {5/8, 5/8, 1/4, 1}};  
rep["B-2 Lepton-Gram", Gq];
Module[{Gr = Gq - J4/2}, pr["B-2 R5 Realteil abziehen: a,b,Rest = ", InputForm[decomp[Gr]], "; Spektrum ", InputForm[srt[Eigenvalues[Gr]]]];
  pr["B-2 R5b Realteil+Diagonale: Spektrum ", InputForm[srt[Eigenvalues[Gr - DiagonalMatrix[Diagonal[Gr]]]]]]];
pr["B-1 symbolisch: lambda J4 - c 1: b/a = ", Simplify[-c/lam], "; b/a=-1 bei lam = c (c = 1/4 bzw. 5/4)"];
Do[Module[{H = {{0, g, cc g}, {g, 0, cc g}, {cc g, cc g, eps}}},
  pr["B-3 Block c = ", cc, ": Eigenwerte ", InputForm[Simplify[Eigenvalues[H]]]];
  pr["   gerader Block det: ", Factor[Det[{{g, Sqrt[2] cc g}, {Sqrt[2] cc g, eps}}]], "; Nullmode eps = ", Solve[Det[{{g, Sqrt[2] cc g}, {Sqrt[2] cc g, eps}}] == 0, eps]];
  pr["   R0: det(H-3g) = ", Factor[Det[H - 3 g IdentityMatrix[3]]], "; eps = ", Solve[Det[H - 3 g IdentityMatrix[3]] == 0, eps]];
  pr["   R1 (spurfrei): det(H-eps/3-3g) = ", Factor[Det[H - eps/3 IdentityMatrix[3] - 3 g IdentityMatrix[3]]], "; eps = ", Solve[Det[H - eps/3 IdentityMatrix[3] - 3 g IdentityMatrix[3]] == 0, eps]];
  pr["   R2 (Diagonale weg): Eigenwerte ", InputForm[Simplify[Eigenvalues[H /. eps -> 0]]]]], {cc, {Sqrt[2], 1}}];
(* ---------------- C ---------------- *)
e12 = p[ee[1], ee[2]]; k3 = First[Flatten[Position[Abs[e12], 1]]] - 1;
pr["e1 e2 = ", If[Total[e12] > 0, "+", "-"], "e", k3];
dirs = Complement[Range[16], {1, 9}];
pr["Vorpruefung: L(e8)=2G auf Richtungen: ", (Lm - 2 Gm)[[dirs, dirs]] == ConstantArray[0, {14, 14}], "; R(e8)=-2G: ", (Rm + 2 Gm)[[dirs, dirs]] == ConstantArray[0, {14, 14}], "; L=R auf Kern: ", Lm[[{1, 9}, {1, 9}]] == Rm[[{1, 9}, {1, 9}]], "; G Kern: ", Gm[[{1, 9}, {1, 9}]] // InputForm];
Do[Module[{ns = lg[[2]], idxs, Bm, P, leak, Gs},
  idxs = Join[{1, 9}, Flatten[{# + 1, # + 9} & /@ ns]];
  Bm = Table[UnitVector[16, i], {i, idxs}]; P = Transpose[Bm] . Bm;
  leak = Simplify[Norm[(IdentityMatrix[16] - P) . Gm . P, "Frobenius"]];
  Gs = Bm . Gm . Transpose[Bm];
  pr["C Lage ", lg[[1]], ": Leck ||(1-P)GP|| = ", leak];
  Do[Module[{Js = Bm . jm[[2]] . Transpose[Bm], H, ev},
    H = Js . Gs;
    ev = srt[Union[Eigenvalues[H]]];
    pr["   J = ", jm[[1]], ": J^2=-1: ", Js . Js == -IdentityMatrix[8], "; [J,G]=0: ", Js . Gs == Gs . Js, "; H=JG symmetrisch: ", SymmetricMatrixQ[H],
       "; Spektrum (reell doppelt) ", InputForm[Eigenvalues[H]], "; verschieden ", InputForm[ev], "; Verhaeltnis Einzel:Dreifach = ", InputForm[Simplify[ev[[1]]/ev[[2]]]]];
    pr["      Gewichte des Eigenvektors zu ", ev[[1]], " auf (Kern,E1,E2,E3): ", InputForm[Module[{V = Orthogonalize[NullSpace[H - ev[[1]] IdentityMatrix[8]]], Pq}, Pq = Transpose[V] . V; Table[Tr[Pq . Transpose[IdentityMatrix[8][[{2 k + 1, 2 k + 2}]]] . IdentityMatrix[8][[{2 k + 1, 2 k + 2}]]]/2, {k, 0, 3}]]]];
    pr["      -J G: Spektrum ", InputForm[Eigenvalues[-H]]]],
   {jm, {"L(e8)" -> Lm, "R(e8)" -> Rm}}];
  pr["   -G^2 auf S: ", InputForm[Union[Eigenvalues[-Gs . Gs]]], "; -G^2-5/4: ", InputForm[Union[Eigenvalues[-Gs . Gs - 5/4 IdentityMatrix[8]]]]]],
 {lg, {{"keine Gerade N", {1, 2, 4}}, {"Gerade G", {1, 2, k3}}}}];
(* T1 aus k512b: Pruefgleichung, sigma*lambda = +-2 sin 6 delta je nach Paarung (Phase, Algebra) *)
com[a_, b_] := p[a, b] - p[b, a];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
alg[n_] := Module[{edges, J, pairs, cf},
   edges = Flatten[Table[{a, b}, {a, 0, n - 1}, {b, a + 1, n - 1}], 1];
   J = Table[Module[{m = ConstantArray[0, {n, n}]}, m[[e[[1]] + 1, e[[2]] + 1]] = I; m[[e[[2]] + 1, e[[1]] + 1]] = -I; m], {e, edges}];
   pairs = Select[Tuples[Range[Length[J]], 2], #[[1]] != #[[2]] &];
   cf = Association[Table[q -> Table[Tr[ConjugateTranspose[I J[[g]]] . (J[[q[[1]]]] . J[[q[[2]]]] - J[[q[[2]]]] . J[[q[[1]]]])]/2, {g, Length[J]}], {q, pairs}]];
   {edges, pairs, cf}];
LR[U_, Iop_] := Module[{edges, pairs, cf, Y, L, R}, {edges, pairs, cf} = alg[Length[U]];
   Y = (com[U[[#[[1]] + 1]], U[[#[[2]] + 1]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]];
   R = Flatten[Table[Sum[cf[q][[g]] Iop . Y[[g]], {g, Length[Y]}], {q, pairs}]]; {L, R, Y}];
tN = {ee[1], ee[2], ee[4]}; tG = {ee[1], ee[2], e12};
Do[Module[{U0, U, L, R, Y, lam2, r2},
   U0 = Table[uu[2 Pi k/3, tr[[2, k + 1]]], {k, 0, 2}];
   U = (Cos[d] # + Sin[d] iph[[2]] . #) & /@ U0;
   {L, R, Y} = LR[U, ial[[2]]];
   lam2 = FullSimplify[(L . R)/(R . R)]; r2 = FullSimplify[1 - (L . R)^2/((L . L) (R . R))];
   pr["T1 ", tr[[1]], ", Phase ", iph[[1]], ", Algebra ", ial[[1]], ": Rest^2 = ", InputForm[r2], "; sigma*lambda = ", InputForm[lam2]]],
  {tr, {"(N)" -> tN, "(G)" -> tG}}, {iph, {"L(e8)" -> Lm, "R(e8)" -> Rm}}, {ial, {"L(e8)" -> Lm, "R(e8)" -> Rm}}];
pr["Ende k628b."];
