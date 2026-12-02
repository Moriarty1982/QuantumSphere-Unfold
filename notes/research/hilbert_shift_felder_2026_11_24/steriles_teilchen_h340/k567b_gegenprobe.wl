(* k567b (H340): unabhaengige Gegenprobe in Wolfram Language, exakt. Eigenes Cayley-Dickson-Produkt; Kopien wie k323 (Ladungsachse e7 je Kopie). *)
cj[x_] := Join[{First[x]}, -Rest[x]];
cd[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, Return[x y]]; h = n/2;
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[cd[a, c] - cd[cj[d], b], cd[d, a] + cd[b, cj[c]]]];
ev[i_] := UnitVector[16, i + 1];
TT = Table[cd[ev[i], ev[j]], {i, 0, 15}, {j, 0, 15}];
mul[x_, y_] := Sum[x[[i]] y[[j]] TT[[i, j]], {i, 16}, {j, 16}];
Lop[x_] := Transpose[Table[mul[x, ev[j]], {j, 0, 15}]]; Rop[x_] := Transpose[Table[mul[ev[j], x], {j, 0, 15}]];
f = Table[{Cos[t], Sin[t]}, {t, {0, 2 Pi/3, 4 Pi/3}}];
uk = Table[Normal[SparseArray[{8 -> f[[k, 1]], 16 -> f[[k, 2]]}, 16]], {k, 3}];   (* e7 (x) f_k *)
Qk = Table[IdentityMatrix[16]/2 - I/6 Lop[uk[[k]]] - I/3 Rop[uk[[k]]], {k, 3}];
Gm = -Lop[ev[8]]/2 - Rop[ev[8]];
sing = {ev[0], ev[7], ev[8], ev[15]};
Print["Q_k e8 = ", Table[Simplify[Qk[[k]] . ev[8]] . Range[0, 15], {k, 3}], "   (als Gewichte an Index; Komponenten:)"];
Print["Q_k e8 Komponenten (e7, e8, e15): ", Table[Simplify[(Qk[[k]] . ev[8])[[{8, 9, 16}]]], {k, 3}]];
Print["gemeinsamer Kern ker Q0 ∩ ker Q1 ∩ ker Q2: Dimension ", Length[NullSpace[Join @@ Qk]]];
Print["Q_k auf span(e0,e7,e8,e15): Eigenwerte ", Table[Eigenvalues[Simplify[Table[sing[[a]] . Qk[[k]] . sing[[b]], {a, 4}, {b, 4}]]], {k, 3}]];
Print["Leck von Q_k aus dem Leptonblock: ", Table[Simplify[Norm[Flatten[Table[(Qk[[k]] . s)[[Complement[Range[16], {1, 8, 9, 16}]]], {s, sing}]]]], {k, 3}]];
nu = Table[Module[{B4 = Table[sing[[a]] . Qk[[k]] . sing[[b]], {a, 4}, {b, 4}], v}, v = First[NullSpace[Simplify[B4]]]; Simplify[v . sing/Norm[v]]], {k, 3}];
Print["nu_k = ", nu];
Print["|<nu_a|nu_b>| = ", Simplify[Table[Abs[Conjugate[nu[[a]]] . nu[[b]]], {a, 3}, {b, 3}]]];
Print["<nu_k|e8> = ", Simplify[Conjugate[#] . ev[8] & /@ nu]];
Print["G e8 = ", Gm . ev[8], ";  G e0 = ", Gm . ev[0]];
Print["|<nu_k|G|e8>| = ", Simplify[Abs[Conjugate[#] . (Gm . ev[8])] & /@ nu], ";  |<nu_k|L(e8)|e8>| = ", Simplify[Abs[Conjugate[#] . (Lop[ev[8]] . ev[8])] & /@ nu]];
mD = Array[d, {3, 1}];
Print["Seesaw ein Singulett: Rang von mD.Transpose[mD] (symbolisch) = ", MatrixRank[mD . Transpose[mD]], ";  Determinante = ", Det[mD . Transpose[mD]]];
mD2 = Array[d2, {3, 2}];
Print["Seesaw zwei Singuletts: Determinante = ", Simplify[Det[mD2 . DiagonalMatrix[{1/M1, 1/M2}] . Transpose[mD2]]]];
