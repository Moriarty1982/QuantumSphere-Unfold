(* k667b (H437): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), 30 Stellen.
   T1: J_k = [U_k+1, U_k+2] der geladenen Felder (dI = Pi/12, g, jI = 0): Phase und Betrag bezueglich n'_k, Rest gegen Re-Feld V_k (dcV = Pi/6, sRe = +-1; Richtungs-Etikett P: n_k -> n'_k, kein Automorphismus), Antikommutator.
   T3: Lagen a(x) der Kantenstroeme geladener Felder bei dI(x) = sig (Pi/6 - x)/2, j = 0..2, gegen Z01 = -30 - x/2; da/dx; Pruefwerte Kettenbaum K bei dI(x).
   Nicht gegengerechnet: s_b-Fit/B2-Partner (Modell k525, Python), Pruefgleichung (1344 Faelle), Textsuche. Ausgabe: k667b_out.txt *)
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
fdc[dc_, order_, j_] := Table[uu[2 Pi (pos[order][[m + 1]] + j)/3 - dc, tN[[m + 1]]], {m, 0, 2}];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
ca[U_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = p[U[[a]], U[[b]]] - p[U[[b]], U[[a]]]; d = crs[tN[[a]], tN[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
wr[a_] := Mod[a + 180, 360] - 180;
lageI[sig_, x_, order_, j_] := lageOf[ca[fdc[sig (Pi/6 - x)/2, order, j]] - ca[fdc[sig Pi/12, order, j]]];
pr["=== k667b Gegenprobe (Wolfram): T1 Strom J_k, T3 Lagen, kanonisch (e1,e2,e4), 30 Stellen ==="];
pr["x = ", N[x0, 15], " rad; Z01(x) = ", N[z01[x0], 12], " Grad"];
(* T1 *)
Um = fdc[Pi/12, "g", 0];
Jc = Table[p[Um[[Mod[k + 1, 3] + 1]], Um[[Mod[k + 2, 3] + 1]]] - p[Um[[Mod[k + 2, 3] + 1]], Um[[Mod[k + 1, 3] + 1]]], {k, 0, 2}];
npr = Table[Module[{d = crs[tN[[Mod[k + 1, 3] + 1]], tN[[Mod[k + 2, 3] + 1]]][[1 ;; 8]]}, d/Norm[d]], {k, 0, 2}];
pr["n'_k (Index der Komponente 0..7): ", Table[Position[npr[[k]], _?(# != 0 &)][[1, 1]] - 1, {k, 3}], " Vorzeichen ", Table[Total[npr[[k]]], {k, 3}]];
pr["|J_k| = ", N[Norm /@ Jc, 12], "; Phase bezueglich n'_k [Grad] = ", Table[N[ArcTan[Jc[[k, 1 ;; 8]] . npr[[k]], Jc[[k, 9 ;; 16]] . npr[[k]]]/Degree, 12], {k, 3}], "; Rest ausserhalb der Feldform = ", Table[N[Norm[Jc[[k]] - Join[(Jc[[k, 1 ;; 8]] . npr[[k]]) npr[[k]], (Jc[[k, 9 ;; 16]] . npr[[k]]) npr[[k]]]], 5], {k, 3}]];
pr["Assoziator |(ab)c - a(bc)| Kopien: ", N[Norm[p[p[tN[[1]], tN[[2]]], tN[[3]]] - p[tN[[1]], p[tN[[2]], tN[[3]]]]], 6], "; Stroeme (n'_k): ", N[Module[{q = Map[Join[#, ConstantArray[0, 8]] &, npr]}, Norm[p[p[q[[1]], q[[2]]], q[[3]]] - p[q[[1]], p[q[[2]], q[[3]]]]]], 6]];
PP = Total[Table[Outer[Times, npr[[k]], tN[[k, 1 ;; 8]]], {k, 3}]] + (IdentityMatrix[8] - Total[Table[Outer[Times, tN[[k, 1 ;; 8]], tN[[k, 1 ;; 8]]], {k, 3}]]);
PP16 = ArrayFlatten[{{PP, 0}, {0, PP}}];
restOf[Js_, Vs_] := Module[{lam = Max[0, Total[MapThread[Dot, {Js, Vs}]]/Total[MapThread[Dot, {Vs, Vs}]]]}, {lam, Sqrt[Total[(Norm[#]^2 & /@ (Js - lam Vs))]/Total[Norm[#]^2 & /@ Js]]}];
Do[Module[{V = fdc[sRe dc, "g", 0], r}, r = restOf[Jc, PP16 . # & /@ V];
  pr["Rest J gegen P V(dcV = ", N[dc/Degree, 6], " Grad, sRe = ", sRe, ", g, j 0): lam = ", N[r[[1]], 12], ", rel. Rest = ", N[r[[2]], 8], "; roh ohne P: ", N[restOf[Jc, V], 8]]],
 {dc, {Pi/6, Pi/12}}, {sRe, {1, -1}}];
Do[Module[{UJ = fdc[Pi/12, "g", jI], JJ, r}, JJ = Table[p[UJ[[Mod[k + 1, 3] + 1]], UJ[[Mod[k + 2, 3] + 1]]] - p[UJ[[Mod[k + 2, 3] + 1]], UJ[[Mod[k + 1, 3] + 1]]], {k, 0, 2}];
  pr["jI = ", jI, ": Rest gegen P V(Pi/6, sRe -1, g, j): ", Table[N[restOf[JJ, PP16 . # & /@ fdc[-Pi/6, "g", j]][[2]], 6], {j, 0, 2}]]], {jI, 0, 2}];
pr["Antikommutator max |.|: ", N[Max[Table[Max[Abs[p[Um[[Mod[k + 1, 3] + 1]], Um[[Mod[k + 2, 3] + 1]]] + p[Um[[Mod[k + 2, 3] + 1]], Um[[Mod[k + 1, 3] + 1]]]]], {k, 0, 2}]], 5]];
(* T3 *)
h = SetPrecision[10^-10, prec];
Do[Module[{f = Function[x, lageI[sig, x, "g", j]], a, da, xs, dam},
  a = f[x0]; da = (f[x0 + h] - f[x0 - h])/(2 h)/(180/Pi);
  xs = Table[SetPrecision[xx, prec], {xx, 0.03, 0.05, 0.0025}]; dam = Max[Table[Abs[wr[f[xx] - z01[xx]]], {xx, xs}]];
  pr["sig = ", sig, ", j = ", j, ": a(phi) = ", N[a, 12], "; a - Z01 = ", N[wr[a - z01[x0]], 8], "; da/dx = ", N[da, 10], "; max|a-Z01| (9 Punkte) = ", N[dam, 4], "; Treffer: ", dam < 2*^-6 && Abs[da + 1/2] < 2*^-5]],
 {sig, {1, -1}}, {j, 0, 2}];
(* Kettenbaum bei dI(x) *)
n3 = p[p[tN[[1]], tN[[2]]], tN[[3]]];
kette[d_] := Module[{U = Table[uu[2 Pi k/3 - d, tN[[k + 1]]], {k, 0, 2}], W, v, c2}, W = p[p[U[[1]], U[[2]]], U[[3]]]; v = p[n3, W]; c2 = v[[1]]^2/(v[[1]]^2 + v[[9]]^2); {c2, 1/(3 c2), Norm[Delete[v, {{1}, {9}}]]}];
Do[Module[{d = (Pi/6 - xx)/2, k}, k = kette[d]; pr["Kettenbaum dI(x = ", N[xx, 6], ") = ", N[d/Degree, 10], " Grad: cos^2 = ", N[k[[1]], 12], ", K = ", N[k[[2]], 12], ", K = 2/3: ", Abs[k[[2]] - 2/3] < 10^-20, "; Pruefgleichung |cos 6 dI| = ", N[Abs[Cos[6 d]], 8]]], {xx, {0, 0.03, x0, 0.05}}];
pr["Ende k667b."];
