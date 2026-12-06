(* k735d (Nachtrag zu H504, urspruenglich als k735b gelaufen und umbenannt; gehoert zu k735c): unabhaengige Wolfram-Gegenprobe zu K0, R6, Traegerraum, K1, K3. 40-stellige Numerik.
   Indizes 1-basiert: Ort/Kopie k = 1,2,3 entspricht Python 0,1,2. S, T, C: exakte Matrizen (ON-Koordinaten, ||L(e_j)|| = 2) aus der sympy-Ausgabe des
   Python-Skripts uebernommen (nicht in Wolfram neu hergeleitet); Kontrolle (a,b,c) in der Umlauf-Eigenbasis wird in Wolfram neu aufgebaut. Gruppe Z01 (gt, gs) aus der Python-Ausgabe. *)
prec = 40;
Eij[i_, j_] := Normal[SparseArray[{i, j} -> 1, {3, 3}]];
LL = <||>;
LL["S"] = N[{{{0,0,-I},{0,0,I},{I,-I,0}}, {{0,-2/3*3^(1/2)*I,(1/3)*3^(1/2)*I},{(2/3)*3^(1/2)*I,0,(1/3)*3^(1/2)*I},{-1/3*3^(1/2)*I,-1/3*3^(1/2)*I,0}}}, prec];
LL["T"] = N[{{{-2/3*3^(1/2),0,-1/3*3^(1/2)},{0,(2/3)*3^(1/2),-1/3*3^(1/2)},{-1/3*3^(1/2),-1/3*3^(1/2),0}}, {{-2/3,2/3,1/3},{2/3,-2/3,-1/3},{1/3,-1/3,4/3}}}, prec];
LL["C"] = N[{{{-1/3*6^(1/2),0,(1/3)*6^(1/2)},{0,(1/3)*6^(1/2),(1/3)*6^(1/2)},{(1/3)*6^(1/2),(1/3)*6^(1/2),0}}, {{-1/3*2^(1/2),-2/3*2^(1/2),-1/3*2^(1/2)},{-2/3*2^(1/2),-1/3*2^(1/2),(1/3)*2^(1/2)},{-1/3*2^(1/2),(1/3)*2^(1/2),(2/3)*2^(1/2)}}}, prec];
Lk = Table[-I Table[LeviCivitaTensor[3][[k, a, b]], {a, 3}, {b, 3}], {k, 3}];
n = N[{1, 1, 1}/Sqrt[3], prec]; e1 = N[{1, -1, 0}/Sqrt[2], prec]; e2 = Cross[n, e1];
dotL[v_] := Sum[v[[k]] Lk[[k]], {k, 3}];
Lp = dotL[e1] + I dotL[e2]; Lm = dotL[e1] - I dotL[e2];
WE = DiagonalMatrix[{1, -1, 1}].Transpose[{n, Lp.n/Sqrt[2], Lm.n/Sqrt[2]}];
cz[x_] := Chop[x, 10^-25];
Print["K0 (a,b,c,Rest): ", Table[With[{B = ConjugateTranspose[WE].(LL[z][[1]] + I LL[z][[2]]).WE}, N[cz[{B[[2, 1]], B[[1, 3]], B[[3, 2]], Max[Abs[B - Eij[2, 1] B[[2, 1]] - Eij[1, 3] B[[1, 3]] - Eij[3, 2] B[[3, 2]]]]}], 8]], {z, {"S", "T", "C"}}]];
Print["K0 Norm je L(e_j): ", Table[N[Sqrt[Tr[LL[z][[j]].LL[z][[j]]]], 10], {z, {"S", "T", "C"}}, {j, 2}]];
T0 = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
zirk = {IdentityMatrix[3], T0 + T0.T0, I (T0 - T0.T0)};
hs[A_, B_] := Re[Tr[ConjugateTranspose[A].B]];
qproj[M_] := M - Sum[hs[z, M]/hs[z, z] z, {z, zirk}];
Dd = N[{{1/Sqrt[2], 1/Sqrt[6]}, {-1/Sqrt[2], 1/Sqrt[6]}, {0, -2/Sqrt[6]}}, prec];
LofO[z_, o_] := (Transpose[Dd].o)[[1]] LL[z][[1]] + (Transpose[Dd].o)[[2]] LL[z][[2]];
opp[k_] := Complement[{1, 2, 3}, {k}];
jm[{a_, b_}] := I (Eij[a, b] - Eij[b, a]); sm[{a_, b_}] := Eij[a, b] + Eij[b, a]; Pi1[a_] := Eij[a, a];
ek[k_] := UnitVector[3, k];
Print["K0 max|L_S(e_k) - Sqrt2 qproj(j_opp(k))|: ", Table[N[Max[Abs[LofO["S", ek[k]] - Sqrt[2] qproj[jm[opp[k]]]]], 5], {k, 3}]];
vec[M_] := Join[Flatten[Re[M]], Flatten[Im[M]]];
restRel[P_, mats_] := Module[{B = Transpose[vec /@ mats], y = vec[P], c}, c = LeastSquares[B, y]; Norm[y - B.c]/Norm[y]];
Print["R6 Rest Hauptfall (S,T,C x k=1..3): ", Table[N[cz[restRel[LofO[z, ek[k]], {jm[opp[k]], sm[opp[k]], Pi1[opp[k][[1]]] - Pi1[opp[k][[2]]], zirk[[1]], zirk[[2]], zirk[[3]]}]], 8], {z, {"S", "T", "C"}}, {k, 3}]];
Print["R6 andere Kanten k=1 (opp(2), opp(3)) S,T,C: ", Table[Table[With[{ed = opp[sh]}, N[restRel[LofO[z, ek[1]], {jm[ed], sm[ed], Pi1[ed[[1]]] - Pi1[ed[[2]]], zirk[[1]], zirk[[2]], zirk[[3]]}], 8]], {sh, {2, 3}}], {z, {"S", "T", "C"}}]];
Print["R6 span{j} / span{j,s}, k=1, S,T,C: ", Table[N[cz[{restRel[LofO[z, ek[1]], Join[{jm[opp[1]]}, zirk]], restRel[LofO[z, ek[1]], Join[{jm[opp[1]], sm[opp[1]]}, zirk]]}], 8], {z, {"S", "T", "C"}}]];
Print["R6 ganzer Block, S,T,C x k: ", Table[N[cz[restRel[LofO[z, ek[k]], Join[{jm[opp[k]], sm[opp[k]], Pi1[opp[k][[1]]], Pi1[opp[k][[2]]]}, zirk]]], 8], {z, {"S", "T", "C"}}, {k, 3}]];

(* ---- Teil B (zweiter Aufruf): K3, K1 (Reste, Zirkulant) ---- *)
gt = {{0, 0, -1}, {1, 0, 0}, {0, 1, 0}}; gs = {{1, 0, 0}, {0, 0, -1}, {0, -1, 0}};
Sc = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}}; Rr = {{1, 0, 0}, {0, 0, 1}, {0, 1, 0}};
dv = {{1, -1, 0}, {1, 1, -2}};
mapL[fn_] := Table[Sum[Dd[[k, j]] qproj[fn[k]], {k, 3}], {j, 2}];
mnorm[M_] := Sqrt[Sum[hs[M[[j]], M[[j]]], {j, 2}]/2];
mip[A_, B_] := Sum[hs[A[[j]], B[[j]]], {j, 2}]/2;
Sd = Transpose[Dd].Sc.Dd; Rd = Transpose[Dd].Rr.Dd;
eqRes[M_] := Max[Join[Table[Norm[Flatten[Sum[Sd[[i, j]] M[[i]], {i, 2}] - gt.M[[j]].Transpose[gt]]], {j, 2}], Table[Norm[Flatten[Sum[Rd[[i, j]] M[[i]], {i, 2}] - gs.Conjugate[M[[j]]].Transpose[gs]]], {j, 2}]]];
Print["K3 (i): eps -> Aequivarianz-Rest:"];
Do[Print["  ", eps, ": ", N[eqRes[mapL[eps[[#]] sm[opp[#]] &]], 5]], {eps, Tuples[{1, -1}, 3]}];
Li = mapL[{1, -1, 1}[[#]] sm[opp[#]] &]; Lii = mapL[Pi1[#] &];
Print["K3 Aequivarianz (i) eps=(1,-1,1): ", N[eqRes[Li], 5], ", (ii): ", N[eqRes[Lii], 5]];
Lin = 2 Li/mnorm[Li]; Liin = 2 Lii/mnorm[Lii];
Print["K3 Gram (i),(ii): ", N[cz[{mip[Lin, Lin], mip[Liin, Liin], mip[Lin, Liin]}], 8]];
Do[Print["K3 ", z, " = ", N[cz[mip[Lin, LL[z]]/4], 8], " L(i) + ", N[cz[mip[Liin, LL[z]]/4], 8], " L(ii)  (Rest ", N[Norm[Flatten[LL[z] - mip[Lin, LL[z]]/4 Lin - mip[Liin, LL[z]]/4 Liin]], 5], "); Winkel Grad ", N[ArcTan[mip[Lin, LL[z]], mip[Liin, LL[z]]]/Degree, 8]], {z, {"T", "C"}}];
cs = {{gs, Rd, "R"}, {gs.gt, Rd.Sd, "RS"}, {gs.gt.gt, Rd.Sd.Sd, "RS2"}};
Do[Print["K1 g_", cc[[3]], " Reste (e=+1 / e=-1) S,T,C: ", Table[N[{Max[Table[Norm[Flatten[cc[[1]].LL[z][[j]].Transpose[cc[[1]]] - Sum[cc[[2]][[i, j]] LL[z][[i]], {i, 2}]]], {j, 2}]], Max[Table[Norm[Flatten[cc[[1]].LL[z][[j]].Transpose[cc[[1]]] + Sum[cc[[2]][[i, j]] LL[z][[i]], {i, 2}]]], {j, 2}]]}, 5], {z, {"S", "T", "C"}}]], {cc, cs}];
Print["K1 Zirkulant g C0(d) g^T - C0(-d), max Rest: ", Table[With[{C0 = Function[d, IdentityMatrix[3] + 0.9993/Sqrt[2] (Exp[I d] T0 + Exp[-I d] T0.T0)]}, Max[Abs[g.C0[0.7].Transpose[g] - C0[-0.7]]]], {g, {gs, gs.gt, gs.gt.gt}}]];

(* ---- Teil C (dritter Aufruf): Traegerraum, aequivariant (Nullraeume per Singulaerwertzerlegung, Schwelle 1e-15) und K1-Raum ---- *)
img[z_] := Join[vec[Sqrt[2] LL[z][[1]]], vec[Sqrt[6] LL[z][[2]]]];
nullsp[M_] := Module[{u, s, v, sv, r}, {u, s, v} = SingularValueDecomposition[M]; sv = Diagonal[s]; r = Count[sv, x_ /; x > 10^-15]; {r, Transpose[v][[r + 1 ;;]]}];
rkk[m_] := If[m === {}, 0, First[nullsp[Transpose[m]]]];
traeger[fn_, nper_, label_] := Module[{np = 3 nper, LeOf, Lq, eqcols, imgs, Phi, cont, r, nsv},
  LeOf[p_, k_] := Sum[p[[(k - 1) nper + i]] fn[opp[k]][[i]], {i, nper}];
  Lq[p_, v_] := qproj[Sum[v[[k]] LeOf[p, k], {k, 3}]];
  eqcols = Table[With[{p = UnitVector[np, i]}, Join @@ Flatten[Table[{vec[Lq[p, Sc.dv[[j]]] - qproj[gt.Lq[p, dv[[j]]].Transpose[gt]]], vec[Lq[p, Rr.dv[[j]]] - qproj[gs.Conjugate[Lq[p, dv[[j]]]].Transpose[gs]]]}, {j, 2}], 1]], {i, np}];
  {r, nsv} = nullsp[Transpose[eqcols]];
  If[r === np, nsv = {}];
  Phi = Transpose[Table[With[{p = UnitVector[np, i]}, Join[vec[Lq[p, dv[[1]]]], vec[Lq[p, dv[[2]]]]]], {i, np}]];
  imgs = Table[Phi.v, {v, nsv}];
  cont = Table[rkk[Append[imgs, img[z]]] == rkk[imgs], {z, {"S", "T", "C"}}];
  Print[label, ": Parameter ", np, ", Rang ohne Aequivarianz ", rkk[Transpose[Phi]], ", aequivariante Parameter ", Length[nsv], ", aequivariantes Bild Dimension ", rkk[imgs], ", enthaelt S,T,C: ", cont];];
traeger[{jm[#], sm[#], Pi1[#[[1]]] - Pi1[#[[2]]]} &, 3, "Traeger {j,s,Pi_a-Pi_b}"];
traeger[{jm[#]} &, 1, "Traeger {j}"];
traeger[{sm[#]} &, 1, "Traeger {s}"];
traeger[{Pi1[#[[1]]] - Pi1[#[[2]]]} &, 1, "Traeger {Pi_a-Pi_b}"];
traeger[{jm[#], sm[#]} &, 2, "Traeger {j,s}"];
traeger[{jm[#], sm[#], Pi1[#[[1]]], Pi1[#[[2]]]} &, 4, "Traeger Block {j,s,Pi_a,Pi_b}"];
colsK1 = Table[Join @@ Flatten[Table[Table[vec[cc[[1]].LL[z][[j]].Transpose[cc[[1]]] + Sum[cc[[2]][[i, j]] LL[z][[i]], {i, 2}]], {j, 2}], {cc, cs}], 1], {z, {"S", "T", "C"}}];
{r1, ns1} = nullsp[Transpose[colsK1]];
Print["K1 Raum alphaS+betaT+gammaC mit g_c L(u) g_c^T = L(-R_c u), alle drei c: Rang ", r1, " von 3, Dimension ", 3 - r1, ", Basis ", N[ns1, 6]];
