(* k679b (H449): unabhaengige Gegenprobe in Wolfram Language. Ausgabe: k679b_out.txt
   Teil (1) = Definitionen, Teil (2) = T1 (Kommutator-Strom K_k = 1/2 [W_k+1, W_k+2] symbolisch in allgemeinen Phasen a, b, c; lam/Rest^2 der Pruefgleichung symbolisch in delta),
   Teil (3) = T2 fuer die konsistenten Lesarten (Pruefgleichung bei delta = Pi/12; Lage a(phi), da/dx; Z01; Variante W). Teile (2), (3) laufen je mit Teil (1) (zustandsloser Kernel, Zeitlimit 60 s).
   Felder W_k = u(2 Pi (pos_k + j)/3 - sRe delta, n_k); Pruefgleichung Y_ab = 1/2 [W_a,W_b] (Ebene F = S, siehe k679); Lage: cvS (Komponenten der echten Kommutator-Stroeme entlang n'). *)
(* ===== (1) Definitionen ===== *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
p[x_, y_] := mulg[x, y];
com[a_, b_] := p[a, b] - p[b, a];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
pos[order_] := If[order === "g", {0, 1, 2}, {0, 2, 1}];
fdc[dc_, order_, j_, tr_] := Table[uu[2 Pi (pos[order][[m + 1]] + j)/3 - dc, tr[[m + 1]]], {m, 0, 2}];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
nprime[tr_] := Table[Module[{d = crs[tr[[Mod[k + 1, 3] + 1]], tr[[Mod[k + 2, 3] + 1]]]}, d/Norm[d]], {k, 0, 2}];
Lm = Transpose[Table[p[ee[8], ee[i]], {i, 0, 15}]]; Rm = Transpose[Table[p[ee[i], ee[8]], {i, 0, 15}]];
G2 = 2 (-1/2 Lm - Rm);
cf = {{0, 1} -> {0, 0, 1}, {0, 2} -> {0, -1, 0}, {1, 0} -> {0, 0, -1}, {1, 2} -> {1, 0, 0}, {2, 0} -> {0, 1, 0}, {2, 1} -> {-1, 0, 0}};
edgeY[K_] := {K[[3]], K[[1]], -K[[2]]};
lsrs[Y_] := Module[{Ls, Rs}, Ls = Table[com[Y[[r[[1, 1]] + 1]], Y[[r[[1, 2]] + 1]]], {r, cf}];
   Rs = Table[Sum[r[[2, g + 1]] (G2 . Y[[g + 1]]), {g, 0, 2}], {r, cf}]; {Ls, Rs}];
formS[Y_] := Module[{Ls, Rs, lam, rest}, {Ls, Rs} = lsrs[Y]; lam = Simplify[TrigReduce[Total[Flatten[Ls*Rs]]]/Total[Flatten[Rs*Rs]]];
   rest = Simplify[TrigReduce[Total[Flatten[(Ls - lam Rs)^2]]]/Total[Flatten[Ls^2]]]; {lam, rest}];
Kcur[W_] := Table[(1/2) com[W[[Mod[k + 1, 3] + 1]], W[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
fieldY[W_] := {(1/2) com[W[[1]], W[[2]]], (1/2) com[W[[2]], W[[3]]], (1/2) com[W[[1]], W[[3]]]};
tN = {ee[1], ee[2], ee[4]}; trP = {ee[1], ee[2], ee[3]}; trM = {ee[2], ee[1], ee[3]};
x0 = SetPrecision[0.0395773407, 30];
cvS[V_, tr_] := Module[{npr = tr}, Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = com[V[[a]], V[[b]]]; d = crs[npr[[a]], npr[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}]];
cvF[V_, tr_] := {V[[3, 1 ;; 8]] . tr[[3, 1 ;; 8]], V[[1, 1 ;; 8]] . tr[[1, 1 ;; 8]], V[[2, 1 ;; 8]] . tr[[2, 1 ;; 8]]};
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
wr[a_] := Mod[a + 180, 360] - 180;
dlt[d0_, x_] := If[d0 === "12", (Pi/6 - x)/2, Pi/6 - x];
Wf[d0_, x_, tr_, sRe_, order_, j_] := fdc[sRe dlt[d0, x], order, j, tr];
lage[lev_, d0_, sRe_, order_, j_, tr_, x_] := Module[{f = If[lev === "F", cvF, cvS]}, lageOf[f[Wf[d0, x, tr, sRe, order, j], tr] - f[Wf[d0, 0, tr, sRe, order, j], tr]]];
dadx[lev_, d0_, sRe_, order_, j_, tr_, x_] := Module[{h = SetPrecision[10^-8, 30]}, (lage[lev, d0, sRe, order, j, tr, x + h] - lage[lev, d0, sRe, order, j, tr, x - h])/(2 h)/(180/Pi)];
(* ===== (2) T1 ===== *)
pr["=== k679b T1: Kommutator-Strom K_k = 1/2 [W_k+1, W_k+2] mit allgemeinen Phasen ==="];
Do[Module[{tr = trs[[2]], W, K, npr, Wk, d, cc, ss, res},
  W = {uu[a, tr[[1]]], uu[b, tr[[2]]], uu[c, tr[[3]]]}; K = Kcur[W]; npr = nprime[tr];
  pr["  Richtungen ", trs[[1]], ":"];
  Do[d = npr[[k + 1]]; cc = Simplify[K[[k + 1, 1 ;; 8]] . d[[1 ;; 8]]]; ss = Simplify[K[[k + 1, 9 ;; 16]] . d[[1 ;; 8]]]; res = Simplify[Norm[K[[k + 1]] - Join[cc d[[1 ;; 8]], ss d[[1 ;; 8]]]]^2];
   pr["    k = ", k, ": Re-Teil = ", cc, "; Im-Teil = ", ss, "; Rest^2 = ", res], {k, 0, 2}]],
 {trs, {{"Gerade (e1,e2,e3)", trP}, {"ohne Gerade (e1,e2,e4)", tN}}}];
pr["  Lesart: Re-Teil = Cos[Summe der beiden anderen Phasen], Im-Teil = -Sin[Summe] (k = 0: b + c; k = 1: c + a; k = 2: a + b) -> p_K = -(Summe), Betrag 1."];
pr["=== k679b T1: Pruefgleichung Y = 1/2 [W_a, W_b] (Ebene F = S), lam und Rest^2 symbolisch in delta (x = 0, sRe = +1, j = 0) ==="];
d = Symbol["d"];
Do[Module[{res = formS[fieldY[fdc[d, order, 0, tr[[2]]]]]}, pr["  ", tr[[1]], ", ", order, ", j 0: lam = ", res[[1]], "; Rest^2 = ", res[[2]]]],
  {tr, {{"Gerade o=+1 (e1,e2,e3)", trP}, {"Gerade o=-1 (e2,e1,e3)", trM}, {"ohne Gerade (e1,e2,e4)", tN}}}, {order, {"g", "g^-1"}}];
pr["  Strom-Ebene (Form S an den echten K_k) gleich: "];
Do[Module[{res = formS[edgeY[Kcur[fdc[d, "g", 0, tr[[2]]]]]]}, pr["  ", tr[[1]], ", g, j 0: lam = ", res[[1]], "; Rest^2 = ", res[[2]]]],
  {tr, {{"Gerade o=+1", trP}, {"ohne Gerade", tN}}}];
pr["  Form W (W selbst als Y, k678-Lesart), g, j 0: "];
Do[Module[{res = formS[edgeY[fdc[d, "g", 0, tr[[2]]]]]}, pr["  ", tr[[1]], ": lam = ", res[[1]], "; Rest^2 = ", res[[2]]]],
  {tr, {{"Gerade o=+1", trP}, {"ohne Gerade", tN}}}];
(* ===== (3) T2 konsistente Lesarten ===== *)
pr["=== k679b T2: konsistente Lesarten (delta = Pi/12, g, +G, j = 0) und Gegenstuecke ==="];
Do[Module[{tr = trs[[2]], W0 = Wf["12", 0, trs[[2]], 1, "g", 0], res},
  res = formS[fieldY[W0]];
  pr["  ", trs[[1]], ": delta = Pi/12, g, +G, j 0: lam = ", res[[1]], ", Rest^2 = ", res[[2]], "; Lage S: a(phi) = ", N[lage["S", "12", 1, "g", 0, tr, x0], 20], ", Z01 = ", N[z01[x0], 20], ", Differenz = ", N[wr[lage["S", "12", 1, "g", 0, tr, x0] - z01[x0]], 5],
     ", da/dx = ", N[dadx["S", "12", 1, "g", 0, tr, x0], 12], "; Lage F: a(phi) = ", N[lage["F", "12", 1, "g", 0, tr, x0], 12], ", da/dx = ", N[dadx["F", "12", 1, "g", 0, tr, x0], 8]]],
 {trs, {{"Gerade o=+1", trP}, {"Gerade o=-1", trM}, {"ohne Gerade (N)", tN}}}];
pr["  Gegenstuecke: delta = Pi/6, g^-1, +G, j 0 (Lage F getroffen, Pruefgleichung nicht exakt):"];
Do[Module[{tr = trs[[2]], W0 = Wf["6", 0, trs[[2]], 1, "g^-1", 0], res},
  res = formS[fieldY[W0]];
  pr["  ", trs[[1]], ": lam = ", res[[1]], ", Rest^2 = ", res[[2]], "; Lage F: a(phi) = ", N[lage["F", "6", 1, "g^-1", 0, tr, x0], 20], ", da/dx = ", N[dadx["F", "6", 1, "g^-1", 0, tr, x0], 12], "; Lage S: a(phi) = ", N[lage["S", "6", 1, "g^-1", 0, tr, x0], 12], ", da/dx = ", N[dadx["S", "6", 1, "g^-1", 0, tr, x0], 8],
     "; Form W: ", formS[edgeY[W0]]]],
 {trs, {{"Gerade o=+1", trP}, {"Gerade o=-1", trM}, {"ohne Gerade (N)", tN}}}];
pr["  Antikommutator-Kontrolle entfaellt (Python: Rest 1)."];
