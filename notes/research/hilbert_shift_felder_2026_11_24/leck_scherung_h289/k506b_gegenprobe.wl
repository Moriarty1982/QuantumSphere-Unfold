(* H289 (k506b): Gegenprobe zur Erkundung der Leck-Scherung, exakt. Eigener Aufbau des Wandprodukts.
   Vorab-Notiz: Vorab_H289_Leck_Scherung.md. Die Datei besteht aus einem Kopf und zwei Teilen; im Cloud-Kern (zustandslos)
   wurden Kopf + Teil 1 und Kopf + Teil 2 je in einem Aufruf ausgewertet. Mit wolframscript laeuft die ganze Datei am Stueck.
   Ausgabe: k506b_out.txt *)

(* ---------------- Kopf ---------------- *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Module[{y = -x}, y[[1]] = x[[1]]; y];
(* (a,b)(c,d) = (a c + g conj(d) b, d a + b conj(c)); gs: Vorzeichen je Wand, innerste zuerst *)
mulg[x_, y_, gs_] := If[Length[x] == 1, x*y,
   Module[{h = Length[x]/2, a, b, c, d, in = Most[gs], g = Last[gs]},
    a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mulg[a, c, in] + g*mulg[cj[d], b, in], mulg[d, a, in] + mulg[b, cj[c], in]]]];
tens[gs_] := Module[{n = 2^Length[gs], id}, id = IdentityMatrix[n]; Table[mulg[id[[i]], id[[j]], gs], {i, n}, {j, n}]];
lm[u_, T_] := Transpose[u . T];
rm[u_, T_] := Transpose[Transpose[T, {2, 1, 3}] // (u . # &)];
jtyp[m_] := Module[{r = {Length[m]}, p = IdentityMatrix[Length[m]], k = 0}, While[Last[r] > 0 && k < 6, p = p . m; AppendTo[r, MatrixRank[p]]; k++]; r];
g4 = {-1, -1, -1, -1}; T4 = tens[g4]; ee[i_] := UnitVector[16, i + 1];
cand = Flatten[Table[{a, b, s}, {a, 1, 15}, {b, a + 1, 15}, {s, {1, -1}}], 2];
zd = Select[cand, MatrixRank[lm[ee[#[[1]]] + #[[3]] ee[#[[2]]], T4]] < 16 &];
vv[t_] := ee[t[[1]]] + t[[3]] ee[t[[2]]];            (* N = 2 *)
LL = Association[# -> lm[vv[#], T4] & /@ zd];
paare = Select[Tuples[zd, 2], AllTrue[LL[#[[1]]] . vv[#[[2]]], # == 0 &] &];
MM[{p_, q_}] := LL[p] . LL[q]/2;                     (* Normierung N(x) = N(y) = 1 *)
jj = Module[{m = ConstantArray[0, {16, 16}]}, Do[m[[9 + i, 1 + i]] = 1; m[[1 + i, 9 + i]] = -1, {i, 1, 7}]; m];
pr["H289 (k506b) Gegenprobe, exakt"];
pr["Basis-Nullteiler: ", Length[zd], " (alle mit a in 1..7, b in 9..15, b != a+8: ", AllTrue[zd, #[[1]] < 8 < #[[2]] && #[[2]] != #[[1]] + 8 &], "); Paare mit x y = 0: ", Length[paare]];

(* ---------------- Teil 1: die Scherungen in S ---------------- *)
ms = MM /@ paare;
pr["Teil 1"];
pr["A0 M^T = L_y L_x fuer alle: ", AllTrue[paare, Transpose[MM[#]] == MM[Reverse[#]] &]];
pr["A1 Eigenwerte von M^T M (Quadrate der Singulaerwerte), Tally ueber alle Paare: ", Tally[Sort[Eigenvalues[Transpose[#] . #]] & /@ ms]];
pr["   Eigenwerte von (M^2)^T M^2: ", Tally[Sort[Eigenvalues[Transpose[# . #] . (# . #)]] & /@ ms]];
pr["A2 [[M, M^T], M] = 2 M fuer alle: ", AllTrue[ms, Module[{h = # . Transpose[#] - Transpose[#] . #}, h . # - # . h == 2 #] &]];
pr["   Raenge von M, M^2, M^3 (Tally): ", Tally[Rest[jtyp[#]] & /@ ms]];
pr["   Eigenwerte von H = [M, M^T] (Tally): ", Tally[Sort[Eigenvalues[# . Transpose[#] - Transpose[#] . #]] & /@ ms]];
pr["A3 M verschwindet auf span(1, e8) und bildet nicht dorthin ab: ", AllTrue[ms, (#[[All, {1, 9}]] // Flatten // Union) == {0} && (#[[{1, 9}]] // Flatten // Union) == {0} &]];
pr["   Casimir H^2/4 + (M M^T + M^T M)/2, Eigenwerte (Tally): ", Tally[Sort[Eigenvalues[(# . Transpose[#] - Transpose[#] . #) . (# . Transpose[#] - Transpose[#] . #)/4 + (# . Transpose[#] + Transpose[#] . #)/2]] & /@ ms]];
pr["A4 tr(M^2) = 0 fuer alle: ", AllTrue[ms, Tr[# . #] == 0 &]];
pr["D1 M^2: Rang, Rang des Quadrats (Tally): ", Tally[{MatrixRank[# . #], MatrixRank[# . # . # . #]} & /@ ms]];
pr["D2 L_x L_y L_x: ", Tally[Module[{m = LL[#[[1]]] . LL[#[[2]]] . LL[#[[1]]]}, {MatrixRank[m], MatrixRank[m . m]}] & /@ paare]];
pr["D3 M + M^T: ", Tally[Module[{m = # + Transpose[#]}, {MatrixRank[m], MatrixRank[m . m]}] & /@ ms]];
RR = Association[# -> rm[vv[#], T4] & /@ zd];
pr["   Kontrolle R: R_x z = z x am Beispiel: ", rm[vv[{1, 10, 1}], T4] . ee[5] == mulg[ee[5], vv[{1, 10, 1}], g4]];
pr["D5a R_x R_y: ", Tally[Module[{m = RR[#[[1]]] . RR[#[[2]]]}, Rest[jtyp[m]]] & /@ paare]];
pr["D5b L_x L_y R_x R_y: ", Tally[Module[{m = LL[#[[1]]] . LL[#[[2]]] . RR[#[[1]]] . RR[#[[2]]]}, {MatrixRank[m], MatrixRank[m . m]}] & /@ paare]];
pr["E1 N = M^2: N N^T N = 4 N fuer alle: ", AllTrue[ms, Module[{n = # . #}, n . Transpose[n] . n == 4 n] &]];
m0 = MM[{{1, 10, 1}, {4, 15, -1}}]; n0 = m0 . m0; np = n0/2; nm = Transpose[n0]/2; eins = np . nm + nm . np;
pr["   Wandalgebra am Beispiel: j = n+n- - n-n+, i = n+ - n-, k = n+ + n-: j^2 = 1': ", (np . nm - nm . np) . (np . nm - nm . np) == eins, ", i^2 = -1': ", (np - nm) . (np - nm) == -eins, ", k^2 = 1': ", (np + nm) . (np + nm) == eins, ", i j + j i = 0: ", (np - nm) . (np . nm - nm . np) + (np . nm - nm . np) . (np - nm) == 0 eins, ", Rang von 1': ", MatrixRank[eins]];
pr["N1 [J, M] = 0 fuer alle: ", AllTrue[ms, jj . # == # . jj &], "; tr(J M) = 0: ", AllTrue[ms, Tr[jj . #] == 0 &], "; verschiedene Abbildungen: ", Length[Union[ms]], "; Rang der linearen Huelle: ", MatrixRank[Flatten /@ ms]];
pr["   L_e8 = -J und R_e8 = +J auf den 14 Richtungen: ", Module[{pi = DiagonalMatrix[Join[{0}, ConstantArray[1, 7], {0}, ConstantArray[1, 7]]]}, lm[ee[8], T4] . pi == -jj && rm[ee[8], T4] . pi == jj]];
(* Lie-Abschluss einer Komponente (Index-XOR 11) *)
komp = Select[paare, BitXor[#[[1, 1]], #[[1, 2]]] == 11 &];
basis[rows_] := Select[RowReduce[rows], AnyTrue[#, # != 0 &] &];
gen = basis[Flatten /@ (MM /@ komp)]; genM = ArrayReshape[#, {16, 16}] & /@ gen;
bb = gen; dims = {Length[bb]};
While[True, bM = ArrayReshape[#, {16, 16}] & /@ bb;
  neu = Flatten[Table[Flatten[g . b - b . g], {g, genM}, {b, bM}], 1];
  b2 = basis[Join[bb, neu]]; AppendTo[dims, Length[b2]];
  If[Length[b2] == Length[bb], Break[]]; bb = b2];
pr["N2 Lie-Abschluss der 48 Scherungen einer Komponente (", Length[komp], " Paare): Dimensionen je Schritt ", dims, "; alle Elemente vertauschen mit J: ", AllTrue[ArrayReshape[#, {16, 16}] & /@ bb, jj . # == # . jj &], "; komplex spurfrei: ", AllTrue[ArrayReshape[#, {16, 16}] & /@ bb, Tr[#] == 0 && Tr[jj . #] == 0 &]];
pr["   Rang zusammen mit allen 336 Scherungen: ", MatrixRank[Join[bb, Flatten /@ ms]], " (sl(7, C): 96)"];
(* E2 symbolisch *)
Module[{x, y, tt, t},
  x = ee[1] + t ee[10]; y = ee[4] - t ee[15];
  tt = lm[x, T4] . lm[y, T4] - lm[mulg[x, y, g4], T4];
  pr["E2 symbolisch: -tr(T^2) = ", Factor[-Tr[tt . tt]], "; ||T||^2 = ", Expand[Tr[Transpose[tt] . tt]], "; ||x y||^2 = ", Factor[mulg[x, y, g4] . mulg[x, y, g4]]];
  pr["   q(t) = ", Simplify[-Tr[tt . tt]/Tr[Transpose[tt] . tt]], "; q'(1) = ", D[Simplify[-Tr[tt . tt]/Tr[Transpose[tt] . tt]], t] /. t -> 1, "; q''(1) = ", D[Simplify[-Tr[tt . tt]/Tr[Transpose[tt] . tt]], {t, 2}] /. t -> 1]];
(* F1 symbolisch *)
Module[{ph, psi, x, y, xp, yp, m},
  psi = IdentityMatrix[16]; Do[psi[[1 + i, 1 + i]] = Cos[ph]; psi[[1 + i, 9 + i]] = -Sin[ph]; psi[[9 + i, 1 + i]] = Sin[ph]; psi[[9 + i, 9 + i]] = Cos[ph], {i, 1, 7}];
  x = vv[{1, 10, 1}]; y = vv[{4, 15, -1}]; xp = psi . x; yp = psi . y; m = lm[x, T4] . lm[y, T4];
  pr["F1 symbolisch in phi: psi(x) psi(y) = 0: ", Union[Simplify[mulg[xp, yp, g4]]] == {0}, "; L_psi(x) L_psi(y) = M: ", Union[Flatten[Simplify[lm[xp, T4] . lm[yp, T4] - m]]] == {0}, "; psi M psi^T = M: ", Union[Flatten[Simplify[psi . m . Transpose[psi] - m]]] == {0}]];
(* F2 symbolisch *)
Module[{th, u, a, tt},
  u = Table[Cos[th] ee[i] + Sin[th] ee[8 + i], {i, 1, 7}];
  a = Sum[tt = lm[u[[i]], T4] . lm[u[[k]], T4] - lm[mulg[u[[i]], u[[k]], g4], T4]; {Tr[Transpose[tt] . tt], Tr[tt . tt]}, {i, 7}, {k, 7}];
  pr["F2 symbolisch in theta: Assoziator-Energie A(theta) = ", Simplify[a[[1]]], "; Summe tr(T^2) = ", Simplify[a[[2]]]]];
(* N3 *)
pr["N3 Bild von M^2 am Beispiel aufgespannt von: ", basis[Transpose[n0]], "; w = e6 + e13: w y = 0: ", Union[mulg[ee[6] + ee[13], vv[{4, 15, -1}], g4]] == {0}, ", w x = 0: ", Union[mulg[ee[6] + ee[13], vv[{1, 10, 1}], g4]] == {0}];
StringRiffle[out, "\n"]

(* ---------------- Teil 2: Stufen (drei und fuenf Waende) ---------------- *)
pr["Teil 2"];
Do[Module[{T = tens[gs], id = IdentityMatrix[8], c, ls, prs, res},
   c = Flatten[Table[id[[a + 1]] + s id[[b + 1]], {a, 1, 7}, {b, a + 1, 7}, {s, {1, -1}}], 2];
   ls = lm[#, T] & /@ c;
   prs = Select[Tuples[Range[Length[c]], 2], Union[ls[[#[[1]]]] . c[[#[[2]]]]] == {0} &];
   res = Tally[Module[{m = ls[[#[[1]]]] . ls[[#[[2]]]]}, {MatrixRank[m], MatrixRank[m . m]}] & /@ prs];
   pr["C2 Muster ", gs, ": Paare ", Length[prs], "; (Rang M, Rang M^2): ", res]], {gs, Tuples[{1, -1}, 3]}];
g5 = {-1, -1, -1, -1, -1}; T5 = tens[g5]; id5 = IdentityMatrix[32];
c5 = Flatten[Table[id5[[a + 1]] + s id5[[b + 1]], {a, 1, 31}, {b, a + 1, 31}, {s, {1, -1}}], 2];
l5 = lm[#, T5] & /@ c5;
kd = 32 - MatrixRank[#] & /@ l5;
iz = Flatten[Position[kd, _?(# > 0 &)]];
pr["C3 HS(5): Kandidaten ", Length[c5], "; Nullteiler ", Length[iz], "; Kern-Dimensionen ", Tally[kd[[iz]]]];
xz = Transpose[c5[[iz]]];
pr5 = Flatten[Table[Module[{w = l5[[i]] . xz}, {i, iz[[#]]} & /@ Flatten[Position[Total[Abs[w]], 0]]], {i, iz}], 1];
pr["   Paare mit x y = 0: ", Length[pr5]];
res5 = Tally[Module[{m = l5[[#[[1]]]] . l5[[#[[2]]]], m2, m3}, m2 = m . m; m3 = m2 . m; {kd[[#[[1]]]], kd[[#[[2]]]], MatrixRank[m], MatrixRank[m2], MatrixRank[m3], If[MatrixRank[m3] == 0, "Scherung", If[MatrixRank[m3 . m3] == 0, "nilpotent hoeher", "nicht nilpotent"]]}] & /@ pr5];
Do[pr["   ", r], {r, SortBy[res5, -Last[#] &]}];
pr["   Scherungen (M^3 = 0): ", Total[Last /@ Select[res5, #[[1, 6]] == "Scherung" &]], " von ", Length[pr5]];
StringRiffle[out, "\n"]
