(* k563b: Gegenprobe zu k563 (Test H336), Wolfram Language, exakt und symbolisch; eigenes Produkt, eigene Fassung der Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
g = -ll[8]/2 - rr[8];
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
psi = id; Do[psi[[i + 1, i + 1]] = -1/2; psi[[i + 1, i + 9]] = -Sqrt[3]/2; psi[[i + 9, i + 1]] = Sqrt[3]/2; psi[[i + 9, i + 9]] = -1/2, {i, 1, 7}];
ss[t_] := MatrixExp[t g];
xx[m_, k_] := Simplify[MatrixPower[psi, k] . ss[m Pi/3] . cc0];
hn = {1, 8, 9, 16}; col = Complement[Range[16], hn];
vv = {{2, 7, 10, 15}, {3, 6, 11, 14}, {4, 5, 12, 13}};
wahl = {{1, 1}, {3, 0}, {3, 1}, {3, 2}, {5, 2}};
Print["=== Teil A ==="];
symb[n_] := Flatten[Table[Module[{m = ConstantArray[0, {n, n}]}, m[[i, j]] = 1; m[[j, i]] = 1; m], {i, n}, {j, i, n}], 1];
invf[ix_] := Module[{p = psi[[ix, ix]], b = symb[Length[ix]], ns}, ns = NullSpace[Transpose[Table[Flatten[Simplify[Transpose[p] . m . p - m]], {m, b}]]]; Table[v . b, {v, ns}]];
Do[Module[{f = invf[ix[[2]]], p = psi[[ix[[2]], ix[[2]]]], act, same, cact, ev},
   act[w_] := Module[{x = (xx @@ w)[[ix[[2]], ix[[2]]]]}, Table[Simplify[Transpose[x] . m . x], {m, f}]];
   same = And @@ Table[act[w] == act[wahl[[1]]], {w, Rest[wahl]}];
   cact = Table[cc0[[ix[[2]], ix[[2]]]] . m . cc0[[ix[[2]], ix[[2]]]], {m, f}];
   ev = Eigenvalues[Transpose[LinearSolve[Transpose[Flatten /@ f], #] & /@ (Flatten /@ cact)]];
   Print["  ", ix[[1]], ": psi-feste Vektoren dim ", Length[NullSpace[p - IdentityMatrix[Length[p]]]], "; psi-feste quadratische Formen dim ", Length[f],
    "; fuenf Tausche wirken gleich: ", same, "; = C allein: ", act[wahl[[1]]] == cact, "; gerade/ungerade: ", Count[ev, 1], "/", Count[ev, -1]]],
  {ix, {{"V1", vv[[1]]}, {"V2", vv[[2]]}, {"V3", vv[[3]]}, {"farbiger Block", col}}}];
Print["=== Teil B: Produkt, symbolisch ==="];
vec[ix_, s_] := Module[{v = ConstantArray[0, 16]}, Do[v[[ix[[i]]]] = s[i], {i, 4}]; v];
Do[Module[{a = vec[vv[[c]], aa], b = vec[vv[[c]], bb], x}, x = Expand[mul[a, b]];
   Print["  V", c, " x V", c, ": farbiger Teil null: ", x[[col]] == ConstantArray[0, 12], "; Re(a b) = -<a,b>: ", Expand[x[[1]] + a . b] == 0,
    "; |a b|^2 = |a|^2 |b|^2: ", Expand[x . x - (a . a) (b . b)] == 0]], {c, 3}];
Module[{a = vec[vv[[1]], aa], b = vec[vv[[2]], bb], x}, x = Expand[mul[a, b]];
  Print["  V1 x V2: liegt ganz in V3: ", x[[Complement[Range[16], vv[[3]]]]] == ConstantArray[0, 12]]];
Module[{a = vec[vv[[1]], aa], b = vec[vv[[1]], bb], x, y}, x = Expand[mul[a, b]]; y = Expand[mul[psi . a, psi . b]];
  Print["  psi: Kernteil (1, e8) von a b fest: ", Simplify[x[[{1, 9}]] - y[[{1, 9}]]] == {0, 0}, "; |Richtungsteil|^2 fest: ", Simplify[x[[8]]^2 + x[[16]]^2 - y[[8]]^2 - y[[16]]^2] == 0]];
Print["=== Teil C: tauschfeste Felder, symbolisch in al, be ==="];
p0 = DiagonalMatrix[Table[If[MemberQ[hn, i], 1, 0], {i, 16}]];
qs0 = id/2 - I/6 ll[7] - I/3 rr[7];
ev3 = Select[Eigensystem[qs0[[2 ;; 7, 2 ;; 7]]] // Transpose, #[[1]] == 2/3 &][[All, 2]];
v3 = Table[PadRight[PadLeft[v, 7], 16], {v, ev3}]; v3 = Join[v3, (psi . #) & /@ v3, (psi . psi . #) & /@ v3];
onb = Orthogonalize[v3, Conjugate[#1] . #2 &]; p3 = Simplify[Total[Outer[Times, #, Conjugate[#]] & /@ onb]];
qs = Simplify[p0 . (id/2 - I/2 ll[8]) . p0 + 2/3 p3 + 1/3 (id - p0 - p3)];
Do[Module[{x = xx @@ w, ix = vv[[c]], ns, f1, f2, jc, a, b, pr, s12},
   ns = Orthogonalize[NullSpace[Simplify[x[[ix, ix]] - IdentityMatrix[4]]]];
   f1 = ConstantArray[0, 16]; f2 = f1; f1[[ix]] = ns[[1]]; f2[[ix]] = ns[[2]];
   jc = Simplify[6 (qs[[ix, ix]] - IdentityMatrix[4]/2)/I];
   s12 = Simplify[ns[[2]] . jc . ns[[1]]];
   a = Cos[al] f1 + Sin[al] f2; b = Cos[be] f1 + Sin[be] f2;
   pr = FullSimplify[mul[a, b]];
   Print[OutputForm[StringJoin["  X", ToString[w], ", V", ToString[c], ": dim fester Raum ", ToString[Length[ns]], "; f2 = ", ToString[s12], " Jc f1; Re(a b) + Cos[al - be] = ", ToString[FullSimplify[pr[[1]] + Cos[al - be]], InputForm],
    "; e8-Teil = ", ToString[pr[[9]], InputForm], "; farbig null: ", ToString[pr[[col]] == ConstantArray[0, 12]], "; Richtung (e7, e15) / Sin[be - al] = ", ToString[FullSimplify[{pr[[8]], pr[[16]]}/Sin[be - al]], InputForm]]]]],
  {w, wahl}, {c, 3}];
Print[OutputForm[StringJoin["  => K_q = 1/3 + Tan[chi]^2/6 mit chi = be - al; K = 2/3, 3/4, 8/9 <-> tan^2 chi = ", ToString[Table[6 (k - 1/3), {k, {2/3, 3/4, 8/9}}], InputForm], ", cos^2 chi = ", ToString[Table[1/(6 k - 1), {k, {2/3, 3/4, 8/9}}], InputForm]]]];
