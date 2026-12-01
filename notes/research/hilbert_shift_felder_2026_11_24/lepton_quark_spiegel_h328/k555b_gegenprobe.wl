(* k555b: Gegenprobe zu k555 (Test H328), Wolfram Language, exakt; eigenes Produkt, eigene Fassung der Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
g = -ll[8]/2 - rr[8];
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; k0 = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]];
pdir = DiagonalMatrix[Join[{0}, ConstantArray[1, 7], {0}, ConstantArray[1, 7]]];
j3 = ConstantArray[0, {16, 16}]; j3[[9, 1]] = 1; j3[[1, 9]] = 1; j3 = j3 + pdir . ll[8] . cc0 . pdir;
hn = {1, 8, 9, 16}; col = Complement[Range[16], hn]; fam = {7, 8, 15};
sg[a_, b_] := Which[a == b, 1, a == -b, -1, True, 0];
pat[psi_, x_, y_] := Table[sg[x[a] . psi[[All, hn]], psi . y[a][[All, hn]]], {a, fam}];
Print["=== Teil B ==="];
Print["J3 J3 = 1: ", j3 . j3 == id, "; J3 orthogonal: ", j3 . Transpose[j3] == id];
Do[Print["  ", z[[1]], ": Bloecke fest: ", z[[2]][[col, hn]] == ConstantArray[0, {12, 4}] && z[[2]][[hn, col]] == ConstantArray[0, {4, 12}],
   "; Z R_a Z^-1 = s R_a: ", Table[sg[z[[2]] . rr[a] . Inverse[z[[2]]], rr[a]], {a, fam}], "; = s L_a: ", Table[sg[z[[2]] . rr[a] . Inverse[z[[2]]], ll[a]], {a, fam}],
   "; Z G Z^-1 = s G: ", sg[z[[2]] . g . Inverse[z[[2]]], g]], {z, {{"C", cc0}, {"K0", k0}, {"J3", j3}}}];
Print["=== Teil A ==="];
cands = Flatten[Table[{{z[[1]], sd, c}, If[sd == "L", ll[c], rr[c]] . z[[2]]}, {z, {{"1", id}, {"C", cc0}, {"K0", k0}, {"J3", j3}}}, {sd, {"L", "R"}}, {c, col - 1}], 2];
info = Table[Module[{psi = cd[[2]], im}, im = psi[[All, hn]];
    {cd[[1]], im[[hn]] == ConstantArray[0, {4, 4}] && MatrixRank[im] == 4, pat[psi, rr, rr], pat[psi, ll, ll], pat[psi, rr, ll], Sort[Flatten[Position[Total[Abs[im], {2}], x_ /; x =!= 0]] - 1]}], {cd, cands}];
Print["Kandidaten: ", Length[cands], "; Bild 4-dim im farbigen Block bei allen: ", And @@ info[[All, 2]]];
Print["Tabelle {Z, Seite, R-R, L-L, R-L} -> Anzahl: ", Tally[{#[[1, 1]], #[[1, 2]], #[[3]], #[[4]], #[[5]]} & /@ info]];
mir = Select[info, FreeQ[#[[3]], 0] && Times @@ #[[3]] == -1 &];
Print["Spiegel (Produkt -1): ", Length[mir], "; Muster ", Tally[mir[[All, 3]]], "; Kandidaten mit Produkt +1: ", Length[Select[info, FreeQ[#[[3]], 0] && Times @@ #[[3]] == 1 &]]];
Print["Bildraeume (Traeger der Basis): ", Tally[mir[[All, 6]]]];
Print["ohne Z, je Bildraum: ", GatherBy[Select[mir, #[[1, 1]] == "1" &], Last][[All, All, 1]]];
Print["=== Teil C ==="];
hh = rr[8] . g;
Print["H = I G diagonal: ", hh == DiagonalMatrix[Diagonal[hh]], "; auf H_n ", InputForm[Diagonal[hh][[hn]]], "; farbig ", InputForm[Union[Diagonal[hh][[col]]]]];
psi = rr[1];
Print["Beispiel R(e1): G psi = -1/3 psi G auf dem Kern: ", g . psi[[All, {1, 9}]] == -psi . g[[All, {1, 9}]]/3, "; G psi = -psi G auf (e7, e15): ", g . psi[[All, {8, 16}]] == -psi . g[[All, {8, 16}]]];
Print["I psi = -psi I auf H_n fuer alle R(e_c): ", And @@ Table[rr[8] . rr[c][[All, hn]] == -rr[c] . rr[8][[All, hn]], {c, col - 1}],
  "; I psi = +psi I fuer alle R(e_c) C: ", And @@ Table[rr[8] . (rr[c] . cc0)[[All, hn]] == (rr[c] . cc0) . rr[8][[All, hn]], {c, col - 1}]];
Print["Kernanteil des Bildes null fuer alle R(e_c): ", And @@ Table[rr[c][[{1, 9}, hn]] == ConstantArray[0, {2, 4}], {c, col - 1}]];
Print["=== Teil D ==="];
ss[t_] := MatrixExp[t g];
Do[Module[{a = Simplify[(ss[t] . rr[7] . ss[-t])[[ix, ix]]]},
   Print["  Raum ", ix - 1, ": w = +1: ", TrueQ[Simplify[a - (Cos[t] rr[7][[ix, ix]] + Sin[t] rr[15][[ix, ix]])] == ConstantArray[0, {4, 4}]],
    "; w = -2: ", TrueQ[Simplify[a - (Cos[2 t] rr[7][[ix, ix]] - Sin[2 t] rr[15][[ix, ix]])] == ConstantArray[0, {4, 4}]]]],
  {ix, {hn, {2, 7, 10, 15}, {3, 6, 11, 14}, {4, 5, 12, 13}}}];
