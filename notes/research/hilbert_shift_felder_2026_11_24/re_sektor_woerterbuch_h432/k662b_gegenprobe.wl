(* k662b (H432): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1, e2, e4), 30 Stellen.
   T1: Fluss S(theta) = exp(theta G), G = -L(e8)/2 - R(e8): Wirkung auf u(phi, n), Orbit tau^k V0, Kettenphase;
   T1/T2/T3: Kantenstroeme [U_a, U_b], Lage a fuer kappa = 2 (Fluss) und kappa = 1 (Strom-Lesart), j = 0, 1, 2; Ort und Vorzeichen.
   Ausgabe: k662b_out.txt. Nicht gegengerechnet: Massenfit / Winkel (Modell k525, Python), Pruefgleichung loes. *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
p[x_, y_] := mulg[x, y];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
prec = 30;
L8 = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; R8 = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -L8/2 - R8;
Sf[th_] := MatrixExp[SetPrecision[th, prec] Gm];
tN = {ee[1], ee[2], ee[4]};
x0 = SetPrecision[0.0395773407, prec]; dnu = Pi/6 - x0; tree = Pi/6;
pr["=== k662b Gegenprobe (Wolfram): T1-T3, kanonisch (e1,e2,e4), 30 Stellen ==="];
(* T1: Wirkung des Flusses *)
th1 = SetPrecision[Pi/3, prec]; th2 = 2 dnu;
pr["S(theta) u(phi,n) = u(phi - theta/2, n), Rest (theta = Pi/3, 2 dnu): ",
  Max[Table[Norm[Sf[th] . uu[SetPrecision[2 Pi k/3, prec], tN[[k + 1]]] - uu[SetPrecision[2 Pi k/3, prec] - th/2, tN[[k + 1]]]], {th, {th1, th2}}, {k, 0, 2}]] // N];
pr["Kern S(theta) e0 = cos(3theta/2) e0 - sin(3theta/2) e8: Re z bei Pi/3: ", N[(Sf[th1] . ee[0])[[1]], 10], "; bei 2 dnu: ", N[(Sf[th2] . ee[0])[[1]], 10], "; cos(3 dnu) = ", N[Cos[3 dnu], 10]];
pr["Kettenphase dc = Phase von V_0 gegen u(0, n0) (Pi/3, 2 dnu) in Grad: ", N[{ArcTan[(Sf[th1] . uu[0, tN[[1]]])[[1 ;; 8]] . tN[[1]][[1 ;; 8]], (Sf[th1] . uu[0, tN[[1]]])[[9 ;; 16]] . tN[[1]][[1 ;; 8]]]/Degree, ArcTan[(Sf[th2] . uu[0, tN[[1]]])[[1 ;; 8]] . tN[[1]][[1 ;; 8]], (Sf[th2] . uu[0, tN[[1]]])[[9 ;; 16]] . tN[[1]][[1 ;; 8]]]/Degree}, 12], " (Vorzeichen: Feldphase = -theta/2, dc = +theta/2 = +delta_nu: Faktor 1)"];
(* Kantenstroeme *)
crs[a_, b_] := (p[a, b] - p[b, a])/2;
fields[th_, order_, j_] := Module[{pos = If[order === "g", {0, 1, 2}, {0, 2, 1}]}, Table[Sf[th] . uu[SetPrecision[2 Pi (pos[[m + 1]] + j)/3, prec], tN[[m + 1]]], {m, 0, 2}]];
ca[U_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = p[U[[a]], U[[b]]] - p[U[[b]], U[[a]]]; d = crs[tN[[a]], tN[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
cvec[th_, order_, j_] := ca[fields[th, order, j]];
lage[kap_, order_, j_] := Module[{d = cvec[kap dnu, order, j] - cvec[kap tree, order, j], al, be},
  al = d[[2]] - d[[1]]; be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]; ArcTan[al, be]/Degree];
pr["Z01 = -30 - x/2 in Grad: ", N[-30 - x0/(2 Degree), 15]];
Do[pr["Lage kappa = ", kap, ", Reihenfolge g, j = ", j, ": ", N[lage[kap, "g", j], 15], " Grad"], {kap, {2, 1}}, {j, 0, 2}];
Do[pr["Lage kappa = ", kap, ", Reihenfolge g^-1, j = ", j, ": ", N[lage[kap, "g^-1", j], 15], " Grad"], {kap, {2, -2, 1, -1}}, {j, 0, 2}];
Do[pr["Lage kappa = ", kap, ", Reihenfolge g, j = ", j, ": ", N[lage[kap, "g", j], 15], " Grad"], {kap, {-2, -1}}, {j, 0, 2}];
pr["Erste Ordnung x = 10^-8 (kappa = 2, 1; g, j = 0): ", N[Module[{dd = tree - SetPrecision[10^-8, prec]}, {Block[{dnu = dd}, lage[2, "g", 0]], Block[{dnu = dd}, lage[1, "g", 0]]}], 10], " Grad"];
(* Strom-Phase *)
pr["Differenz Lage(kappa=1, g, j=0) - Z01 (Grad, soll 0): ", N[lage[1, "g", 0] - (-30 - x0/(2 Degree)), 8]];
pr["Spektrum: Re-Zustand Wurzeln Sqrt2 (Re z + cos(dnu + 2Pi k/3)): ", N[Sort[Sqrt[2] ((Sf[th2] . ee[0])[[1]] + Table[Cos[dnu + 2 Pi k/3], {k, 0, 2}])], 8], "; Brannen-Spektrum 1 + Sqrt2 Cos(dnu + 2 Pi k/3): ", N[Sort[1 + Sqrt[2] Table[Cos[dnu + 2 Pi k/3], {k, 0, 2}]], 8]];
pr["Ende k662b."];
