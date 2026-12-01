(* k516b (H299): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k516b_gegenprobe.wl > k516b_out.txt
   Ausgefuehrt am 30.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . T);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
com[a_, b_] := p[a, b] - p[b, a];
fld[d_, tr_] := Table[uu[2 Pi k/3 - d, tr[[k + 1]]], {k, 0, 2}];
tN = {ee[1], ee[2], ee[4]}; tG = {ee[1], ee[2], p[ee[1], ee[2]]};
kern[x_] := x[[1]] + I x[[9]];
pr["k516b (H299): Gegenprobe Wolfram, exakt"];
(* A: gerade Muster in (G) *)
sg[c_] := Table[(-1)^Total[IntegerDigits[BitAnd[c, Mod[i, 8]], 2]], {i, 0, 15}];
isAut[s_] := And @@ Flatten[Table[(s[[i]] s[[j]] T[[i, j]]) == (s T[[i, j]]), {i, 16}, {j, 16}]];
pr["A Vorzeichen-Automorphismen c = 0..7 auf (e1, e2, e3): ", Table[sg[c][[{2, 3, 4}]], {c, 0, 7}], "; alle Automorphismen: ", And @@ Table[isAut[sg[c]], {c, 0, 7}]];
pr["A auf (e1, e2, e4): ", Table[sg[c][[{2, 3, 5}]], {c, 0, 7}]];
(* B: Massen-Lesart *)
o[k_, d_] := Cos[d + 2 Pi k/3];
a[k_, d_] := 1/Sqrt[2] + eps[k] o[k, d];
rule = {eps[k_]^2 -> 1};
pr["B Summe a_k^2 = ", Simplify[TrigReduce[Expand[Sum[a[k, d]^2, {k, 0, 2}]] /. rule]]];
pr["B Summe a_k - 3/Sqrt[2] = ", Sum[eps[k] o[k, d], {k, 0, 2}], ";  einheitlich (eps = 1): ", Simplify[TrigReduce[Sum[o[k, d], {k, 0, 2}]]]];
pr["B 4 o0 o1 o2 - cos 3 delta = ", Simplify[TrigReduce[4 Product[o[k, d], {k, 0, 2}] - Cos[3 d]]]];
pr["B Produkt a_k (eps = 1) = ", Simplify[TrigReduce[Product[1/Sqrt[2] + o[k, d], {k, 0, 2}]]]];
pr["B Paritaet = Phase pi/3 - delta: charakteristisches Polynom gleich: ", Simplify[TrigReduce[Expand[Product[x - (1/Sqrt[2] - o[k, d]), {k, 0, 2}] - Product[x - (1/Sqrt[2] + o[k, Pi/3 - d]), {k, 0, 2}]]]] === 0];
(* C: N-Hut *)
nh = {{1, b, c}, {b, 1, -b}, {c, -b, 1}};
pr["C Eigenwerte von N-Hut: ", Simplify[Eigenvalues[nh]]];
pr["C charakteristisches Polynom mit c = Sqrt[2] o_j, b^2 = -o_i o_k (j = 1) gegen Produkt (x - 1 - Sqrt[2] o_k): ",
   Simplify[TrigReduce[Expand[(CharacteristicPolynomial[nh, x] /. {b^2 -> -o[0, d] o[2, d], c -> Sqrt[2] o[1, d]}) + Product[x - 1 - Sqrt[2] o[k, d], {k, 0, 2}]]]]];
pr["C Dreieck N01 N12 N20 = ", nh[[1, 2]] nh[[2, 3]] nh[[3, 1]], ";  2 - N-Hut = N-Hut mit (b, c) -> (-b, -c): ", Simplify[2 IdentityMatrix[3] - nh - (nh /. {b -> -b, c -> -c})] === ConstantArray[0, {3, 3}]];
(* D: Kern von V_c Y_ab *)
edges = {{1, 2}, {2, 3}, {1, 3}}; opp = {3, 1, 2};
dd[tr_, ms_] := Module[{U = fld[dI, tr], Y, V},
   Y = Table[com[U[[ed[[1]]]], U[[ed[[2]]]]]/2, {ed, edges}];
   V = Table[uu[2 Pi (c - 1)/3 - dR, ms[[c]]], {c, 3}];
   Table[FullSimplify[TrigReduce[kern[p[V[[c]], Y[[i]]]]]], {c, 3}, {i, 3}]];
cr[x_, y_] := com[x, y]/2;
msN = {cr[tN[[2]], tN[[3]]], cr[tN[[3]], tN[[1]]], cr[tN[[1]], tN[[2]]]};
pr["D (N), Re-Felder auf den Richtungen der Im-Felder: ", dd[tN, tN]];
pr["D (N), Re-Felder auf der Strom-Geraden (Zeilen Kopie c, Spalten Kanten 01, 12, 02): ", dd[tN, msN]];
pr["D (N), Re-Felder auf der vierten Richtung e7: ", dd[tN, {ee[7], ee[7], ee[7]}]];
pr["D (G), Re-Felder auf den Richtungen der Im-Felder: ", dd[tG, tG]];
(* E: Phase der Stroeme auf ihrer Geraden *)
Module[{U = fld[dI, tN], Y},
  Y = Table[com[U[[ed[[1]]]], U[[ed[[2]]]]]/2, {ed, edges}];
  pr["E (N): Strom gegenueber Kopie c als (cos, sin)-Paar auf seiner Geraden, c = 0, 1, 2: ",
     Table[Module[{i = Position[opp, c][[1, 1]]}, Simplify[TrigReduce[{Y[[i]][[;; 8]] . msN[[c]][[;; 8]], Y[[i]][[9 ;;]] . msN[[c]][[;; 8]]}]]], {c, 3}]]];
(* F: Zahlen *)
rof[lv_] := Module[{m4 = Sort[N[lv^4, 30]]}, (m4[[2]] - m4[[1]])/(m4[[3]] - m4[[1]])];
lv[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
phi = 395773407/10^10;
pr["F R bei x = phi: ", N[rof[lv[Pi/6 - phi]], 8], "; Bild unter P: ", N[rof[2 - lv[Pi/6 - phi]], 8], "; x = 2 phi: ", N[rof[lv[Pi/6 - 2 phi]], 8], "; x = -2 phi: ", N[rof[lv[Pi/6 + 2 phi]], 8]];
pr["F Spiegelspektrum der geladenen Leptonen (Phase pi/3 - delta*): m1/m3, m2/m3 = ", N[Module[{s = Sort[N[(lv[Pi/3 - (Pi/12 - phi)])^2, 30]]}, {s[[1]]/s[[3]], s[[2]]/s[[3]]}], 8]];
StringRiffle[out, "\n"]
