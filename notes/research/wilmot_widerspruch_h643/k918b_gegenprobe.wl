(* k918b, Gegenprobe zu Test H643 (Wolfram Language), unabhaengig von k918/k918c geschrieben:
   eigene Eingabe von Theta (Wilmot, Gleichung (9)) und der Tabellen 12, 13, eigener Aufbau der Wirkung auf 3-Formen.
   Ausgabe als Zeilen "WERT name = wert". Ein Block, fuer einen Aufruf mit 60 s Zeitgrenze. *)
ClearAll["Global`*"];
pr[n_, v_] := Print["WERT " <> n <> " = " <> ToString[v, InputForm]];
hx[c_] := FromDigits[c, 16];
thTxt = "+123 +145 -167 +189 -1AB -1CD +1EF +246 +257 +28A +29B -2CE -2DF +347 -356 +38B -39A -3CF +3DE +48C +49D +4AE +4BF +58D -59C +5AF -5BE +68E -69F -6AC +6BD +78F +79E -7AD -7BC";
th = ConstantArray[0, {15, 15, 15}];
Do[Module[{s = If[StringTake[t, 1] == "+", 1, -1], ix = hx /@ Characters[StringDrop[t, 1]]},
   Do[th[[Sequence @@ ix[[p]]]] = s Signature[p], {p, Permutations[{1, 2, 3}]}]], {t, StringSplit[thTxt]}];
trip = Subsets[Range[15], {3}]; pairs = Subsets[Range[15], {2}];
rot[{i_, j_}] := Module[{m = ConstantArray[0, {15, 15}]}, m[[j, i]] = 1; m[[i, j]] = -1; m];
act[x_] := Table[x[[All, t[[1]]]] . th[[All, t[[2]], t[[3]]]] + x[[All, t[[2]]]] . th[[t[[1]], All, t[[3]]]] +
    x[[All, t[[3]]]] . th[[t[[1]], t[[2]], All]], {t, trip}];
mm = Transpose[Table[act[rot[p]], {p, pairs}]];
derDim = 105 - MatrixRank[mm]; pr["b_dim_Der", derDim];
der = NullSpace[mm];
coord[x_] := Table[x[[p[[2]], p[[1]]]], {p, pairs}];
(* Tabellen wie gedruckt *)
t12 = "23 -45 AB -CD|-13 -46 -9B -CE|12 -47 9A -CF|-15 26 -9D AE|14 27 9C AF|-17 24 -9F AC|-16 -25 -9E -AD|45 67 CD EF|46 -57 CE -DF|47 56 CF DE|-26 37 -AE BF|27 36 AF BE|17 35 9F BD|25 -34 AD -BC|23 67 AB EF|-13 -57 -9B -DF|12 56 9A DE|-15 37 -9D BF|24 35 AC BD|-16 -34 -9E -BC|-14 36 -9C BE";
t13 = "12 47 -8B -DE|14 -27 8D -BE|17 24 8E BD|12 -56 -8B CF|-15 -26 8C BF|16 -25 -8F BC|13 -46 8A -DF|14 36 8D AF|16 -34 -8F AD|13 -57 8A -CE|-15 -37 8C AE|17 -35 8E -AC|23 45 -89 -EF|24 -35 8E -9F|25 34 -8F -9E|23 -67 -89 CD|-26 -37 -8C -9D|27 -36 8D -9C|45 -67 -89 AB|46 57 -8A -9B|47 -56 -8B 9A";
parse[s_] := Table[Table[With[{neg = StringTake[w, 1] == "-", u = StringReplace[w, "-" -> ""]},
     {If[neg, -1, 1], hx[StringTake[u, 1]], hx[StringTake[u, {2}]]}], {w, StringSplit[row]}], {row, StringSplit[s, "|"]}];
r12 = parse[t12]; r13 = parse[t13];
pat = {{1, 1, 1, 1}, {1, 1, -1, -1}, {1, -1, 1, -1}, {1, -1, -1, 1}};
var[row_, v_] := MapThread[{#1[[1]] #2, #1[[2]], #1[[3]]} &, {row, pat[[v]]}];
xm[row_] := Total[Table[t[[1]] rot[{t[[2]], t[[3]]}], {t, row}]];
isDer[row_] := AllTrue[act[xm[row]], # == 0 &];
k84 = Join[var[#, 1] & /@ r12, var[#, 1] & /@ r13, var[#, 2] & /@ r12, var[#, 2] & /@ r13];
pr["c1_anzahl_derivationen_in_K84", Count[k84, _?isDer]];
pr["c1_dim_span_T12_var1", MatrixRank[coord[xm[var[#, 1]]] & /@ r12]];
sk = coord[xm[#]] & /@ k84;
pr["c2_dim_span_K84", MatrixRank[sk]];
pr["c2_dim_K84_cap_Der", MatrixRank[sk] + 14 - MatrixRank[Join[sk, der]]];
(* B49 unter Annahme N *)
n12 = Characters["ABCDEFGHIJKLMNOPQRSTU"]; n13 = Characters["abcdefghijklmnopqrstu"];
el[c_, v_] := If[MemberQ[n12, c], var[r12[[First@FirstPosition[n12, c]]], v], var[r13[[First@FirstPosition[n13, c]]], v]];
u1 = el[#, 1] & /@ Characters["ABCDEFGHIJKLMN"];
w35 = Join[el[#, 2] & /@ Characters["ABCDHKM"], el[#, 1] & /@ Characters["abcdefgjmopqrstu"], el[#, 2] & /@ Characters["abcefghiklmn"]];
sb = coord[xm[#]] & /@ Join[u1, w35];
pr["c3_dim_span_B49", MatrixRank[sb]];
pr["c3_derivationen_in_PhiW", Count[w35, _?isDer]];
pr["c3_dim_B49_cap_Der", MatrixRank[sb] + 14 - MatrixRank[Join[sb, der]]];
(* Zurueckziehen von Theta mit G: Theta'(i,j,k) = Theta(G e_i, G e_j, G e_k) *)
pull[g_] := Module[{t = th, gt = Transpose[g]}, t = gt . t; t = Transpose[gt . Transpose[t, {2, 1, 3}], {2, 1, 3}];
   t = Transpose[gt . Transpose[t, {3, 2, 1}], {3, 2, 1}]; t];
(* psi: Drehung um +-120 Grad in den Ebenen (e_i, e_i e_8) *)
psi[sgn_] := Module[{g = IdentityMatrix[15], f, sg, c = -1/2, s = sgn Sqrt[3]/2},
   Do[f = First@FirstPosition[th[[i, 8]], x_ /; x != 0]; sg = th[[i, 8, f]];
    g[[i, i]] = c; g[[f, i]] = s sg; g[[i, f]] = -s sg; g[[f, f]] = c, {i, 7}]; g];
pr["d_psi_plus_erhaelt_Theta", Boole[AllTrue[Flatten[Simplify[pull[psi[1]] - th]], # === 0 &]]];
pr["d_psi_minus_erhaelt_Theta", Boole[AllTrue[Flatten[Simplify[pull[psi[-1]] - th]], # === 0 &]]];
(* Vierfach-90-Grad-Drehungen *)
r90[row_, d_] := Module[{g = IdentityMatrix[15]}, Do[With[{i = t[[2]], j = t[[3]], s = t[[1]] d},
     g[[i, i]] = 0; g[[j, j]] = 0; g[[j, i]] = s; g[[i, j]] = -s], {t, row}]; g];
cls[g_] := With[{t = pull[g]}, Which[t == th, "e1", Unitize[t] == Unitize[th], "e2", True, "e3"]];
both[row_] := {cls[r90[row, 1]], cls[r90[row, -1]]};
kw = both /@ w35; ku = both /@ u1;
pr["e_PhiW_e2_beide_Richtungen", Count[kw, {"e2", "e2"}]];
pr["e_PhiW_e1_beide_Richtungen", Count[kw, {"e1", "e1"}]];
pr["e_PhiU1_e1_beide_Richtungen", Count[ku, {"e1", "e1"}]];
kk = both /@ k84;
pr["e_anzahl_e1_in_K84", Count[kk, {"e1", "e1"}]];
pr["e_Tabelle13_var1_e2_beide_Richtungen", Count[kk[[22 ;; 42]], {"e2", "e2"}]];
pr["e_Tabelle12_var2_e2_beide_Richtungen", Count[kk[[43 ;; 63]], {"e2", "e2"}]];
pr["e_Tabelle13_var2_e2_beide_Richtungen", Count[kk[[64 ;; 84]], {"e2", "e2"}]];
(* Nachtrag k918c: alle vier Varianten *)
all = Flatten[Table[var[row, v], {v, 4}, {row, Join[r12, r13]}], 1];
sa = coord[xm[#]] & /@ all;
pr["n_elemente", Length[all]];
pr["dim_span_alle_Varianten", MatrixRank[sa]];
pr["anzahl_Derivationen_unter_168", Count[all, _?isDer]];
pr["dim_span168_cap_Der", MatrixRank[sa] + 14 - MatrixRank[Join[sa, der]]];
pr["alle_Paare_in_so7_plus_so8", Boole[AllTrue[Flatten[all, 1], (#[[2]] <= 7) == (#[[3]] <= 7) &]]];
ka = both /@ all;
pr["klasse_e1_e1", Count[ka, {"e1", "e1"}]]; pr["klasse_e2_e2", Count[ka, {"e2", "e2"}]];
fl = Table[With[{t = pull[r90[row, 1]]}, Count[Table[t[[Sequence @@ q]] != th[[Sequence @@ q]] && th[[Sequence @@ q]] != 0, {q, trip}], True]], {row, all}];
pr["elemente_mit_0_umgedrehten_Tripeln", Count[fl, 0]];
pr["elemente_mit_8_umgedrehten_Tripeln", Count[fl, 8]];
pr["elemente_mit_16_umgedrehten_Tripeln", Count[fl, 16]];
Do[pr["dim_span_Varianten_" <> StringJoin[ToString /@ cb], MatrixRank[Flatten[Table[coord[xm[var[row, v]]], {v, cb}, {row, Join[r12, r13]}], 1]]], {cb, {{1, 2}, {1, 3}, {1, 4}, {1, 2, 3}}}];
