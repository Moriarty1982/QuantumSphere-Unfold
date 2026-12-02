(* k568b: Gegenprobe zu k568 (Test H341), Wolfram Language, exakt; eigenes Produkt, eigene Konstruktion von g und der Bildraeume *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; e[i_] := ee[[i + 1]];
lm[v_] := Transpose[Table[mul[v, ee[[k]]], {k, 16}]]; rm[v_] := Transpose[Table[mul[ee[[k]], v], {k, 16}]];
l8 = lm[e[8]]; r7 = rm[e[7]]; r8 = rm[e[8]]; r15 = rm[e[15]]; gg = -l8/2 - r8;
pos[v_] := First[Flatten[Position[v, _?(# != 0 &)]]] - 1;
hn = {0, 7, 8, 15}; col = Complement[Range[0, 15], hn];
bl[m_, idx_] := m[[idx + 1, idx + 1]];
Print["=== Vorbereitung ==="];
vv = Union[Table[Sort[Table[pos[mul[e[h], e[c]]], {h, hn}]], {c, col}]];
Print["Bildraeume H_n e_c: ", vv];
lamOf[idx_] := Module[{cm = bl[r7 . r8 - r8 . r7, idx], x = bl[r15, idx]}, {Total[Flatten[cm x]]/Total[Flatten[x x]], cm == (Total[Flatten[cm x]]/Total[Flatten[x x]]) x}];
Print["lambda (Leptonblock, farbig, V1, V2, V3) mit exakter Gleichheit: ", lamOf /@ Join[{hn, col}, vv]];
Print["=== Teil A ==="];
vof[a_] := First[Flatten[Position[vv, _?(MemberQ[#, a] &), {1}]]];
cnt[coll_] := Module[{t = 0, w7 = 0, ein = 0, zw = 0}, Do[If[Length[Union[{a, b, c}]] == 3 && ((pos[mul[e[a], e[b]]] == c) === coll), t += 8;
     If[MemberQ[{a, b, c}, 7], w7 += 8, If[Length[Union[vof /@ {a, b, c}]] == 3, ein += 8, zw += 8]]], {a, 7}, {b, 7}, {c, 7}]; {t, w7, ein, zw}];
Print["(N): {Faelle, mit e7, je eine je Bildraum, zwei in einem}: ", cnt[False], "; (G): ", cnt[True]];
Print["=== Teil B ==="];
g1 = e[2]; g2 = e[4]; g4 = e[1];
img = Association[0 -> e[0], 1 -> g1, 2 -> g2, 4 -> g4];
Do[Module[{k = pos[mul[e[p[[1]]], e[p[[2]]]]], s}, s = mul[e[p[[1]]], e[p[[2]]]][[k + 1]]; img[k] = s mul[img[p[[1]]], img[p[[2]]]]], {p, {{1, 2}, {1, 4}, {2, 4}}}];
last = First[Complement[Range[7], Keys[img]]];
Do[If[! KeyExistsQ[img, last] && p != q && KeyExistsQ[img, p] && KeyExistsQ[img, q] && pos[mul[e[p], e[q]]] == last,
   img[last] = mul[e[p], e[q]][[last + 1]] mul[img[p], img[q]]], {p, 7}, {q, 7}];
gm = Transpose[Join[Table[img[i], {i, 0, 7}], Table[mul[img[i], e[8]], {i, 0, 7}]]];
Print["g Bilder von e1..e7: ", Table[gm . e[i] . Range[0, 15], {i, 7}], "  (Zahl = vorzeichenbehafteter Index)"];
Print["g Automorphismus: ", And @@ Flatten[Table[gm . mul[e[i], e[j]] == mul[gm . e[i], gm . e[j]], {i, 0, 15}, {j, 0, 15}]], "; g^3 = 1: ", gm . gm . gm == ee];
Print["g vertauscht mit R7, R8, R15, G: ", {gm . r7 == r7 . gm, gm . r8 == r8 . gm, gm . r15 == r15 . gm, gm . gg == gg . gm}];
Print["g auf Bildraeumen (Bild von V_n liegt in V_?): ", Table[vof[pos[gm . e[vv[[n, 1]]]]], {n, 3}], "; Eigenwerte von g auf dem farbigen Block: ", Tally[Eigenvalues[bl[gm, col]]]];
psi = MatrixExp[4 Pi/3 gg];
Print["psi = S(4 Pi/3): Kern fest: ", Simplify[psi . e[0]] == e[0] && Simplify[psi . e[8]] == e[8], "; psi e1 = ", Simplify[psi . e[1]] . Table[If[k == 1, "e1", If[k == 9, "e9", 0]], {k, 0, 15}]];
ad = Simplify[psi . r7 . Transpose[psi]];
Print["psi R7 psi^-1 auf Leptonblock = a R7 + b R15 mit {a, b} = ", Module[{x = bl[ad, hn]}, {Total[Flatten[x bl[r7, hn]]], Total[Flatten[x bl[r15, hn]]]}/4],
  "; farbig: ", Module[{x = bl[ad, col]}, {Total[Flatten[x bl[r7, col]]], Total[Flatten[x bl[r15, col]]]}/12], "; Rest null: ",
  Simplify[ad - (-1/2) r7 - (-Sqrt[3]/2) r15] == 0 ad];
Print["=== Teil C ==="];
Print["exp(phi R8) e_i = cos(phi) e_i + sin(phi) e_(i+8), i = 0..7: ", And @@ Table[Simplify[MatrixExp[ph r8] . e[i] - (Cos[ph] e[i] + Sin[ph] e[i + 8])] == 0 e[0], {i, 0, 7}]];
Print["R7 U_k(phi) fuer n = e1, e2, e4: ", Table[Simplify[r7 . (Cos[ph] e[i] + Sin[ph] e[i + 8])] . Table[Subscript["e", k], {k, 0, 15}], {i, {1, 2, 4}}]];
Print["R7 R8 + R8 R7 = 0: ", r7 . r8 + r8 . r7 == 0 r7];
Print["=== Teil D ==="];
sig = (r7 . r8 - r8 . r7) . r15/2;
Print["Sigma diagonal: ", DiagonalMatrix[Diagonal[sig]] == sig, "; Diagonale: ", Diagonal[sig]];
