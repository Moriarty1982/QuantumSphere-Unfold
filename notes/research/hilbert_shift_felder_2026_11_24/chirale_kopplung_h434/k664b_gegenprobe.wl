(* k664b (H434): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), 30 Stellen.
   T1/T2: Lagen a(x) = lage(Strom(x)-Strom(0)) fuer kappa = 1, 2 ueber (sRe, Reihenfolge, j); Vergleich mit Z01 und 180-Z01 (Familien); K-Abbildung.
   T3/T4: W = Sum_m <V_Re,m, Op V_Im,m> (Hermitesch, I = Phase e^{I pi/2} auf den Richtungen), Op = G = -L/2 - R, L(e8), R(e8); Spiegel C = diag(1^8,-1^8).
   Nicht gegengerechnet: Massenfit/Winkel/s_b (Modell k525, Python). Ausgabe: k664b_out.txt *)
pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
p[x_, y_] := mulg[x, y];
prec = 30;
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
tN = {ee[1], ee[2], ee[4]};
x0 = SetPrecision[0.0395773407, prec]; Dm = SetPrecision[Pi/12, prec];
dcRe[x_] := Pi/6 - x;
pos[order_] := If[order === "g", {0, 1, 2}, {0, 2, 1}];
fdc[dc_, order_, j_] := Table[uu[2 Pi (pos[order][[m + 1]] + j)/3 - dc, tN[[m + 1]]], {m, 0, 2}];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
ca[U_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = p[U[[a]], U[[b]]] - p[U[[b]], U[[a]]]; d = crs[tN[[a]], tN[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01 = -30 - x0/(2 Degree);
ure[x_, kap_, sRe_, order_, j_] := fdc[sRe dcRe[x]/(2/kap), order, j];
lage[kap_, sRe_, order_, j_] := lageOf[ca[ure[x0, kap, sRe, order, j]] - ca[ure[0, kap, sRe, order, j]]];
wr[a_] := Mod[a + 180, 360] - 180;
famOf[a_] := Module[{o = {}}, Do[If[Abs[wr[a - (z01 + 120 k)]] < 2*^-3, AppendTo[o, "Z01+" <> ToString[120 k]]]; If[Abs[wr[a - (180 - z01 + 120 k)]] < 2*^-3, AppendTo[o, "180-Z01+" <> ToString[120 k]]], {k, 0, 2}]; If[o === {}, {"sonst"}, o]];
pr["=== k664b Gegenprobe (Wolfram): T1/T2 Lagen, T3/T4 W, kanonisch (e1,e2,e4), 30 Stellen ==="];
pr["x = ", N[x0, 15], "; Z01 = ", N[z01, 12], "; 180 - Z01 = ", N[180 - z01, 12]];
Do[pr["kappa=", kap, " sRe=", sRe, " ", order, " j=", j, ": a = ", N[lage[kap, sRe, order, j], 12], " ", famOf[lage[kap, sRe, order, j]]],
  {kap, {1, 2}}, {order, {"g", "g^-1"}}, {sRe, {1, -1}}, {j, 0, 2}];
(* K-Abbildung: (sRe, order, j) -> (-sRe, flip, -j mod 3), Lage gleich? *)
flip[o_] := If[o === "g", "g^-1", "g"];
pr["K-Abbildung, max |a(sRe,order,j) - a(-sRe,flip,-j mod 3)| (kappa=1,2): ", N[Max[Table[Abs[wr[lage[kap, sRe, order, j] - lage[kap, -sRe, flip[order], Mod[-j, 3]]]], {kap, {1, 2}}, {sRe, {1, -1}}, {order, {"g", "g^-1"}}, {j, 0, 2}]], 5]];
pr["Eintraege gleiche Hand g (kappa=1): sRe=+1: ", Table[famOf[lage[1, 1, "g", j]], {j, 0, 2}], "; sRe=-1: ", Table[famOf[lage[1, -1, "g", j]], {j, 0, 2}]];
(* T3 *)
L8 = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; R8 = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
Gm = -L8/2 - R8;
Imx = Table[Which[r == 0 || r == 8, 0, r <= 7 && c == r + 8, -1, r >= 9 && c == r - 8, 1, True, 0], {r, 0, 15}, {c, 0, 15}];
cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
pr["I^2 = -1 auf den Richtungen: ", Imx . Imx == -DiagonalMatrix[Join[{0}, ConstantArray[1, 7], {0}, ConstantArray[1, 7]]]];
herm[a_, b_] := a . b + I (Imx . a) . b;
vim[sIm_, order_] := fdc[sIm Dm, order, 0];
Wv[VR_, VI_, Op_] := Sum[herm[VR[[m]], Op . VI[[m]]], {m, 3}];
cases = {{1, 1, "g", 0}, {-1, 1, "g", 1}, {1, 1, "g^-1", 2}, {1, -1, "g^-1", 2}, {-1, -1, "g", 1}, {-1, -1, "g^-1", 0}, {1, -1, "g", 0}};
Do[Module[{sRe = c[[1]], sIm = c[[2]], order = c[[3]], j = c[[4]], VR, VI, VI2},
  VR = ure[x0, 1, sRe, order, j]; VI = vim[sIm, If[sIm > 0, "g", "g^-1"]]; VI2 = vim[sIm, order];
  pr["Fall (sRe,sIm,order,j)=", c, ": Variante i: W[G]=", N[Wv[VR, VI, Gm], 12], " W[L]=", N[Wv[VR, VI, L8], 12], " W[R]=", N[Wv[VR, VI, R8], 12], "; Variante ii: W[G]=", N[Wv[VR, VI2, Gm], 12], " |W|=", N[Abs[Wv[VR, VI2, Gm]], 12], " arg=", N[Arg[Wv[VR, VI2, Gm]]/Degree, 12]]], {c, cases}];
(* geschlossene Form: W = -(3/2) I Exp[I (phIm - phRe)] (Variante ii, gleiche Reihenfolge) *)
Do[Module[{sRe = c[[1]], sIm = c[[2]], order = c[[3]], j = c[[4]], phRe, phIm},
  phRe = 2 Pi (pos[order][[1]] + j)/3 - sRe dcRe[x0]/2; phIm = 2 Pi pos[order][[1]]/3 - sIm Dm;  (* Phase gleich fuer alle m, da 2 Pi pos/3 -Anteil sich aufhebt *)
  pr["Fall ", c, ": geschlossene Form -(3/2) I Exp[I(phIm-phRe)] = ", N[-3/2 I Exp[I (phIm - phRe)], 12]]], {c, cases}];
(* T4: Spiegel *)
VR = ure[x0, 1, 1, "g", 0]; VI = vim[1, "g"];
pr["Basis W[G] = ", N[Wv[VR, VI, Gm], 12]];
pr["gemeinsamer Spiegel C: W = ", N[Wv[cm . # & /@ VR, cm . # & /@ VI, Gm], 12], "; mit -G: ", N[Wv[cm . # & /@ VR, cm . # & /@ VI, -Gm], 12]];
pr["nur Re gespiegelt: ", N[Wv[cm . # & /@ VR, VI, Gm], 12], "; nur Im gespiegelt: ", N[Wv[VR, cm . # & /@ VI, Gm], 12]];
pr["W(gemeinsam) == -Conjugate[W(Basis)] (Abweichung): ", N[Abs[Wv[cm . # & /@ VR, cm . # & /@ VI, Gm] + Conjugate[Wv[VR, VI, Gm]]], 5]];
pr["Ende k664b."];
