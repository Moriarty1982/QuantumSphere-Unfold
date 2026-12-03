(* Lauf 1 (exakt, 20 Stellen) brach an der 60-s-Grenze des Cloud-Kerns ab; ab Lauf 2 Maschinengenauigkeit. Der symbolische Teil (A sym) lief exakt
   mit T ohne N. Ausgefuehrt am 03.12.2026 im Wolfram-Cloud-Kern in drei Aufrufen (A; B-D; C-Kontrollen), Ausgabe in k606_out.txt. *)
(* H378 / k606, Hauptrechnung Wolfram: Legt die Lage der Generationen (S4) im Re-Sektor den Zweig fest, den S11 (N-Dach reell) waehlt?
   Maschinerie aus k512b (H295): Felder U_k = u(2 Pi pi(k)/3 - d, n_k), Stroeme Y = [U_a, U_b]/2, Pruefgleichung [Y, Y] = sigma lambda (2G) Y. *)
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = N[Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}]];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := N[Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]]];
Lm = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Rm = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -Lm/2 - Rm;
com[a_, b_] := p[a, b] - p[b, a];
edges = {{0, 1}, {0, 2}, {1, 2}};
J = Table[Module[{m = ConstantArray[0, {3, 3}]}, m[[e[[1]] + 1, e[[2]] + 1]] = I; m[[e[[2]] + 1, e[[1]] + 1]] = -I; m], {e, edges}];
pairs = Select[Tuples[Range[3], 2], #[[1]] != #[[2]] &];
cf = Association[Table[q -> Table[Tr[ConjugateTranspose[I J[[g]]] . (J[[q[[1]]]] . J[[q[[2]]]] - J[[q[[2]]]] . J[[q[[1]]]])]/2, {g, 3}], {q, pairs}]];
LR[U_] := Module[{Y, L, R}, Y = (com[U[[#[[1]] + 1]], U[[#[[2]] + 1]]]/2) & /@ edges;
   L = Flatten[Table[com[Y[[q[[1]]]], Y[[q[[2]]]]], {q, pairs}]];
   R = Flatten[Table[Sum[cf[q][[g]] (2 Gm) . Y[[g]], {g, 3}], {q, pairs}]]; {L, R}];
sl[U_] := Module[{L, R}, {L, R} = LR[U]; Re[{(L . R)/(R . R), 1 - (L . R)^2/((L . L) (R . R))}]];
fields[d_, trip_, pi_ : {0, 1, 2}] := Table[uu[2 Pi pi[[k + 1]]/3 - d, trip[[k + 1]]], {k, 0, 2}];
idx[v_] := First[Position[v, x_ /; x != 0]][[1]] - 1;
lines = Union[Flatten[Table[If[a != b, {Sort[{a, b, idx[p[ee[a], ee[b]]]}]}, {}], {a, 7}, {b, 7}], 2]];
noncol = Complement[Subsets[Range[7], {3}], lines];
cases[trips_] := Flatten[Table[MapThread[#1 ee[#2] &, {sg, perm}], {t, trips}, {perm, Permutations[t]}, {sg, Tuples[{1, -1}, 3]}], 2];
cN = cases[noncol]; cG = cases[lines];
say["Lage: Geraden (Fano)", lines]; say["Anzahl Konfigurationen (N), (G)", {Length[cN], Length[cG]}];
phi = 0.0395773407;
dE = Pi/12 - phi; dNm = Pi/6 - phi; dNp = Pi/6 + phi;
(* A und B: sigma*lambda und Rest^2 fuer alle Konfigurationen, Im-Sektor (dE) und beide Re-Zweige *)
tab[cs_, d_] := Tally[Round[sl[fields[d, #]], 10.^-10] & /@ cs];
Do[say["A " <> lc[[1]] <> ", delta = " <> dd[[1]] <> ": Tally {sigma*lambda, Rest^2}", tab[lc[[2]], dd[[2]]]],
  {lc, {{"(N)", cN}, {"(G)", cG}}}, {dd, {{"pi/12 - phi (Im)", dE}, {"pi/6 - phi (Re, Daten)", dNm}, {"pi/6 + phi (Re, verworfen)", dNp}}}];
say["A Vergleich 2 sin 6 delta bei {pi/12 - phi, pi/6 - phi, pi/6 + phi}", N[2 Sin[6 {dE, dNm, dNp}], 12]];
(* A sym lief exakt in Aufruf 0, T ohne N *)
say["A symbolisch, eine Konfiguration je Lage: sigma*lambda(d), Rest^2(d)", {FullSimplify[sl[fields[d, cN[[1]]]]], FullSimplify[sl[fields[d, cG[[1]]]]]}];
(* B direkt aus der Maschine (Aufruf 2): jede 7. Konfiguration, phi auf 6 Punkten je Bereich *)
ruleM[trip_, f_] := {Sign[sl[fields[Pi/6 - f, trip]][[1]]] == Sign[sl[fields[Pi/12 - f, trip]][[1]]], Sign[sl[fields[Pi/6 + f, trip]][[1]]] == Sign[sl[fields[Pi/12 - f, trip]][[1]]]};
Do[say["B Lage " <> lc[[1]] <> ", phi in " <> ToString[rg] <> ": Tally {Regel bei pi/6 - phi, Regel bei pi/6 + phi} ueber Konfigurationen x phi", Tally[Flatten[Table[ruleM[tr, f], {tr, lc[[2]][[;; ;; 7]]}, {f, Subdivide[rg[[1]], rg[[2]], 5]}], 1]]],
  {lc, {{"(N)", cN}, {"(G)", cG}}}, {rg, {{0.01, 0.06}, {-0.06, -0.01}}}];
(* C: ganzer Kreis, sin 6 delta > 0 gegen b^2 >= 0; N-Dach wie k370 (Sortierung nach |l|, numerische Eingabe noetig: SortBy[.., Abs] ordnet exakte Ausdruecke kanonisch) *)
b2[d_] := Module[{l = Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}], c}, l = SortBy[l, Abs]; c = l[[1]] - 1; ((l[[2]] - l[[3]])^2 - c^2)/8];
grid = N[Table[(j + 1/2) Pi/720, {j, 0, 1439}]];
sb = (b2[#] >= 0) & /@ grid; ss = (Sin[6 #] > 0) & /@ grid;
say["C Anteil des Kreises mit (sin 6 delta > 0) == (b^2 >= 0)", N[Count[MapThread[Equal, {sb, ss}], True]/1440]];
say["C Anteil b^2 >= 0, Anteil sin 6 delta > 0", N[{Count[sb, True], Count[ss, True]}/1440]];
say["C b^2 gerade in delta: max |b2(d) - b2(-d)|", Max[Abs[b2[#] - b2[-#]] & /@ grid]];
say["C Uebereinstimmung je 60-Grad-Abschnitt", Table[N[Count[MapThread[Equal, {sb, ss}][[240 k + 1 ;; 240 (k + 1)]], True]/240], {k, 0, 5}]];
(* Aufruf 3: Kontrollen *)
Print["C Wechselstellen von b^2 >= 0 in Grad = ", Round[180/Pi grid[[Flatten[Position[Differences[Boole[sb]], Except[0], {1}]]]], 0.5]];
Print["C Kontrolle b^2 bei 30, 60, 90 Grad (numerische Eingabe) = ", Chop[b2 /@ N[{Pi/6, Pi/3, Pi/2}]]];
Print["C Kontrolle gegen cos d (cos d - Sqrt[3] sin d)/2 auf [-30, 30] Grad: max Abweichung = ", Max[Abs[b2[#] - Cos[#] (Cos[#] - Sqrt[3] Sin[#])/2] & /@ N[Subdivide[-Pi/6, Pi/6, 60]]]];
Print["C Kontrolle: b^2 bei 30 - phi und 30 + phi Grad = ", {b2[N[Pi/6 - 0.0395773407]], b2[N[Pi/6 + 0.0395773407]]}];
(* Aufruf 4: H173-Formel mit fester Zuordnung *)
bf[d_] := Cos[d] (Cos[d] - Sqrt[3] Sin[d])/2; sf = (bf[#] >= 0) & /@ grid;
Print["C' H173-Formel: Anteil b^2 >= 0 = ", N[Count[sf, True]/1440], "; Wechselstellen in Grad = ", Round[180/Pi grid[[Flatten[Position[Differences[Boole[sf]], Except[0], {1}]]]], 0.5]];
Print["C' Anteil Uebereinstimmung mit sin 6 d > 0 = ", N[Count[MapThread[Equal, {sf, ss}], True]/1440], "; je 30-Grad-Abschnitt = ", Table[N[Count[MapThread[Equal, {sf, ss}][[120 k + 1 ;; 120 (k + 1)]], True]/120], {k, 0, 11}]];
Print["C' Uebereinstimmung auf [0, 60] Grad = ", N[Count[MapThread[Equal, {sf, ss}][[;; 240]], True]/240]];
(* D: s_b ist nach H265 der Tausch pi(0) <-> pi(2) zusammen mit dem Bit; sigma fuer alle 6 Bijektionen *)
say["D sigma*lambda bei pi/6 - phi, 6 Bijektionen, (N) erste Konfiguration", Table[sl[fields[dNm, cN[[1]], pp]][[1]], {pp, Permutations[{0, 1, 2}]}]];
say["D dasselbe (G)", Table[sl[fields[dNm, cG[[1]], pp]][[1]], {pp, Permutations[{0, 1, 2}]}]];
