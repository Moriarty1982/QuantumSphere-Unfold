(* k678b (H448): unabhaengige Gegenprobe in Wolfram Language. Ausgabe: k678b_out.txt
   Teil (1) = Definitionen, Teil (2) = T1 (Form S: lam, sigma, Rest SYMBOLISCH in delta fuer Re-Stroeme auf Geradentripeln beider Orientierungen und alle sRe, Reihenfolgen, j),
   Teil (3) = T3 (Lage a(x) der Konfigurationen (S, kap 1, +G, g/g^-1, j = 0), numerisch). Teile (2) und (3) laufen je mit Teil (1) (zustandsloser Kernel, Zeitlimit 60 s).
   Form S wie k678: Y_(01) = V_2, Y_(12) = V_0, Y_(02) = -V_1; [Y_e, Y_f] = lam c_ef^g (2G) Y_g; Strukturkonstanten c aus k510/k512 (CFl). Konventionen wie k676b/k677b: Re-Strom V_k = u(2 Pi (pos+j)/3 - dc, n_k). *)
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
formS[K_] := Module[{Ls, Rs, lam, rest}, {Ls, Rs} = lsrs[edgeY[K]]; lam = Simplify[TrigReduce[Total[Flatten[Ls*Rs]]]/Total[Flatten[Rs*Rs]]];
   rest = Simplify[TrigReduce[Total[Flatten[(Ls - lam Rs)^2]]]/Total[Flatten[Ls^2]]]; {lam, rest}];
nrmN[v_] := Norm[v];
tN = {ee[1], ee[2], ee[4]};
npr = nprime[tN];
x0 = SetPrecision[0.0395773407, 20];
cvS[V_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = com[V[[a]], V[[b]]]; d = crs[npr[[a]], npr[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
wr[a_] := Mod[a + 180, 360] - 180;
(* ===== (2) T1 symbolisch ===== *)
pr["=== k678b T1: Form S an Re-Stroemen, lam und Rest symbolisch in delta (dc = delta) ==="];
trP = {ee[1], ee[2], ee[3]}; trM = {ee[1], ee[2], -ee[3]};
Do[Module[{res = formS[fdc[sRe d, order, j, tr[[2]]]]}, pr["  o(", tr[[1]], ") sRe ", sRe, " ", order, " j ", j, ": lam = ", res[[1]], "; Rest^2 = ", res[[2]]]],
  {tr, {{"+1: (e1,e2,e3)", trP}, {"-1: (e1,e2,-e3)", trM}}}, {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {j, {0, 1}}];
pr["  n' der (N)-Kette (e1,e2,e4): "];
Do[Module[{res = formS[fdc[sRe d, "g", 0, npr]]}, pr["    sRe ", sRe, ": lam = ", res[[1]], "; Rest^2 = ", res[[2]]]], {sRe, {1, -1}}];
pr["  Auswertung bei delta = Pi/6 (kap 2, x = 0), delta = Pi/12 (kap 1, x = 0), delta = (Pi/6 - x0)/2 (kap 1, x0): sigma_lam = Sign[lam]"];
Do[Module[{res = formS[fdc[sRe d, "g", 0, tr[[2]]]]}, pr["    o ", tr[[1]], " sRe ", sRe, ": ", Table[{N[dv, 8], N[res[[1]] /. d -> dv, 10], N[Sqrt[res[[2]] /. d -> dv], 10], Sign[Chop[N[res[[1]] /. d -> dv, 20]]]}, {dv, {Pi/6, Pi/12, (Pi/6 - x0)/2, Pi/6 - x0}}]]],
  {tr, {{"+1", trP}, {"-1", trM}}}, {sRe, {1, -1}}];
pr["  Im-Kontrolle (dI = Pi/12, (N)): Form S an K = 1/2 [U_k+1, U_k+2]: lam = ", Module[{U = fdc[Pi/12, "g", 0, tN], K}, K = Table[com[U[[Mod[k + 1, 3] + 1]], U[[Mod[k + 2, 3] + 1]]]/2, {k, 0, 2}]; Simplify[formS[K]]]];
(* ===== (3) T3 Lage ===== *)
pr["=== k678b T3: Lage a(x) der Konfigurationen (S, kap 1, sRe, Reihenf., j = 0) ==="];
reF[x_, sRe_, kap_, order_, j_] := fdc[sRe (Pi/6 - x)/If[kap == 1, 2, 1], order, j, npr];
lg[kap_, sRe_, order_, j_, x_] := lageOf[cvS[reF[x, sRe, kap, order, j]] - cvS[reF[0, sRe, kap, order, j]]];
Do[Module[{a = lg[c[[1]], c[[2]], c[[3]], 0, x0], h = SetPrecision[10^-8, 20], da},
   da = (lg[c[[1]], c[[2]], c[[3]], 0, x0 + h] - lg[c[[1]], c[[2]], c[[3]], 0, x0 - h])/(2 h)/Degree^-1;
   pr["  kap ", c[[1]], " sRe ", c[[2]], " ", c[[3]], " j 0: a = ", N[a, 14], " Grad; a - Z01 = ", N[wr[a - z01[x0]], 8], "; da/dx = ", N[da, 10]]],
  {c, {{1, 1, "g"}, {1, 1, "g^-1"}, {1, -1, "g"}, {1, -1, "g^-1"}, {2, 1, "g"}, {2, 1, "g^-1"}}}];
pr["  Z01(x0) = ", N[z01[x0], 14], "; Zuordnung 'gegenueber', Raster-Kontrolle x = 0.03, 0.05 fuer (1, +1, g): a - Z01 = ", Table[N[wr[lg[1, 1, "g", 0, SetPrecision[xx, 20]] - z01[SetPrecision[xx, 20]]], 8], {xx, {0.03, 0.05}}]];
pr["Ende k678b."];
