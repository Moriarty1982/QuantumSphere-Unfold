(* k689b (H459): exakte Gegenprobe in Wolfram Language, kanonischer Fall (e1, e2, e4), delta0 = Pi/12 bzw. symbolisch in d.
   Vorspann (bis "Ende Vorspann") aus k683b uebernommen (Definitionen, keine Ausgaben); der Dienst ist zustandslos.
   Pruefungen: (1) I = -2 Gm auf den Richtungen exakt, psi_{+-G} = rot(+-2Pi/3); (2) C psi C = psibar, C g C = g, tau^3 = 1;
   (3) Bahn tau^k K_0 = K_k exakt fuer 12 Konfigurationen (s_Re, Reihenfolge, j) x tau_{+G}, tau_{-G};
   (4) K-Identitaet C Feld(s,o,j) = Feld(-s, flip o, -j) symbolisch in d; (5) K-Bild von Z01 (c0) ist nicht cm; cm ist K-Bild von (-1, g, 1).
   Nicht in Wolfram: Lage a(phi), s_b, Observable (nur Python, k525-Modell). Keine LeviCivita. *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
TT = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . TT);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
imat = rot[Pi/2] - DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
tN = {ee[1], ee[2], ee[4]};
pos[order_, c_] := If[order == "g", c, Mod[-c, 3]];
fieldsP[d_, order_, j_] := Table[uu[2 Pi (pos[order, c] + j)/3 - d, tN[[c + 1]]], {c, 0, 2}];
npr = Table[p[tN[[Mod[k + 1, 3] + 1]], tN[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
Kc[W_] := Table[(p[W[[Mod[k + 1, 3] + 1]], W[[Mod[k + 2, 3] + 1]]] - p[W[[Mod[k + 2, 3] + 1]], W[[Mod[k + 1, 3] + 1]]])/2, {k, 0, 2}];
ph[Kk_, n_] := ArcTan[Kk[[;; 8]] . n[[;; 8]], Kk[[9 ;;]] . n[[;; 8]]];
(* ---- Ende Vorspann *)


img = Association[]; img[0] = ee[0]; img[1] = ee[2]; img[2] = ee[4]; img[4] = ee[1];
prod8[i_, j_] := Module[{v = p[ee[i], ee[j]], k}, k = First[Flatten[Position[v, _?(# != 0 &)]]]; {k - 1, v[[k]]}];
Do[Module[{r = prod8[pair[[1]], pair[[2]]]}, img[r[[1]]] = r[[2]] p[img[pair[[1]]], img[pair[[2]]]]], {pair, {{1, 2}, {1, 4}, {2, 4}}}];
Module[{r = prod8[1, 2], r2}, r2 = prod8[r[[1]], 4]; img[r2[[1]]] = r2[[2]] p[img[r[[1]]], img[4]]];
g8 = Transpose[Table[img[i][[;; 8]], {i, 0, 7}]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
psiP = rot[2 Pi/3]; psiM = rot[-2 Pi/3]; tauP = psiP . g; tauM = psiM . g;
Lm[x_] := Transpose[x . TT]; Rm[x_] := Transpose[Table[p[UnitVector[16, i], x], {i, 16}]];
Gm = -Lm[ee[8]]/2 - Rm[ee[8]];
dI = Complement[Range[16], {1, 9}];
Cc = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
Pd = DiagonalMatrix[Table[If[MemberQ[{1, 9}, i], 0, 1], {i, 16}]];
flip[o_] := If[o == "g", "g^-1", "g"];
fS[d_, s_, o_, j_] := fieldsP[s d, o, j];
Mm[{s_, o_, j_}] := {-s, flip[o], Mod[-j, 3]};
cfgs = Flatten[Table[{s, o, j}, {s, {1, -1}}, {o, {"g", "g^-1"}}, {j, 0, 2}], 2];
z16 = ConstantArray[0, 16];
orbitOK[K_, tau_] := Simplify[TrigReduce[{tau . K[[1]] - K[[2]], tau . tau . K[[1]] - K[[3]]}]] == ConstantArray[0, {2, 16}];

(* ===== Block 1: G -> psi, K-Konjugation, tau^3 ===== *)
pr["=== k689b Block 1: I = -2 Gm, psi_{+-G}, K tau K ==="];
pr["I + 2 Gm = 0 auf den Richtungen: ", (imat + 2 Gm)[[dI, dI]] === ConstantArray[0, {14, 14}], "; I - 2 Gm = 0: ", (imat - 2 Gm)[[dI, dI]] === ConstantArray[0, {14, 14}], "; I^2 = -1 auf den Richtungen: ", (imat . imat)[[dI, dI]] === -IdentityMatrix[14]];
psiG[sg_] := (IdentityMatrix[16] - Pd) + Cos[2 Pi/3] Pd + Sin[2 Pi/3] (-2 sg Pd . Gm . Pd);
pr["psi_{+G} = cos + sin I_{+G} = rot(2Pi/3): ", Simplify[psiG[1] - psiP] === ConstantArray[0, {16, 16}], "; psi_{-G} = rot(-2Pi/3): ", Simplify[psiG[-1] - psiM] === ConstantArray[0, {16, 16}]];
pr["C psi C = psibar: ", Simplify[Cc . psiP . Cc - psiM] === ConstantArray[0, {16, 16}], "; C g C = g: ", Cc . g . Cc === g, "; g psi = psi g: ", Simplify[g . psiP - psiP . g] === ConstantArray[0, {16, 16}], "; tau_{+G}^3 = 1: ", Simplify[MatrixPower[tauP, 3]] === IdentityMatrix[16], "; tau_{-G}^3 = 1: ", Simplify[MatrixPower[tauM, 3]] === IdentityMatrix[16], "; C tau_{+G} C = tau_{-G}: ", Simplify[Cc . tauP . Cc - tauM] === ConstantArray[0, {16, 16}]];

(* ===== Block 2: Bahn exakt, 12 Konfigurationen x tau_{+-G} ===== *)
pr["=== k689b Block 2: Bahn tau^k K_0 = K_k exakt (d = Pi/12), (s_Re, Reihenfolge, j) -> {tau_{+G}, tau_{-G}} ==="];
Do[Module[{K = Kc[fS[Pi/12, c[[1]], c[[2]], c[[3]]]]}, pr["  ", c, ": tau_{+G}: ", orbitOK[K, tauP], ", tau_{-G}: ", orbitOK[K, tauM]]], {c, cfgs}];

(* ===== Block 3: K-Identitaet symbolisch, K-Bild von Z01 ===== *)
pr["=== k689b Block 3: C Feld(s,o,j) = Feld(-s, flip o, -j) (symbolisch in d), Strom ebenso; K-Bild von Z01 ==="];
pr["Felder, 12 Konfigurationen: ", And @@ Table[Simplify[TrigReduce[(Cc . #) & /@ fS[d, c[[1]], c[[2]], c[[3]]] - fS[d, Mm[c][[1]], Mm[c][[2]], Mm[c][[3]]]]] == ConstantArray[0, {3, 16}], {c, cfgs}]];
pr["Stroeme, 12 Konfigurationen: ", And @@ Table[Simplify[TrigReduce[(Cc . #) & /@ Kc[fS[d, c[[1]], c[[2]], c[[3]]]] - Kc[fS[d, Mm[c][[1]], Mm[c][[2]], Mm[c][[3]]]]]] == ConstantArray[0, {3, 16}], {c, cfgs}]];
c0 = {1, "g", 0}; cm = {1, "g^-1", 2};
pr["M(c0) = ", Mm[c0], ", M(cm) = ", Mm[cm], "; M(c0) = cm: ", Mm[c0] === cm, "; M(M(cm)) = cm (cm = K-Bild von (-1, g, 1)): ", Mm[Mm[cm]] === cm];
pr["Felder: C Feld(c0) = Feld(cm)? ", Simplify[TrigReduce[(Cc . #) & /@ fS[d, 1, "g", 0] - fS[d, 1, "g^-1", 2]]] == ConstantArray[0, {3, 16}], " (Erwartung False); C Feld(-1, g, 1) = Feld(cm)? ", Simplify[TrigReduce[(Cc . #) & /@ fS[d, -1, "g", 1] - fS[d, 1, "g^-1", 2]]] == ConstantArray[0, {3, 16}], " (Erwartung True)"];
pr["Bahn-Rest-Gleichheit: Bahn(c; tau_{+G}) = Bahn(M c; tau_{-G}) fuer alle 12: ", And @@ Table[orbitOK[Kc[fS[Pi/12, c[[1]], c[[2]], c[[3]]]], tauP] === orbitOK[Kc[fS[Pi/12, Mm[c][[1]], Mm[c][[2]], Mm[c][[3]]]], tauM], {c, cfgs}]];
