(* k475b (Gegenprobe H258): S3-aequivariante Kopplung Dublett der Kopien -> Kantenstroeme, exakt. Eigener Aufbau.
   Aufruf: wolframscript -file k475b_gegenprobe.wl > k475b_out.txt *)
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
Sb = Table[If[i == Mod[1 - j, 3], -1, 0], {i, 0, 2}, {j, 0, 2}];
gsig = {{0, 0, 1}, {0, 1, 0}, {1, 0, 0}}; Msig = repE[gsig, True];
Do[Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], Lm, sol, L, P, a1, kap, c3},
   Lm = Array[l, {3, 2}];
   sol = Solve[Flatten[{Lm.(Transpose[Dd].Sc.Dd) - Mt.Lm, Lm.(Transpose[Dd].Rr.Dd) - Ms.Lm}] == 0, Flatten[Lm]];
   L = Lm /. First[sol]; L = L /. Thread[Variables[L] -> 1];
   L = 2 L/Sqrt[Total[Flatten[ComplexExpand[Abs[Sum[(L.{1, 0})[[i]] JB[[i]], {i, 3}]]^2]]]];
   P[ov_] := Sum[(L.(Transpose[Dd].ov))[[i]] JB[[i]], {i, 3}];
   a1 = FullSimplify[ArcTan[ip[e1, P[{1, 1, -2}]], ip[e2, P[{1, 1, -2}]]]/Degree];
   kap = FullSimplify[Sqrt[ip[e1, P[o[Pi/6 - y] - o[Pi/6]]]^2 + ip[e2, P[o[Pi/6 - y] - o[Pi/6]]]^2], 0 < y < 1/10];
   c3 = Which[Simplify[L.(Transpose[Dd].Sb.Dd) - Msig.L] === {{0, 0}, {0, 0}, {0, 0}}, "+", Simplify[L.(Transpose[Dd].Sb.Dd) + Msig.L] === {{0, 0}, {0, 0}, {0, 0}}, "-", True, "nein"];
   Print["Z", n - 1, ": t K=", pairs[[n, 1, 2]], " ", pairs[[n, 1, 1]], ", s K=", pairs[[n, 2, 2]], " ", pairs[[n, 2, 1]], ": Loesungsraum dim ", Length[Variables[Lm /. First[sol]]],
     ", Umlauf ", Simplify[ip[um, P[{1, -1, 0}]]], "/", Simplify[ip[um, P[{1, 1, -2}]]], ", Gerade 1. Ordnung (lambda>0) ", a1, " Grad, kappa(x) = ", kap, ", Baum-vertraeglich: ", c3,
     If[MemberQ[{1, 11}, n - 1], StringJoin[", tan(Lage bei x) - tan(-30 Grad -+ x/2): ", ToString[FullSimplify[ip[e2, P[o[Pi/6 - y] - o[Pi/6]]]/ip[e1, P[o[Pi/6 - y] - o[Pi/6]]] - If[n - 1 == 1, Tan[-Pi/6 - y/2], Tan[-Pi/6 + y/2]], 0 < y < 1/10], InputForm]], ""]]],
  {n, Length[pairs]}];
Print["Ende k475b."];
