(* k677b (H447): unabhaengige Gegenprobe in Wolfram Language (kanonisch (e1,e2,e4), 30 Stellen). Ausgabe: k677b_out.txt
   T1: Identitaet K(Feld(sRe, g, j)) = Feld(-sRe, g^-1, -j mod 3) SYMBOLISCH in delta (K = Konjugation diag(1_8,-1_8)); cv_F/cv_S (Feld- und Stromebene) symbolisch in delta; Kontrolle G -> -G allein.
   T3: Rest der Zuordnungen Kopie<->Kante (gegenueber, Kante k, Kante k+1) gegen (gegenueber, j + s): cv-Vektoren numerisch (x = 0, x0, Raster) und Lage a(x0).
   Annahmen wie k677 (A1-A7). Konventionen wie k676b (Praefix 'Re-Felder auf n'_k', fdc, kap 1: dc = (Pi/6-x)/2, kap 2: dc = Pi/6-x). *)
(* [Vorlage k676b]: unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), 30 Stellen. Ausgabe: k676b_out.txt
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

Kc = Join[ConstantArray[1, 8], ConstantArray[-1, 8]];
Kop[v_] := Kc v;
revOf[o_] := If[o === "g", "g^-1", "g"];
cvF[V_] := {V[[3, 1 ;; 8]] . npr[[3, 1 ;; 8]], V[[1, 1 ;; 8]] . npr[[1, 1 ;; 8]], V[[2, 1 ;; 8]] . npr[[2, 1 ;; 8]]};
cvS[V_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = (p[V[[a]], V[[b]]] - p[V[[b]], V[[a]]]); d = crs[npr[[a]], npr[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
wr[a_] := Mod[a + 180, 360] - 180;
pr["=== k677b Gegenprobe (Wolfram): T1 symbolisch in delta, T3 Reste; kanonisch (e1,e2,e4), 30 Stellen ==="];
(* ---- T1 symbolisch ---- *)
pr["T1 (symbolisch in delta): K(fdc[sRe delta, order, j]) - fdc[-sRe delta, rev(order), Mod[-j,3]] -> Simplify (Komponentenliste ueber 3 Orte x 16), alle sRe, Reihenfolge, j"];
t1 = Table[Module[{A = fdc[sRe d, order, j, npr], B = fdc[-sRe d, revOf[order], Mod[-j, 3], npr], diff},
   diff = Simplify[TrigReduce[(Kop /@ A) - B]]; {sRe, order, j, diff === ConstantArray[0, {3, 16}]}], {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {j, 0, 2}];
pr["  (sRe, Reihenf., j, identisch 0): ", Flatten[t1, 2]];
pr["  Anzahl identisch: ", Count[Flatten[t1, 2][[All, 4]], True], " von 12"];
t1c = Table[Module[{A = fdc[sRe d, order, j, npr], B = fdc[-sRe d, order, jp, npr], diff}, diff = Simplify[TrigReduce[A - B]]; {sRe, order, j, jp, diff === ConstantArray[0, {3, 16}]}], {sRe, {1}}, {order, {"g", "g^-1"}}, {j, 0, 2}, {jp, 0, 2}];
pr["  Kontrolle nur G -> -G (gleiche Reihenfolge, beliebiges j') identisch 0 fuer: ", Select[Flatten[t1c, 3], Last], " (leer = nie)"];
t1d = Table[Module[{A = fdc[sRe d, order, j, npr], B = fdc[-sRe d, revOf[order], jp, npr]}, {sRe, order, j, jp, Simplify[TrigReduce[A - B]] === ConstantArray[0, {3, 16}]}], {sRe, {1}}, {order, {"g"}}, {j, 0, 2}, {jp, 0, 2}];
pr["  Kontrolle ohne K (Feld(sRe,g,j) = Feld(-sRe,g^-1,j'), j' beliebig) identisch 0 fuer: ", Select[Flatten[t1d, 3], Last], " (leer = nie)"];
t1e = Table[Module[{A = fdc[sRe d, order, j, npr], B = fdc[-sRe d, revOf[order], jp, npr]}, {sRe, order, j, jp, Simplify[TrigReduce[(Kop /@ A)[[All, 1 ;; 8]] - B[[All, 1 ;; 8]]]] === ConstantArray[0, {3, 8}]}], {sRe, {1}}, {order, {"g"}}, {j, 0, 2}, {jp, 0, 2}];
pr["  Nur Realteil (Re8): Feld8(sRe,g,j) = Feld8(-sRe,g^-1,j') identisch 0 fuer (sRe, Reihenf., j, j'): ", Select[Flatten[t1e, 3], Last]];
pr["Operator K = diag(1_8,-1_8): K(ab) - K(a) K(b) fuer symbolische a, b:"];
a8 = Array[aa, 16]; b8 = Array[bb, 16];
pr["  Automorphismus: ", Simplify[(Kop[p[a8, b8]] - p[Kop[a8], Kop[b8]])] === ConstantArray[0, 16]];
pr["  K u(al, n) = u(-al, n): ", Simplify[Kop[uu[al, npr[[1]]]] - uu[-al, npr[[1]]]] === ConstantArray[0, 16]];
(* cv symbolisch *)
pr["T1 cv_F und cv_S symbolisch in delta: cv(Feld(sRe, g, j)) = cv(Feld(-sRe, g^-1, -j)) ?"];
t1f = Table[Module[{A = fdc[sRe d, order, j, npr], B = fdc[-sRe d, revOf[order], Mod[-j, 3], npr]},
   {sRe, order, j, Simplify[TrigReduce[cvF[A] - cvF[B]]] === {0, 0, 0}, Simplify[TrigReduce[cvS[A] - cvS[B]]] === {0, 0, 0}}], {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {j, 0, 2}];
pr["  (sRe, Reihenf., j, cvF identisch, cvS identisch): ", Flatten[t1f, 2]];
pr["  Anzahl (F, S) identisch: ", {Count[Flatten[t1f, 2][[All, 4]], True], Count[Flatten[t1f, 2][[All, 5]], True]}, " von 12"];
pr["Ende T1."];

(* ---- T3 ---- *)
reF[x_, sRe_, kap_, order_, j_] := fdc[sRe (Pi/6 - x)/If[kap == 1, 2, 1], order, j, npr];
cvA[lev_, V_, asg_] := Module[{d = If[lev === "F", cvF[V], cvS[V]]}, Switch[asg, "g", d, "k", {d[[3]], d[[1]], d[[2]]}, "k1", {d[[2]], d[[3]], d[[1]]}]];
xs3 = SetPrecision[{0, 0.03, 0.0395773407, 0.045, 0.05}, prec];
pr["T3 (numerisch, 30 Stellen): max Rest ||cv(Zuordnung, j) - cv(gegenueber, j')|| ueber x in {0, 0.03, x0, 0.045, 0.05}; je (Ebene, kap, sRe, Reihenf., Zuordnung, j): j' mit Rest 0 und Shift s = (j'-j) mod 3"];
t3 = Flatten[Table[Module[{res = Table[Max[Table[Norm[cvA[lev, reF[x, sRe, kap, order, jp], "g"] - cvA[lev, reF[x, sRe, kap, order, j], asg]], {x, xs3}]], {jp, 0, 2}], jb},
   jb = First[Ordering[res]] - 1; {lev, kap, sRe, order, asg, j, jb, Mod[jb - j, 3], N[Min[res], 3]}], {lev, {"F", "S"}}, {kap, {2, 1}}, {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {asg, {"k", "k1"}}, {j, 0, 2}], 5];
Do[pr[r], {r, t3}];
pr["  Verschiebung s je (Reihenf., sRe, Zuordnung) (Menge): ", Table[{order, sRe, asg, Union[Select[t3, #[[4]] === order && #[[3]] === sRe && #[[5]] === asg &][[All, 8]]]}, {order, {"g", "g^-1"}}, {sRe, {1, -1}}, {asg, {"k", "k1"}}]];
pr["  groesster Rest ueber alle Zeilen: ", Max[t3[[All, 9]]]];
pr["T3 Lage a(x0) je Zuordnung (S, kap 1, +G, g) und (F, kap 2, +G, g^-1), j = 0,1,2; a - Z01:"];
lg[lev_, kap_, sRe_, order_, j_, asg_, x_] := lageOf[cvA[lev, reF[x, sRe, kap, order, j], asg] - cvA[lev, reF[0, sRe, kap, order, j], asg]];
Do[pr[c[[1]], " kap ", c[[2]], " sRe ", c[[3]], " ", c[[4]], " ", asg, " j ", j, ": a = ", N[lg[c[[1]], c[[2]], c[[3]], c[[4]], j, asg, x0], 12], "; a - Z01 = ", N[wr[lg[c[[1]], c[[2]], c[[3]], c[[4]], j, asg, x0] - z01[x0]], 8]],
 {c, {{"S", 1, 1, "g"}, {"F", 2, 1, "g^-1"}, {"S", 1, 1, "g^-1"}, {"F", 2, 1, "g"}}}, {asg, {"g", "k", "k1"}}, {j, 0, 2}];
pr["T1 Lage: a(Feld(sRe,g,j)) - a(Feld(-sRe,g^-1,-j)) an x0 (Ebene F kap 2, S kap 1, alle j):"];
pr[Table[{lev, kap, j, N[wr[lg[lev, kap, 1, "g", j, "g", x0] - lg[lev, kap, -1, "g^-1", Mod[-j, 3], "g", x0]], 6]}, {lev, {"F", "S"}}, {kap, {2, 1}}, {j, 0, 2}]];
pr["Ende k677b."];
