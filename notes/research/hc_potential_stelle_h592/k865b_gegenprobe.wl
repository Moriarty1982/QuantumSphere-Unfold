(* k865b: Wolfram-Gegenprobe zu H592b und Kontrolle H562 (so ausgefuehrt ueber WolframLanguageEvaluator am 14.12.2026).
   Eigene Herleitung: L2 aus den komplexen Feldern da = x1 + I x2, db = x3 + I x4 mit
   L2 = |(dt+I w)d|^2 - |(dx - I k0)d|^2 - 2 eta f^2 (Re db - Re da)^2, ebene Welle, Zustandsraummatrix, JordanDecomposition.
   Hinweis: eta -> g/2 ohne f -> 1, die Eigenwerte tragen daher f (g_eff = g f^2); Jordan-Zahlen sind davon unabhaengig. *)
ClearAll["Global`*"];
cx[z_] := ComplexExpand[z Conjugate[z]];
L2 = cx[(v1 + I v2) + I w (x1 + I x2)] + cx[(v3 + I v4) + I w (x3 + I x4)] - cx[(w1 + I w2) - I k0 (x1 + I x2)] - cx[(w3 + I w4) - I k0 (x3 + I x4)] - 2 eta f^2 (x3 - x1)^2;
xv = {x1, x2, x3, x4}; vv = {v1, v2, v3, v4}; wv = {w1, w2, w3, w4};
xi = Array[s, 4];
sub = Join[Thread[xv -> xi], Thread[vv -> I Om xi], Thread[wv -> -I k xi]];
ELv = Table[D[L2, xv[[i]]] - I Om D[L2, vv[[i]]] + I k D[L2, wv[[i]]], {i, 4}] /. sub;
Mm = Table[Coefficient[ELv[[i]], s[j]], {i, 4}, {j, 4}] // Simplify;
Print["Fall I: ", Factor[Det[Mm /. {w -> 0, k0 -> 0}] /. eta -> g/(2 f^2)]];
Print["Fall II: ", Factor[Det[Mm /. {k0 -> w}] /. eta -> g/(2 f^2)]];
Print["Fall III: ", Factor[Det[Mm /. {k0 -> -w}] /. eta -> g/(2 f^2)]];
comp[Mat_] := Module[{A2, A1, A0}, A2 = Map[Coefficient[#, Om, 2] &, Mat, {2}]; A1 = Map[Coefficient[#, Om, 1] &, Mat, {2}]; A0 = Map[Coefficient[#, Om, 0] &, Mat, {2}]; ArrayFlatten[{{ConstantArray[0, {4, 4}], IdentityMatrix[4]}, {-Inverse[A2] . A0, -Inverse[A2] . A1}}]];
jord[wq_, k0q_, kq_, gq_] := Module[{Mat, CC, J}, Mat = Expand[(Mm /. {w -> wq, k0 -> k0q, k -> kq}) /. eta -> gq/2]; CC = comp[Mat]; J = JordanDecomposition[CC][[2]]; {Sort[Diagonal[J]], Count[Diagonal[J, 1], 1]}];
Print["Fall II w=1 g=2 (k: Eigenwerte, Zahl der Jordan-Einsen)"];
Do[Print["  k=", kq, ": ", jord[1, 1, kq, 2]], {kq, {0, 1, -1, 3/2, 1/3, 5}}];
Print["Fall III"]; Do[Print["  k=", kq, ": ", jord[1, -1, kq, 2]], {kq, {0, 1, -1, 3/2}}];
Print["Fall I"]; Do[Print["  k=", kq, ": ", jord[0, 0, kq, 2]], {kq, {0, 3/2}}];
Print["g=0 Fall II"]; Do[Print["  k=", kq, ": ", jord[1, 1, kq, 0]], {kq, {0, 1}}];
cub = (ss - 2 k) (ss^2 - 4 w^2) - 2 g ss;
Print["Disc: ", Factor[Discriminant[cub, ss]]];
Lc[sT_] := 1/2 (v1^2 - w1^2) + sT 1/2 (v2^2 - w2^2) - 1/2 m^2 (x1 + x2)^2;
mc[sT_] := Module[{L = Lc[sT], ys = {x1, x2}, vs = {v1, v2}, ws = {w1, w2}, sb}, sb = Join[Thread[ys -> Array[r, 2]], Thread[vs -> I Om Array[r, 2]], Thread[ws -> -I k Array[r, 2]]]; Table[Coefficient[(D[L, ys[[i]]] - I Om D[L, vs[[i]]] + I k D[L, ws[[i]]]) /. sb, r[j]], {i, 2}, {j, 2}]];
Do[Module[{Mat, A2, A1, A0, CC, J}, Mat = Expand[mc[sT] /. {m -> 1}]; A2 = Map[Coefficient[#, Om, 2] &, Mat, {2}]; A1 = Map[Coefficient[#, Om, 1] &, Mat, {2}]; A0 = Map[Coefficient[#, Om, 0] &, Mat, {2}]; CC = ArrayFlatten[{{0 IdentityMatrix[2], IdentityMatrix[2]}, {-Inverse[A2] . A0, -Inverse[A2] . A1}}] /. k -> 3/2; J = JordanDecomposition[CC][[2]]; Print["Kontrolle sT=", sT, ": Eigenwerte ", Diagonal[J], " Superdiag ", Diagonal[J, 1], " detM ", Factor[Det[mc[sT]]]]], {sT, {-1, 1}}];
