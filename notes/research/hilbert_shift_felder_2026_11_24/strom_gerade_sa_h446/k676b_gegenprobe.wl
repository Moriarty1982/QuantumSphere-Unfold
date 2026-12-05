(* k676b (H446): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), 30 Stellen. Ausgabe: k676b_out.txt
   T1: J_k = [U_k+1, U_k+2] der geladenen Felder (dI = Pi/12, g, jI = 0): Phase, Betrag, Rest bezueglich n'_k; Re-Felder auf n'_k (sRe = +-1, Pi/6, alle j, g/g^-1) gegen J_k und J^rev_k;
       Pruefgleichung (2G, sigma_lam, Rest) fuer die Konfigurationen A..E; H437-Paarung mit Etikett P.
   T3: Lage a(x) (Feldebene F, kap 2; Stromebene S, kap 1 und 2) der Re-Felder auf n'_k, alle sRe, Reihenfolgen, j; gegen Z01 = -30 - x/2. s_b-Fit (Modell k525) nur in Python. *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
p[x_, y_] := mulg[x, y];
prec = 30;
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
tN = {ee[1], ee[2], ee[4]};
x0 = SetPrecision[0.0395773407, prec];
pos[order_] := If[order === "g", {0, 1, 2}, {0, 2, 1}];
fdc[dc_, order_, j_, tr_] := Table[uu[2 Pi (pos[order][[m + 1]] + j)/3 - dc, tr[[m + 1]]], {m, 0, 2}];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
nprime[tr_] := Table[Module[{d = crs[tr[[Mod[k + 1, 3] + 1]], tr[[Mod[k + 2, 3] + 1]]]}, d/Norm[d]], {k, 0, 2}];
npr = nprime[tN];
com[a_, b_] := p[a, b] - p[b, a];
Jc[U_, rev_ : False] := Table[If[rev, com[U[[Mod[k + 2, 3] + 1]], U[[Mod[k + 1, 3] + 1]]], com[U[[Mod[k + 1, 3] + 1]], U[[Mod[k + 2, 3] + 1]]]], {k, 0, 2}];
fparam[Y_, d_] := Module[{c = Y[[1 ;; 8]] . d[[1 ;; 8]], s = Y[[9 ;; 16]] . d[[1 ;; 8]]},
   {Sqrt[c^2 + s^2], ArcTan[c, s]/Degree, Norm[Y - Join[c d[[1 ;; 8]], s d[[1 ;; 8]]]]}];
restOf[Js_, Vs_] := Module[{lam = Max[0, Total[MapThread[Dot, {Js, Vs}]]/Total[MapThread[Dot, {Vs, Vs}]]]}, {lam, Sqrt[Total[(Norm[#]^2 & /@ (Js - lam Vs))]/Total[Norm[#]^2 & /@ Js]]}];
(* Pruefgleichung: G = -1/2 L(e8) - R(e8) (Spalten) *)
e8 = ee[8];
Lm = Transpose[Table[p[e8, ee[i]], {i, 0, 15}]]; Rm = Transpose[Table[p[ee[i], e8], {i, 0, 15}]];
G2 = 2 (-Lm/2 - Rm);
jab[a_, b_] := Module[{M = ConstantArray[0, {3, 3}]}, M[[a, b]] = I; M[[b, a]] = -I; M];
edges = {{1, 2}, {2, 3}, {1, 3}}; Jm = jab @@@ edges;
CFl = Flatten[Table[If[x == y, Nothing, {x, y} -> Table[Re[Tr[ConjugateTranspose[I Jm[[g]]] . (Jm[[x]] . Jm[[y]] - Jm[[y]] . Jm[[x]])]]/2, {g, 3}]], {x, 3}, {y, 3}], 1];
pgres[U_] := Module[{Y = Table[com[U[[e[[1]]]], U[[e[[2]]]]]/2, {e, edges}], Ls, Rs, lam},
   Ls = Table[com[Y[[r[[1, 1]]]], Y[[r[[1, 2]]]]], {r, CFl}];
   Rs = Table[Sum[r[[2, g]] (G2 . Y[[g]]), {g, 3}], {r, CFl}];
   lam = Total[MapThread[Dot, {Ls, Rs}]]/Total[MapThread[Dot, {Rs, Rs}]];
   {Sqrt[Total[Norm[#]^2 & /@ (Ls - lam Rs)]/Total[Norm[#]^2 & /@ Ls]], lam}];
pr["=== k676b Gegenprobe (Wolfram): T1 Aequivalenz, Pruefgleichung, T3 Lagen; kanonisch (e1,e2,e4), 30 Stellen ==="];
pr["x = ", N[x0, 15], " rad; Z01(x) = ", N[-30 - x0/Degree/2, 12], " Grad"];
pr["n'_k (Index 0..7, Vorzeichen): ", Table[{Position[npr[[k]], _?(# != 0 &)][[1, 1]] - 1, Total[npr[[k]]]}, {k, 3}]];
pr["Kontrolle |L(e8) - 2G| auf Richtungen: ", Max[Abs[(Lm - G2)[[Join[Range[2, 8], Range[10, 16]], Join[Range[2, 8], Range[10, 16]]]]]]];
(* T1 *)
Um = fdc[Pi/12, "g", 0, tN]; J0 = Jc[Um]; Jr0 = Jc[Um, True];
pr["J_k bezueglich n'_k: |J| = ", N[Table[fparam[J0[[k]], npr[[k]]][[1]], {k, 3}], 12], "; Phase [Grad] = ", N[Table[fparam[J0[[k]], npr[[k]]][[2]], {k, 3}], 12], "; Rest ausserhalb Feldform = ", Table[N[fparam[J0[[k]], npr[[k]]][[3]], 5], {k, 3}]];
Do[Module[{V = fdc[sRe Pi/6, order, j, npr], a, b},
  a = restOf[J0, V]; b = restOf[Jr0, V];
  pr["Re (n', sRe ", sRe, ", ", order, ", j ", j, "): Phasen ", N[Table[fparam[V[[k]], npr[[k]]][[2]], {k, 3}], 8], "; gegen J: lam ", N[a[[1]], 8], " Rest ", N[a[[2]], 8], "; gegen J^rev: lam ", N[b[[1]], 8], " Rest ", N[b[[2]], 8]]],
 {order, {"g", "g^-1"}}, {sRe, {1, -1}}, {j, 0, 2}];
PP = Total[Table[Outer[Times, npr[[k, 1 ;; 8]], tN[[k, 1 ;; 8]]], {k, 3}]] + (IdentityMatrix[8] - Total[Table[Outer[Times, tN[[k, 1 ;; 8]], tN[[k, 1 ;; 8]]], {k, 3}]]);
PP16 = ArrayFlatten[{{PP, 0}, {0, PP}}];
pr["H437-Paarung: Re (n, -G, g, j 0) mit Etikett P gegen J: ", N[restOf[J0, PP16 . # & /@ fdc[-Pi/6, "g", 0, tN]], 10], "; Phasen (n,-G) ", N[Table[fparam[fdc[-Pi/6, "g", 0, tN][[k]], tN[[k]]][[2]], {k, 3}], 8], ", (n',+G) ", N[Table[fparam[fdc[Pi/6, "g", 0, npr][[k]], npr[[k]]][[2]], {k, 3}], 8]];
pr["Assoziator Kopien: ", N[Norm[p[p[tN[[1]], tN[[2]]], tN[[3]]] - p[tN[[1]], p[tN[[2]], tN[[3]]]]], 6], "; Stroeme n': ", N[Norm[p[p[npr[[1]], npr[[2]]], npr[[3]]] - p[npr[[1]], p[npr[[2]], npr[[3]]]]], 6]];
pr["Pruefgleichung (2G): {Rest, lam(sigma +1)}; sigma_lam = Vorzeichen von lam"];
Do[Module[{r = pgres[fdc[c[[3]], "g", 0, c[[2]]]]}, pr[c[[1]], ": Rest ", N[r[[1]], 10], ", lam ", N[r[[2]], 10], ", sigma_lam ", Sign[Chop[N[r[[2]], 20], 10^-15]], ", |cos 6 delta| = ", N[Abs[Cos[6 c[[3]]]], 8]]],
 {c, {{"A (n', +pi/12)", npr, Pi/12}, {"B (n, -pi/12)", tN, -Pi/12}, {"C (n', +pi/6) Re Fluss-literal +G", npr, Pi/6}, {"D (n, -pi/6) H437-Paarung", tN, -Pi/6}, {"E (n, +pi/12) Im-Baum", tN, Pi/12},
     {"F (n', +pi/6 - phi) Re bei x = phi", npr, Pi/6 - x0}}}];
(* T3 *)
cvF[V_] := {V[[3, 1 ;; 8]] . npr[[3, 1 ;; 8]], V[[1, 1 ;; 8]] . npr[[1, 1 ;; 8]], V[[2, 1 ;; 8]] . npr[[2, 1 ;; 8]]};
cvS[V_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = com[V[[a]], V[[b]]]; d = crs[npr[[a]], npr[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, edges}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
wr[a_] := Mod[a + 180, 360] - 180;
reF[x_, sRe_, kap_, order_, j_] := fdc[sRe (Pi/6 - x)/If[kap == 1, 2, 1], order, j, npr];
lageR[lev_, kap_, sRe_, order_, j_, x_] := With[{cv = If[lev === "F", cvF, cvS]}, lageOf[cv[reF[x, sRe, kap, order, j]] - cv[reF[0, sRe, kap, order, j]]]];
h = SetPrecision[10^-10, prec];
pr["Lage a(x) der Re-Felder auf n'_k: Ebene, kap, sRe, Reihenf., j -> a(phi), a - Z01, da/dx, max|a-Z01| (9 Punkte), Treffer"];
Do[Module[{f = Function[x, lageR[lev, kap, sRe, order, j, x]], a, da, xs, dam},
   a = f[x0]; da = (f[x0 + h] - f[x0 - h])/(2 h)/(180/Pi);
   xs = Table[SetPrecision[xx, prec], {xx, 0.03, 0.05, 0.0025}]; dam = Max[Table[Abs[wr[f[xx] - z01[xx]]], {xx, xs}]];
   pr[lev, " kap ", kap, " sRe ", sRe, " ", order, " j ", j, ": a = ", N[a, 12], "; a - Z01 = ", N[wr[a - z01[x0]], 8], "; da/dx = ", N[da, 10], "; max = ", N[dam, 4], "; Treffer: ", dam < 2*^-6 && Abs[da + 1/2] < 2*^-5]],
 {lev, {"F", "S"}}, {kap, {2, 1}}, {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {j, 0, 2}];
pr["Ende k676b."];
