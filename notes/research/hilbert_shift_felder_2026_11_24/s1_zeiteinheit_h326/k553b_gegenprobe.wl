(* k553b: Gegenprobe zu k553 (Test H326), Wolfram Language, exakt; eigenes Produkt, eigene Fassung aller Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
lm[a_] := Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rm[a_] := Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]];
Do[ll[a] = lm[a]; rr[a] = rm[a]; tt[a] = -ll[a] . rr[a], {a, 1, 15}];
g = -ll[8]/2 - rr[8];
hn = {1, 8, 9, 16}; col = Complement[Range[16], hn];
bl[m_, ix_] := m[[ix, ix]]; cm[x_, y_] := x . y - y . x;
Print["=== Teil B ==="];
Print["T_a = diag(+1 auf 1 und e_a, -1 sonst) fuer a = 1..15: ", And @@ Table[tt[a] == DiagonalMatrix[Table[If[k == 1 || k == a + 1, 1, -1], {k, 16}]], {a, 1, 15}]];
sig = cm[rr[7], rr[8]] . rr[15]/2;
Print["Sigma (aus [R7,R8] = -2 Sigma R15) diagonal: ", sig == DiagonalMatrix[Diagonal[sig]], "; Leptonblock ", Union[Diagonal[sig][[hn]]], ", farbig ", Union[Diagonal[sig][[col]]]];
Print["Sigma = T7 T8 T15: ", sig == tt[7] . tt[8] . tt[15]];
Print["[L7,L8] = +2 Sigma L15: ", cm[ll[7], ll[8]] == 2 sig . ll[15]];
trip = Flatten[Table[Module[{v = mul[ee[[a + 1]], ee[[b + 1]]], c}, c = First[Flatten[Position[Abs[v], 1]]] - 1; If[c > b, {{a, b, c, v[[c + 1]]}}, {}]], {a, 1, 15}, {b, a + 1, 15}], 2];
cls[{a_, b_, c_, s_}] := Module[{sg = s cm[rr[a], rr[b]] . rr[c]/2}, Which[sg =!= DiagonalMatrix[Diagonal[sg]] || Union[Abs[Diagonal[sg]]] =!= {1}, "keinVorzeichen", sg == tt[a] . tt[b] . tt[c], "gleich", True, "ungleich"]];
res = {#, cls[#]} & /@ trip;
Print["Tripel: ", Length[trip], "; ", Tally[res[[All, 2]]]];
Print["gleich: ", Select[res, #[[2]] == "gleich" &][[All, 1, ;; 3]]];
Print["Vorzeichenoperator, aber ungleich T T T: ", Select[res, #[[2]] == "ungleich" &][[All, 1, ;; 3]]];
Print["=== Teil C ==="];
Do[Module[{ix = blk[[2]], gb, ib, hb},
   gb = bl[g, ix]; ib = bl[rr[8], ix]; hb = ib . gb;
   Print[blk[[1]], ": G = -R8 H mit H = R8 G symmetrisch: ", hb == Transpose[hb], ", Eigenwerte ", Union[Eigenvalues[hb]], "; L8 = +R8: ", bl[ll[8], ix] == ib, ", L8 = -R8: ", bl[ll[8], ix] == -ib];
   Do[Module[{x, lam, ok},
      x = MapThread[bl[If[#1 == "L", ll[#2], rr[#2]], ix] &, {sd, {7, 8, 15}}];
      lam = Table[Module[{c = cm[x[[p[[1]]]], x[[p[[2]]]]], y = x[[p[[3]]]], l}, l = Tr[Transpose[c] . y]/Tr[Transpose[y] . y]; {l, c == l y}], {p, {{1, 2, 3}, {2, 3, 1}, {3, 1, 2}}}];
      ok = And @@ lam[[All, 2]] && Length[Union[lam[[All, 1]]]] == 1 && lam[[1, 1]] =!= 0;
      Print["  ", sd, ": lambda ", lam[[All, 1]], If[ok, " schliesst", " schliesst nicht"], "; X8 = ", Which[x[[2]] == ib, "+I", x[[2]] == -ib, "-I", True, "nicht +-I"]]],
    {sd, Tuples[{"L", "R"}, 3]}]], {blk, {{"Leptonblock", hn}, {"farbig", col}}}];
Print["=== Teil D ==="];
ss[t_] := MatrixExp[t g];
Do[Module[{ix = blk[[2]], a},
   a = Simplify[bl[ss[t] . rr[7] . ss[-t], ix]];
   Print[blk[[1]], ": S R7 S^-1 = cos(w t) R7 + sin(w t) R15 mit w = -2: ", Simplify[a - (Cos[2 t] bl[rr[7], ix] - Sin[2 t] bl[rr[15], ix])] == 0 a, "; mit w = +1: ", Simplify[a - (Cos[t] bl[rr[7], ix] + Sin[t] bl[rr[15], ix])] == 0 a]],
  {blk, {{"Leptonblock", hn}, {"farbig", col}}}];
barg[gs_] := Module[{ps}, ps = Table[Module[{j = I gg/2, n = Length[gg]}, (IdentityMatrix[n]/2 + j)], {gg, gs}]; Simplify[Tr[ps[[1]] . ps[[2]] . ps[[3]]]/Tr[ps[[1]]]]];
Print["Bargmann (Projektor P = 1/2 + J, J = i R/2): Leptonblock ", barg[bl[rr[#], hn] & /@ {7, 8, 15}], ", farbig ", barg[bl[rr[#], col] & /@ {7, 8, 15}]];
Print["=== Teil E ==="];
uu[ph_, i_] := Cos[ph] ee[[i + 1]] + Sin[ph] ee[[i + 9]];
Print["S(t) u(ph, e_i) = u(ph - t/2, e_i) fuer i = 1..7: ", Table[Simplify[ss[t] . uu[ph, i] - uu[ph - t/2, i]] == ConstantArray[0, 16], {i, 7}]];
Print["I R7 = k R15: Leptonblock k = ", Which[bl[rr[8] . rr[7], hn] == bl[rr[15], hn], 1, bl[rr[8] . rr[7], hn] == -bl[rr[15], hn], -1, True, "?"], ", farbig k = ", Which[bl[rr[8] . rr[7], col] == bl[rr[15], col], 1, bl[rr[8] . rr[7], col] == -bl[rr[15], col], -1, True, "?"]];
