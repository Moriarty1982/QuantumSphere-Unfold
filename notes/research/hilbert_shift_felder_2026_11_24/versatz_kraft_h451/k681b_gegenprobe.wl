(* k681b (Gegenprobe H451): exakte Rechnung zu k681. Teil A (Fourier-Koeffizienten symbolisch), Teil B (Rang des affinen aequivarianten Systems symbolisch).
   Ausfuehrung: Wolfram-Kernel des MCP-Evaluators (zustandslos); zwei Bloecke, A und B (B mit eigenem Vorspann), je < 60 s. Alle Print-Ausgaben in k681b_out.txt. *)

(* ===== BLOCK A ===== *)
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}];
F[d_] := Table[6 Sin[6 d] (-Sin[d + 2 Pi k/3]), {k, 0, 2}];
fc[f_, n_] := Simplify[(1/Pi) Integrate[f Cos[n d], {d, 0, 2 Pi}]];
fs[f_, n_] := Simplify[(1/Pi) Integrate[f Sin[n d], {d, 0, 2 Pi}]];
Print["A: F_k als Summe (TrigReduce): ", TrigReduce[F[d]]];
Print["A: Vergleich mit -3[cos(5d - 2Pi k/3) - cos(7d + 2Pi k/3)]: ", Simplify[F[d] - Table[-3 (Cos[5 d - 2 Pi k/3] - Cos[7 d + 2 Pi k/3]), {k, 0, 2}]]];
Do[Print["A: F, Harmonische n=", n, ": cos-Koeff ", Table[fc[F[d][[k]], n], {k, 1, 3}], ", sin-Koeff ", Table[fs[F[d][[k]], n], {k, 1, 3}]], {n, 0, 8}];
Print["A: F, Rest nach Abzug von n = 0, 1 (Quadratintegral/Pi) = ", Simplify[Integrate[F[d].F[d], {d, 0, 2 Pi}]/Pi], " ; Quadratintegral selbst: ", Simplify[Integrate[F[d].F[d], {d, 0, 2 Pi}]/Pi]];
Print["A: Anteil n=0,1 an F: Integral F_k dd = ", Table[Integrate[F[d][[k]], {d, 0, 2 Pi}], {k, 1, 3}]];
nN[d_] := Table[(Pi/6 - d) (-Sin[Pi/6 + 2 Pi k/3]), {k, 0, 2}];
Do[Print["A: N, Harmonische n=", n, ": cos-Koeff ", Simplify[Table[fc[nN[d][[k]], n], {k, 1, 3}]], ", sin-Koeff ", Simplify[Table[fs[nN[d][[k]], n], {k, 1, 3}]]], {n, 0, 3}];
Print["A: N, sin-Koeff allgemein n>=1, Komponente k=0: ", Simplify[fs[(Pi/6 - d) c0, n], Element[n, Integers] && n >= 1]];
Print["A: Kontrolle Delta o: Harmonische n=1: ", Simplify[Table[fc[o[d][[k]], 1], {k, 1, 3}]], " ", Simplify[Table[fs[o[d][[k]], 1], {k, 1, 3}]], "; n=5: ", Table[fc[o[d][[k]], 5], {k, 1, 3}]];
Print["A: Nicht affin, da F keinen Anteil in n = 0, 1 hat (alle Koeffizienten 0) und F != 0: ", Simplify[F[1] =!= {0, 0, 0}]];

(* ===== BLOCK B ===== *)
E2m[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[p_, q_] := I (E2m[p, q] - E2m[q, p]);
jb = {jj[0, 1], jj[1, 2], jj[0, 2]};
ipr[A_, B_] := Simplify[Tr[ConjugateTranspose[A].B]];
coefs[A_] := Table[ipr[jb[[i]], A]/2, {i, 3}];
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; fam = {Tm, Tm.Tm, -Tm, -Tm.Tm};
actg[g_, K_, M_] := g.If[K, Conjugate[M], M].Transpose[g];
repm[g_, K_] := Transpose[Table[coefs[actg[g, K, jb[[j]]]], {j, 3}]];
gens = {};
Do[Module[{gm = ConstantArray[0, {3, 3}]},
   Do[gm[[perm[[i]], i]] = sg[[i]], {i, 3}];
   Do[If[AnyTrue[fam, (actg[gm, K, Tm] === #) &], AppendTo[gens, {gm, K}]], {K, {False, True}}]],
  {perm, Permutations[{1, 2, 3}]}, {sg, Select[Tuples[{1, -1}, 3], First[#] == 1 &]}];
reps = {#[[1]], #[[2]], repm[#[[1]], #[[2]]]} & /@ gens;
ordr[M_] := Catch[Do[If[MatrixPower[M, n] === IdentityMatrix[3], Throw[n]], {n, 1, 6}]; 0];
pairs = Flatten[Table[If[ordr[a[[3]]] === 3 && ordr[b[[3]]] === 2 && b[[3]].a[[3]].b[[3]] === a[[3]].a[[3]], {{a, b}}, {}], {a, reps}, {b, reps}], 2];
Sc = Table[If[i == Mod[j, 3] + 1, 1, 0], {i, 3}, {j, 3}];
Rr = Table[If[i == Mod[1 - j, 3] + 1, 1, 0], {i, 3}, {j, 3}];
Dm = Transpose[{{1, -1, 0}/Sqrt[2], {1, 1, -2}/Sqrt[6]}];
oB = {Sqrt[3]/2, -Sqrt[3]/2, 0};
Print["B: Paare (t,s): ", Length[pairs], "; o_Baum = ", oB, ", Summe = ", Total[oB]];
av = Array[a, {3, 3}]; bv = Array[bb, 3]; unk = Flatten[{av, bv}];
effdim[eqs_] := Module[{ns, imgs},
  ns = NullSpace[Normal[CoefficientArrays[Flatten[eqs], unk][[2]]]];
  If[ns === {}, 0, imgs = Table[Module[{A = Partition[v[[1 ;; 9]], 3], b = v[[10 ;; 12]]}, Join[Flatten[A.Dm], b]], {v, ns}]; MatrixRank[imgs]]];
res = Table[Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], eqEq, eqBase, e1, e2, e3},
   eqEq = {av.Sc - Mt.av, av.Rr - Ms.av};
   eqBase = {av.oB + bv};
   e1 = Join[eqEq, {Mt.bv - bv, Ms.bv - bv}, eqBase];  (* a: streng, b invariant *)
   e2 = Join[eqEq, eqBase];                              (* b: A aequivariant, b frei *)
   e3 = Join[eqEq, {bv}];                                (* c: Hom_S3, b = 0 *)
   {n, 12 - MatrixRank[Normal[CoefficientArrays[Flatten[e1], unk][[2]]]], effdim[e1], 12 - MatrixRank[Normal[CoefficientArrays[Flatten[e2], unk][[2]]]], effdim[e2], 12 - MatrixRank[Normal[CoefficientArrays[Flatten[e3], unk][[2]]]], effdim[e3]}], {n, Length[pairs]}];
Print["B: je Zuordnung {n, raw(a), eff(a), raw(b), eff(b), raw(c), eff(c)}:"];
Do[Print["B: ", r], {r, res}];
Print["B: eff(b) = 1 fuer alle 12: ", AllTrue[res, #[[5]] == 1 &], "; eff(a) = 0 fuer alle: ", AllTrue[res, #[[3]] == 0 &], "; eff(c) = 1 fuer alle: ", AllTrue[res, #[[7]] == 1 &]];
