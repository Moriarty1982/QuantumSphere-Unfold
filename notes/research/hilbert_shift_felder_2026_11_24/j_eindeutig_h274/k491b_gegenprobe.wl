(* k491b: Gegenprobe zu H274 (k491), exakt. Vorab: Vorab_H274_J_Eindeutigkeit.md.
   Ueber den Wolfram-Dienst in vier Laeufen ausgefuehrt (je Lauf: Praeambel + Teil; Block 2 in E2/E3 und E4 geteilt, Zeitgrenze 55 s), Ausgabe in k491b_out.txt. *)

(* ---------- Praeambel ---------- *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]]; Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[n_, i_] := UnitVector[n, i + 1]; e8v[i_] := e[8, i];
Lm[a_] := Transpose[Table[mul[a, e[Length[a], j]], {j, 0, Length[a] - 1}]];
Rm[a_] := Transpose[Table[mul[e[Length[a], j], a], {j, 0, Length[a] - 1}]];
id = IdentityMatrix[16]; L8 = Lm[e[16, 8]]; R8 = Rm[e[16, 8]]; G = -L8/2 - R8; J = -L8 . R8; Cp = (id + J)/2; Ap = (id - J)/2;
RG = Flatten /@ {id, G, G . G, G . G . G};
comm[ms_] := NullSpace[Join @@ (KroneckerProduct[#, id] - KroneckerProduct[id, Transpose[#]] & /@ ms)];
u[th_, q_] := Join[Cos[th] q, Sin[th] q];
Gam[th_] := Append[Table[Lm[u[th, e8v[i]]], {i, 7}], L8];
pl = Table[DiagonalMatrix[UnitVector[16, i] + UnitVector[16, i + 8]], {i, 8}];

(* ---------- Block 1: E1, E2 ---------- *)
Print["E1 Reste: ", {Max[Abs[R8 - L8 . J]], Max[Abs[G + L8 . (id/2 + J)]], Max[Abs[J + G . G + 5 id/4]]}];
Print["E1 Minimalpolynom G: ", Factor[MatrixMinimalPolynomial[G, x]]];
Print["E1 dim R[G]: ", MatrixRank[RG], "  dim <1,L8,R8,L8R8>: ", MatrixRank[Flatten /@ {id, L8, R8, L8 . R8}], "  gemeinsam: ", MatrixRank[Join[RG, Flatten /@ {L8, R8, L8 . R8}]]];
X = a Cp + b L8 . Cp + c Ap + d L8 . Ap;
Print["E1 Involutionen in R[G]: ", Solve[Thread[Union[Flatten[X . X - id]] == 0], {a, b, c, d}, Reals]];
cG = comm[{G}]; Print["E2 dim Kommutant(G): ", Length[cG]];
SeedRandom[491]; gen = Table[Partition[RandomInteger[{-3, 3}, Length[cG]] . cG, 16], {3}];
bic = comm[Append[gen, G]]; Print["E2 dim Kommutant(G) = ", Length[cG], ";  Kommutant von (G und 3 zufaelligen ganzzahligen Kombinationen aus dem Kommutanten), enthaelt das Zentrum: dim ", Length[bic], "  Rang mit R[G]: ", MatrixRank[Join[bic, RG]]];
(* Erster Versuch mit 12 einzelnen Basiselementen statt Kombinationen gab dim 6: zu wenige Erzeuger, nur obere Schranke; siehe k491b_out.txt. *)

(* ---------- Block 2: E3, E4 ---------- *)
auts = Select[Tuples[{1, -1}, 7], Function[s, With[{D0 = DiagonalMatrix[Prepend[s, 1]]}, AllTrue[Tuples[Range[7], 2], D0 . mul[e8v[#[[1]]], e8v[#[[2]]]] == mul[D0 . e8v[#[[1]]], D0 . e8v[#[[2]]]] &]]]];
Print["E3 Vorzeichenautomorphismen: ", Length[auts]];
mir = Flatten[Table[With[{T = DiagonalMatrix[Join[Prepend[s, 1], Prepend[s, 1]]]}, {T, T . L8}], {s, auts}], 1];
c3 = comm[Prepend[mir, G]]; Print["E3 dim Kommutant(G,16 Spiegel): ", Length[c3], "  Rang mit P_i, L8 P_i: ", MatrixRank[Join[c3, Flatten /@ pl, Flatten /@ (L8 . # & /@ pl)]]];
share[sg_, gs_] := Module[{Jp = Total[sg*pl], c1, a1}, c1 = (id + Jp)/2; a1 = (id - Jp)/2; Simplify[Total[Total[Flatten[c1 . # . a1 + a1 . # . c1]^2] & /@ gs]/Total[Total[Flatten[#]^2] & /@ gs]]];
tab = GroupBy[Tuples[{1, -1}, 8], Min[Count[#, -1], 8 - Count[#, -1]] &];
g0 = Gam[ArcTan[3/4]];
Print["E3 Anteile f -> {Anzahl, Werte} (alle 256, exakt bei cos/sin theta = 4/5, 3/5): ", Table[f -> {Length[tab[f]], Union[share[#, g0] & /@ tab[f]]}, {f, 0, 4}]];
gs = Gam[th];
Print["E3 Anteile symbolisch in theta (je ein Vertreter f = 1..4, dazu J): ", {share[{1, -1, 1, 1, 1, 1, 1, 1}, gs], share[{1, -1, 1, 1, -1, 1, 1, 1}, gs], share[{-1, -1, 1, 1, -1, 1, 1, 1}, gs], share[{1, -1, 1, -1, -1, 1, -1, 1}, gs], share[{1, -1, -1, -1, -1, -1, -1, -1}, gs]}];
Lo = Table[Lm[e8v[i]], {i, 0, 7}]; Ro = Table[Rm[e8v[i]], {i, 0, 7}]; z = ConstantArray[0, {8, 8}];
ders = Flatten[Table[With[{D0 = (Lo[[a + 1]] . Lo[[b + 1]] - Lo[[b + 1]] . Lo[[a + 1]]) + (Lo[[a + 1]] . Ro[[b + 1]] - Ro[[b + 1]] . Lo[[a + 1]]) + (Ro[[a + 1]] . Ro[[b + 1]] - Ro[[b + 1]] . Ro[[a + 1]])}, ArrayFlatten[{{D0, z}, {z, D0}}]], {a, 1, 7}, {b, a + 1, 7}], 1];
Print["E4 dim g2: ", MatrixRank[Flatten /@ ders], "  Ableitungsrest auf S: ", Max[Abs[Flatten[Table[D0 . mul[e[16, i], e[16, j]] - mul[D0 . e[16, i], e[16, j]] - mul[e[16, i], D0 . e[16, j]], {D0, ders}, {i, 0, 15}, {j, 0, 15}]]]], "  [D,G]: ", Max[Abs[Flatten[Table[D0 . G - G . D0, {D0, ders}]]]]];
c4 = comm[Prepend[ders, G]]; Print["E4 dim Kommutant(G,g2): ", Length[c4], "  Rang mit R[G]: ", MatrixRank[Join[c4, RG]], "  dim Kommutant(g2): ", Length[comm[ders]]];
Print["E4 Kovarianz-Rest (symbolisch in theta): ", Simplify[Union[Flatten[Table[ders[[n]] . gs[[i]] - gs[[i]] . ders[[n]] - Sum[ders[[n, j + 1, i + 1]] gs[[j]], {j, 7}], {n, Length[ders]}, {i, 7}]]]], "  [D,Gamma8]: ", Max[Abs[Flatten[Table[D0 . L8 - L8 . D0, {D0, ders}]]]]];
st = NullSpace[Transpose[Table[D0[[;; 8, ;; 8]] . e8v[7], {D0, ders}]]];
stab = (# . ders) & /@ st; Print["Zwischenstufe: dim Stabilisator(e7) = ", MatrixRank[Flatten /@ stab], "  dim Kommutant(G, Stabilisator) = ", Length[comm[Prepend[stab, G]]]];

(* ---------- Block 3: E5, E6 ---------- *)
idx = Complement[Range[16], {1, 9}]; kid = {1, 9};
kk = {3/7, -5/4, 2/3, 1/5, -7/6, 4/9, 1/2, 6/5}; th0 = ArcTan[3/4];
H = Sum[kk[[m]] I Gam[th0][[m]], {m, 8}]; k2 = kk . kk;
Deff = H[[idx, idx]] + H[[idx, kid]] . Inverse[lam IdentityMatrix[2] - H[[kid, kid]]] . H[[kid, idx]];
Print["E5 Eigenwerte C H C: ", Eigenvalues[H[[kid, kid]]], "  k8 = ", kk[[8]]];
Print["E5 det-Identitaet, Rest (symbolisch in lambda; rationales k, cos/sin theta = 4/5, 3/5): ", Together[Det[lam IdentityMatrix[14] - Deff] (lam^2 - kk[[8]]^2) - (lam^2 - k2)^8]];
Print["E5 Vielfachheit von +|k| in D_eff(+|k|): ", 14 - MatrixRank[Simplify[(Deff /. lam -> Sqrt[k2]) - Sqrt[k2] IdentityMatrix[14]]], "  von -|k| in D_eff(-|k|): ", 14 - MatrixRank[Simplify[(Deff /. lam -> -Sqrt[k2]) + Sqrt[k2] IdentityMatrix[14]]]];
Print["E5 Grenzfall lambda -> unendlich, Rest zur Kompression: ", Max[Abs[Flatten[Limit[Deff, lam -> Infinity] - H[[idx, idx]]]]]];
S[t_] := MatrixExp[t G]; Print["E6 S(2Pi)+1: ", Max[Abs[Flatten[Simplify[S[2 Pi] + id]]]]];
Hs[t_] := Sum[kk[[m]] I Gam[t][[m]], {m, 8}];
Print["E6 Kovarianz H(t2) - S H(t1) S^T (symbolisch): ", Union[Flatten[FullSimplify[Hs[t2] - S[t2 - t1] . Hs[t1] . Transpose[S[t2 - t1]]]]], "  [J,S]: ", Union[Flatten[Simplify[J . S[t] - S[t] . J]]], "  [P_i,S]: ", Union[Flatten[Simplify[Table[p . S[t] - S[t] . p, {p, pl}]]]]];
