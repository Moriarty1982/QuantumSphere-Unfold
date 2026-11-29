(* k508b (H291): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k508b_gegenprobe.wl > k508b_out.txt
   Ausgefuehrt am 29.11.2026 im Wolfram-Cloud-Kern. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y,
  Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
T = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := Expand[y . (x . T)];
w[k_] := Cos[a[k]] UnitVector[16, k + 1] + Sin[a[k]] UnitVector[16, k + 9];
kern[v_] := InputForm[TrigReduce[v[[{1, 9}]]]];
rest[v_] := Union[Simplify[Delete[v, {{1}, {9}}]]];
pr["k508b (H291): Gegenprobe Wolfram, exakt"];
lines = Union[Sort /@ Flatten[Table[If[i != j, {i, j, BitXor[i, j]}, Nothing], {i, 7}, {j, 7}], 1]];
pr["Geraden: ", lines];
chi[l_] := Total[UnitVector[7, #] & /@ l];
lam = chi /@ lines;
sd = Diagonal[SmithDecomposition[lam][[2]]];
pr["A5 Smith-Normalform der Geraden-Matrix: ", sd, "; Ordnung von Z^7/Lambda: ", Times @@ sd, "; Det: ", Det[lam]];
vier = Flatten[Table[If[i < j, lam[[i]] - lam[[j]], Nothing], {i, 7}, {j, 7}], 1];
pr["   Vierer: ", Length[vier], "; Smith-Form in den Koordinaten Summe m = 0: ", Diagonal[SmithDecomposition[vier[[All, ;; 6]]][[2]]][[;; 6]]];
dm[psi_] := Module[{m = ConstantArray[0, {16, 16}]}, m[[1, 1]] = 1; m[[9, 9]] = 1;
   Do[m[[k + 1, k + 1]] = Cos[psi[[k]]]; m[[k + 9, k + 1]] = Sin[psi[[k]]]; m[[k + 1, k + 9]] = -Sin[psi[[k]]]; m[[k + 9, k + 9]] = Cos[psi[[k]]], {k, 7}]; m];
aut[m_] := Union[Flatten[Table[Simplify[m . p[UnitVector[16, i], UnitVector[16, j]] - p[m . UnitVector[16, i], m . UnitVector[16, j]]], {i, 16}, {j, 16}]]] === {0};
gauge = Select[Flatten[Table[2 Pi k/3 + Pi sg, {k, 0, 2}, {sg, Tuples[{0, 1}, 7]}], 1], Function[ps, AllTrue[lines, Mod[Total[ps[[#]]], 2 Pi] == 0 &]]];
pr["A4 Umeichungen mit festen Geraden-Summen: ", Length[gauge], "; alle Automorphismen: ", AllTrue[gauge, aut[dm[#]] &],
   "; Gegenproben (Phase Pi auf einem Feld; Pi/3 auf allen): ", aut[dm[{Pi, 0, 0, 0, 0, 0, 0}]], ", ", aut[dm[ConstantArray[Pi/3, 7]]]];
pr["Tripel (w1 w2) w3: Kern ", kern[p[p[w[1], w[2]], w[3]]], ", Rest ", rest[p[p[w[1], w[2]], w[3]]]];
v4 = p[w[1], p[w[2], p[w[4], w[7]]]];
pr["Vierer w1 (w2 (w4 w7)): Kern ", kern[v4], ", Rest ", rest[v4]];
v6a = p[w[1], p[w[2], p[p[w[1], w[4]], p[w[2], w[4]]]]];
pr["Sechser w1 (w2 ((w1 w4) (w2 w4))): Kern ", kern[v6a], ", Rest ", rest[v6a]];
v6b = p[w[1], p[w[4], p[w[2], p[w[1], p[w[2], w[4]]]]]];
pr["Doppel-Zweier w1 (w4 (w2 (w1 (w2 w4)))): Kern ", kern[v6b], ", Rest ", rest[v6b]];
v2 = {p[w[1], w[2]], p[p[w[1], w[2]], p[w[1], w[2]]], p[p[p[w[1], w[2]], w[1]], w[2]]};
pr["Zwei Felder, Kern von w1 w2, (w1 w2)(w1 w2), ((w1 w2) w1) w2: ", kern /@ v2];
inL[m_] := AllTrue[LinearSolve[Transpose[lam], m], IntegerQ];
cand = Select[Flatten[Table[{i, j, 0, k, 0, 0, 0}, {i, -6, 6}, {j, -6, 6}, {k, -6, 6}], 2], inL];
hn = DeleteCases[HermiteDecomposition[cand][[2]], {0 ..}];
pr["S = {1,2,4}: Lambda geschnitten Z^S, Hermite-Basis: ", hn[[All, {1, 2, 4}]], " (Python K_S: {2,0,4},{0,2,4},{0,0,6})"];
cand3 = Select[Flatten[Table[{i, j, k, 0, 0, 0, 0}, {i, -6, 6}, {j, -6, 6}, {k, -6, 6}], 2], inL];
hn3 = DeleteCases[HermiteDecomposition[cand3][[2]], {0 ..}];
pr["S = {1,2,3} (Gerade): Lambda geschnitten Z^S, Hermite-Basis: ", hn3[[All, {1, 2, 3}]], "; sichtbar ist nur {1,1,1} (H290 B3, bis Grad 5)"];
StringRiffle[out, "\n"]
