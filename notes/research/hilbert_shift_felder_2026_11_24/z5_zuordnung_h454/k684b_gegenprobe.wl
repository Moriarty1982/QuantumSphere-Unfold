(* k684b (Gegenprobe H454): exakte Gegenprobe fuer Teile A und B aus k684. Eigener Aufbau wie k475b (Wolfram, exakt).
   Der Wolfram-MCP-Evaluator ist zustandslos: die Datei enthaelt zwei vollstaendige Programme (Block A, Block B), jedes mit eigenem Aufbau; jedes lief als ein Aufruf (< 60 s).
   Aufruf: wolframscript -file k684b_gegenprobe.wl > k684b_out.txt  (wolframscript fehlt im Container; Lauf ueber den Evaluator, Ausgaben der Print-Zeilen in k684b_out.txt) *)
(* ############################ PROGRAMM 1 (Block A) ############################ *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[a_, b_] := I (E2[a, b] - E2[b, a]);
JB = {jj[0, 1], jj[1, 2], jj[0, 2]};
act[g_, K_, M_] := g.If[K, Conjugate[M], M].Transpose[g];
coef[M_] := Module[{c}, c = {c1, c2, c3} /. First[Solve[Flatten[Im[M] - Sum[{c1, c2, c3}[[i]] Im[JB[[i]]], {i, 3}]] == 0, {c1, c2, c3}]]; c];
repE[g_, K_] := Transpose[Table[coef[act[g, K, JB[[j]]]], {j, 3}]];
fam = {T, T.T, -T, -T.T};
Gs = Select[Flatten[Table[{Transpose[Table[sg[[i]] UnitVector[3, perm[[i]]], {i, 3}]], K}, {perm, Permutations[{1, 2, 3}]}, {sg, Select[Tuples[{1, -1}, 3], First[#] == 1 &]}, {K, {False, True}}], 2],
   MemberQ[fam, act[#[[1]], #[[2]], T]] &];
Print["Ortsgruppe: ", Length[Gs], " Elemente"];
reps = {#[[1]], #[[2]], repE[#[[1]], #[[2]]]} & /@ Gs;
ord[M_] := Module[{n = 1, P = M}, While[P =!= IdentityMatrix[3] && n < 7, P = P.M; n++]; n];
Sc = Table[If[i == Mod[j + 1, 3], 1, 0], {i, 0, 2}, {j, 0, 2}]; Rr = Table[If[i == Mod[-j, 3], 1, 0], {i, 0, 2}, {j, 0, 2}];
Dd = Transpose[{{1, -1, 0}/Sqrt[2], {1, 1, -2}/Sqrt[6]}];
pairs = Select[Tuples[{Select[reps, ord[#[[3]]] == 3 &], Select[reps, ord[#[[3]]] == 2 &]}], #[[2, 3]].#[[1, 3]].#[[2, 3]] == #[[1, 3]].#[[1, 3]] &];
Print["Zuordnungen: ", Length[pairs]];
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}];

Lof[n_] := Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], Lm, sol, L, dim},
   Lm = Array[l, {3, 2}];
   sol = Solve[Flatten[{Lm.(Transpose[Dd].Sc.Dd) - Mt.Lm, Lm.(Transpose[Dd].Rr.Dd) - Ms.Lm}] == 0, Flatten[Lm]];
   dim = Length[Variables[Lm /. First[sol]]];
   L = Lm /. First[sol]; L = L /. Thread[Variables[L] -> 1];
   L = 2 L/Sqrt[Total[Flatten[ComplexExpand[Abs[Sum[(L.{1, 0})[[i]] JB[[i]], {i, 3}]]^2]]]];
   {L, dim}];
res[n_, L_] := Max[Abs[Flatten[{L.(Transpose[Dd].Sc.Dd) - pairs[[n, 1, 3]].L, L.(Transpose[Dd].Rr.Dd) - pairs[[n, 2, 3]].L}]]];

(* ===== Block A: 12 Zuordnungen, Gerade theta (lambda>0, 1. Ordnung), edge und a0 exakt ===== *)
Print["Block A: Zuordnung n | dim | Gerade theta [Grad] | edge (tan Lage = tan(theta - edge y/2) exakt) | a0 = -theta mod 180 | Rest Aequivarianz"];
tab = Table[Module[{L, dim, P, d, rr, th, e1ok, e2ok, edge},
   {L, dim} = Lof[n];
   P[ov_] := Sum[(L.(Transpose[Dd].ov))[[i]] JB[[i]], {i, 3}];
   d = o[Pi/6 - y] - o[Pi/6];
   th = FullSimplify[ArcTan[ip[e1, P[{1, 1, -2}]], ip[e2, P[{1, 1, -2}]]]/Degree];
   rr = FullSimplify[ip[e2, P[d]]/ip[e1, P[d]], 0 < y < 1/10];
   e1ok = TrueQ[FullSimplify[rr - Tan[th Degree - y/2], 0 < y < 1/10] === 0];
   e2ok = TrueQ[FullSimplify[rr - Tan[th Degree + y/2], 0 < y < 1/10] === 0];
   edge = Which[e1ok, 1, e2ok, -1, True, 0];
   Print["Z", n - 1, " | dim ", dim, " | theta = ", th, " | edge ", edge, " | a0 mod 180 = ", Mod[-th, 180], " | Rest ", res[n, L]];
   {n - 1, dim, th, edge, Mod[-th, 180]}], {n, Length[pairs]}];
Print["alle dim 1: ", AllTrue[tab[[All, 2]], # == 1 &], "; alle edge in {+1,-1}: ", AllTrue[tab[[All, 4]], MemberQ[{1, -1}, #] &]];
Print["verschiedene a0 mod 180: ", Sort[DeleteDuplicates[tab[[All, 5]]]], "; verschiedene (a0, edge): ", Length[DeleteDuplicates[tab[[All, {4, 5}]]]], " von ", Length[tab]];
Print["a0 im Datenfenster [16.95, 39.71] (mod 180): ", Select[tab, 1695/100 <= #[[5]] <= 3971/100 &][[All, {1, 4, 5}]]];
(* die 6 (t, eps) aus k683 (Python-Eingabe a(phi) als a0, edge): Zugehoerigkeit zu den 12 *)
te = {{0, 1, 30, 1}, {1, 1, 150, 1}, {2, 1, 270, 1}, {0, -1, 270, -1}, {1, -1, 30, -1}, {2, -1, 150, -1}};
Print["(t, eps, a0 aus Python k683, edge) -> Zuordnung mit gleichem (a0 mod 180, edge): ",
  Table[{q[[1]], q[[2]], Select[tab, #[[4]] == q[[4]] && #[[5]] == Mod[q[[3]], 180] &][[All, 1]]}, {q, te}]];
Print["Ende Block A."];

(* ############################ PROGRAMM 2 (Block B) ############################ *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[a_, b_] := I (E2[a, b] - E2[b, a]);
JB = {jj[0, 1], jj[1, 2], jj[0, 2]};
act[g_, K_, M_] := g.If[K, Conjugate[M], M].Transpose[g];
coef[M_] := Module[{c}, c = {c1, c2, c3} /. First[Solve[Flatten[Im[M] - Sum[{c1, c2, c3}[[i]] Im[JB[[i]]], {i, 3}]] == 0, {c1, c2, c3}]]; c];
repE[g_, K_] := Transpose[Table[coef[act[g, K, JB[[j]]]], {j, 3}]];
fam = {T, T.T, -T, -T.T};
Gs = Select[Flatten[Table[{Transpose[Table[sg[[i]] UnitVector[3, perm[[i]]], {i, 3}]], K}, {perm, Permutations[{1, 2, 3}]}, {sg, Select[Tuples[{1, -1}, 3], First[#] == 1 &]}, {K, {False, True}}], 2],
   MemberQ[fam, act[#[[1]], #[[2]], T]] &];
Print["Ortsgruppe: ", Length[Gs], " Elemente"];
reps = {#[[1]], #[[2]], repE[#[[1]], #[[2]]]} & /@ Gs;
ord[M_] := Module[{n = 1, P = M}, While[P =!= IdentityMatrix[3] && n < 7, P = P.M; n++]; n];
Sc = Table[If[i == Mod[j + 1, 3], 1, 0], {i, 0, 2}, {j, 0, 2}]; Rr = Table[If[i == Mod[-j, 3], 1, 0], {i, 0, 2}, {j, 0, 2}];
Dd = Transpose[{{1, -1, 0}/Sqrt[2], {1, 1, -2}/Sqrt[6]}];
pairs = Select[Tuples[{Select[reps, ord[#[[3]]] == 3 &], Select[reps, ord[#[[3]]] == 2 &]}], #[[2, 3]].#[[1, 3]].#[[2, 3]] == #[[1, 3]].#[[1, 3]] &];
Print["Zuordnungen: ", Length[pairs]];
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}];

Lof[n_] := Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], Lm, sol, L, dim},
   Lm = Array[l, {3, 2}];
   sol = Solve[Flatten[{Lm.(Transpose[Dd].Sc.Dd) - Mt.Lm, Lm.(Transpose[Dd].Rr.Dd) - Ms.Lm}] == 0, Flatten[Lm]];
   dim = Length[Variables[Lm /. First[sol]]];
   L = Lm /. First[sol]; L = L /. Thread[Variables[L] -> 1];
   L = 2 L/Sqrt[Total[Flatten[ComplexExpand[Abs[Sum[(L.{1, 0})[[i]] JB[[i]], {i, 3}]]^2]]]];
   {L, dim}];
res[n_, L_] := Max[Abs[Flatten[{L.(Transpose[Dd].Sc.Dd) - pairs[[n, 1, 3]].L, L.(Transpose[Dd].Rr.Dd) - pairs[[n, 2, 3]].L}]]];

(* ===== Block B: Dimension, Mischungstest exakt ===== *)
data = Table[Lof[n], {n, Length[pairs]}]; Ls = data[[All, 1]];
Print["Block B: Dimensionen ", data[[All, 2]], "; alle 1: ", AllTrue[data[[All, 2]], # == 1 &]];
Print["Rest res_i(L_i) exakt: ", Table[res[n, Ls[[n]]], {n, 12}]];
(* L(eta) = cos eta L_i + sin eta L_j ist linear: res_i(L(eta)) = sin eta * res_i(L_j) (res_i(L_i) = 0). Mischung gleich aequivariant unter i oder j nur, wenn res_i(L_j) = 0 oder res_j(L_i) = 0 *)
rij = Table[{i, j, FullSimplify[res[i, Ls[[j]]]], FullSimplify[res[j, Ls[[i]]]]}, {i, 12}, {j, 12}];
Print["Paare i<j mit res_i(L_j) = 0 oder res_j(L_i) = 0: ", Length[Select[Flatten[Table[rij[[i, j]], {i, 12}, {j, i + 1, 12}], 1], #[[3]] == 0 || #[[4]] == 0 &]], " von 66"];
Print["kleinster Wert min(res_i(L_j), res_j(L_i)) ueber alle 66 Paare: ", FullSimplify[Min[Flatten[Table[{rij[[i, j, 3]], rij[[i, j, 4]]}, {i, 12}, {j, i + 1, 12}]]]], " = ", N[Min[Flatten[Table[{rij[[i, j, 3]], rij[[i, j, 4]]}, {i, 12}, {j, i + 1, 12}]]]]];
Print["Mischung Z01 mit Z(j): res_Z01(L_j) exakt, numerisch, |cos| zwischen L_Z01 und L_j:"];
Do[Print["  Z", j - 1, ": ", rij[[2, j, 3]], " = ", N[rij[[2, j, 3]]], "; |cos| = ",
   FullSimplify[Abs[Total[Flatten[Ls[[2]] Ls[[j]]]]]/(Norm[Flatten[Ls[[2]]]] Norm[Flatten[Ls[[j]]]])]], {j, Complement[Range[12], {2}]}];
Print["Ende Block B."];
