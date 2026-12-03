(* H399 k627b: exakte Gegenprobe zu k627_test_h399.py. Gram der 9 Kopien, Gruppe der vorzeichenbehafteten Gram-erhaltenden Permutationen, S4-Test, Bahnen der 9 Lepton-Auswahlen, Stabilisator von (0,1,5,8), Rang/Spektrum. *)
f = Table[{Cos[t], Sin[t]}, {t, {0, 2 Pi/3, 4 Pi/3}}];
VS = Flatten[Table[Flatten[KroneckerProduct[f[[a]], f[[b]]]], {a, 3}, {b, 3}], 1] // Simplify;
G = Simplify[VS . Transpose[VS]];
Print["Gram (exakt) = ", MatrixForm[G]];
Print["Eintraege: ", Union[Flatten[G]]];
Print["Rang = ", MatrixRank[G], "; Eigenwerte = ", Eigenvalues[G]];
(* Permutationen mit signierter Gram-Erhaltung: s_i s_j G[[p_i,p_j]] = G[[i,j]], s = +-1 *)
okperm[p_] := Module[{eps, s},
  eps = Table[G[[i, j]]/G[[p[[i]], p[[j]]]], {i, 9}, {j, 9}];
  If[! AllTrue[Flatten[eps], MemberQ[{1, -1}, #] &], Return[False]];
  s = eps[[1]];
  And @@ Flatten[Table[s[[i]] s[[j]] == eps[[i, j]], {i, 9}, {j, 9}]]];
(* Backtracking ueber Betragsgraph *)
Gabs = Abs[G];
bt[p_List] := Module[{i = Length[p] + 1, res = {}},
  If[i == 10, Return[{p}]];
  Do[If[! MemberQ[p, t] && Gabs[[t, t]] == Gabs[[i, i]] && AllTrue[Range[i - 1], Gabs[[i, #]] == Gabs[[t, p[[#]]]] &], res = Join[res, bt[Append[p, t]]]], {t, 9}]; res];
cands = bt[{}];
Print["Permutationen mit Betragsgraph erhalten: ", Length[cands]];
grp = Select[cands, okperm];
Print["davon mit konsistenten Vorzeichen: ", Length[grp], "; Ordnung der vorzeichenbehafteten Gruppe (mit globalem Vorzeichen): ", 2 Length[grp]];
ord[p_] := Module[{x = p, n = 1}, While[x =!= Range[9], x = p[[x]]; n++]; n];
Print["Elementordnungen (Ordnung -> Anzahl): ", Sort[Tally[ord /@ grp]]];
Print["GroupOrder der Permutationsgruppe = ", GroupOrder[PermutationGroup[PermutationCycles /@ grp]]];
(* S4-Test: (2,3,4)-Erzeugerpaare *)
mul[p_, q_] := p[[q]];   (* (p o q)[k] = p[q[k]] *)
two = Select[grp, ord[#] == 2 &]; three = Select[grp, ord[#] == 3 &];
trip = Select[Tuples[{two, three}], ord[mul[#[[1]], #[[2]]]] == 4 &];
Print["Elemente Ordnung 2: ", Length[two], "; Ordnung 3: ", Length[three], "; (2,3,4)-Paare: ", Length[trip]];
s4 = Select[trip, GroupOrder[PermutationGroup[PermutationCycles /@ #]] == 24 &];
Print["davon mit erzeugter Gruppe der Ordnung 24 (S4): ", Length[s4], " -> S4 Untergruppe: ", Length[s4] > 0];
(* a<->b-Tausch *)
swap = Table[3 Mod[k - 1, 3] + Quotient[k - 1, 3] + 1, {k, 9}];
Print["Tausch a<->b = ", swap, " in Gruppe: ", MemberQ[grp, swap]];
(* Bahnen der 9 Lepton-Auswahlen (indizes 1-basiert -> hier 0-basiert Eingabe, +1) *)
quads9 = {{0,1,5,8},{0,2,4,7},{0,3,7,8},{0,4,5,6},{1,2,3,6},{1,3,5,7},{1,4,6,8},{2,3,4,8},{2,5,6,7}} + 1;
act[p_, q_] := Sort[p[[#]] & /@ q];
orbs = {}; Do[If[! MemberQ[Flatten[orbs, 1], q], AppendTo[orbs, DeleteDuplicates[act[#, q] & /@ grp]]], {q, quads9}];
Print["Bahnen der 9 Lepton-Auswahlen: Anzahl ", Length[orbs], ", Groessen ", Length /@ orbs, "; Bahn = Menge der 9 Lepton-Auswahlen: ", Sort[orbs[[1]]] === Sort[quads9]];
q0 = {1, 2, 6, 9};
stab = Select[grp, act[#, q0] == q0 &];
Print["Stabilisator der Auswahl (0,1,5,8): Ordnung ", Length[stab]];
indp = DeleteDuplicates[Table[(Position[q0, s[[#]]][[1, 1]]) & /@ q0, {s, stab}]];
Print["induzierte Permutationen auf den 4 Kopien (Positionen 1..4): ", Sort[indp], "; Ordnung ", Length[indp]];
(* c-Paarung: c = (1,1,-1,-1) -> Paare {1,2},{3,4}; erhaelt? *)
pairs = {{1, 2}, {3, 4}};
preserves[ip_] := AllTrue[pairs, MemberQ[Sort /@ pairs, Sort[ip[[#]]]] &];
Print["induzierte Permutationen, die die c-Paarung {1,2},{3,4} verletzen (Kreuztausch): ", Select[indp, ! preserves[#] &]];
(* Gram-Symmetriegruppe der 4x4-Gram der Auswahl *)
G4 = VS[[q0]] . Transpose[VS[[q0]]] // Simplify;
Print["4x4-Gram der Auswahl: ", MatrixForm[G4], "; Permutationssymmetrie Ordnung ", Length[Select[Permutations[Range[4]], G4[[#, #]] == G4 &]]];
(* alle 126 Auswahlen: Nebendiagonalmuster *)
pat = Counts[Table[Sort[Flatten[Table[G[[q[[i]], q[[j]]]], {i, 4}, {j, i + 1, 4}]]], {q, Subsets[Range[9], {4}]}]];
Print["Muster der Nebendiagonalen ueber 126 Auswahlen: ", pat];
Print["Auswahlen mit gleichen Nebendiagonalen: ", Count[Keys[pat], x_ /; Length[Union[x]] == 1]];
Print["Ende"];
