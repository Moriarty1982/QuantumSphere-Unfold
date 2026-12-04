(* k665b (H435): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1,e2,e4), 30 Stellen.
   T1: Lagen a(x) und da/dx fuer L1-L4 (dc(x) wie in k665), gegen Z01 = -30 - x/2; Kontrolle Strom-Phase = 2 dc.
   T2: Im-Sektor: Kettenbaum (Wort (U0U1)U2, cos^2 des Kernwinkels, K = 1/(3 cos^2)) fuer die Im-Feldphasen aus k665; Pruefgleichung nur als Formel |cos 6 delta| (nicht neu gerechnet).
   Nicht gegengerechnet: Pruefgleichung 1344 Faelle, H430-Spektrumsuche, s_b/Winkel (k525-Modell), T3 (Python). Ausgabe: k665b_out.txt *)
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
dcRe[x_] := Pi/6 - x;
fdc[dc_] := Table[uu[2 Pi m/3 - dc, tN[[m + 1]]], {m, 0, 2}];
crs[a_, b_] := (p[a, b] - p[b, a])/2;
ca[U_] := Table[Module[{a = e[[1]], b = e[[2]], Y, d}, Y = p[U[[a]], U[[b]]] - p[U[[b]], U[[a]]]; d = crs[tN[[a]], tN[[b]]][[1 ;; 8]]; (1/2) Y[[1 ;; 8]] . d/Norm[d]], {e, {{1, 2}, {2, 3}, {1, 3}}}];
lageOf[d_] := Module[{al = d[[2]] - d[[1]], be = (d[[1]] + d[[2]] - 2 d[[3]])/Sqrt[3]}, ArcTan[al, be]/Degree];
z01[x_] := -30 - x/Degree/2;
lageDc[f_, x_] := lageOf[ca[fdc[f[x]]] - ca[fdc[f[0]]]];
wr[a_] := Mod[a + 180, 360] - 180;
cons = {
 {"L1a Re-Fluss=Feld (dc=dnu)", dcRe[#] &}, {"L1b Re-Fluss als Strom (dc=dnu/2)", dcRe[#]/2 &}, {"L1c Z01 auf Feldebene (dc=dnu)", dcRe[#] &},
 {"L2a ein Spin-Lift theta/2", 2 dcRe[#]/2 &}, {"L2b zweiter Spin-Lift theta/4", 2 dcRe[#]/4 &},
 {"L3a W +pi/2 Feld", dcRe[#] + Pi/2 &}, {"L3b W -pi/2 Feld", dcRe[#] - Pi/2 &}, {"L3c W Strom +pi/4 Feld", dcRe[#] + Pi/4 &}, {"L3d W Strom -pi/4 Feld", dcRe[#] - Pi/4 &},
 {"L4a Vorzeichen-Abb. dc=dnu", dcRe[#] &}, {"L4b Baum-Verhaeltnis dc=dnu/2", dcRe[#]/2 &}, {"L4c Baum-Differenz dc=dnu-pi/12", dcRe[#] - Pi/12 &}};
pr["=== k665b Gegenprobe (Wolfram): T1 Lagen L1-L4, T2 Im-Kettenbaum, kanonisch (e1,e2,e4), 30 Stellen ==="];
pr["x = ", N[x0, 15], " rad; Z01(x) = ", N[z01[x0], 12], " Grad"];
h = SetPrecision[10^-10, prec];
Do[Module[{nm = c[[1]], f = c[[2]], a, da, dam, hit, xs},
  a = lageDc[f, x0]; da = (lageDc[f, x0 + h] - lageDc[f, x0 - h])/(2 h)/(180/Pi);
  xs = Table[SetPrecision[xx, prec], {xx, 0.03, 0.05, 0.0025}];
  dam = Max[Table[Abs[wr[lageDc[f, xx] - z01[xx]]], {xx, xs}]];
  pr[nm, ": a(phi) = ", N[a, 12], "; a - Z01 = ", N[wr[a - z01[x0]], 8], "; da/dx = ", N[da, 10], "; max|a-Z01| auf [0,03;0,05] (9 Punkte) = ", N[dam, 4], "; Treffer (Wert<2e-6 und |da/dx+1/2|<2e-5): ", dam < 2*^-6 && Abs[da + 1/2] < 2*^-5]],
 {c, cons}];
(* Strom-Phase = 2 dc: Re und Im von Y_01 gegen die Phase 2 pi c/3 + 2 dc (c = dritte Kopie = Ort 2) *)
Module[{dc = SetPrecision[0.3, prec], U, Y, ph},
 U = fdc[dc]; Y = p[U[[1]], U[[2]]] - p[U[[2]], U[[1]]];
 ph = ArcTan[Y[[1 ;; 8]] . crs[tN[[1]], tN[[2]]][[1 ;; 8]]/Norm[crs[tN[[1]], tN[[2]]][[1 ;; 8]]], Y[[9 ;; 16]] . crs[tN[[1]], tN[[2]]][[1 ;; 8]]/Norm[crs[tN[[1]], tN[[2]]][[1 ;; 8]]]];
 pr["Strom-Phase Kante (0,1) bei dc = 0.3: ", N[Mod[ph, 2 Pi]/Degree, 12], " Grad; 2 pi c/3 + 2 dc (c = 2) = ", N[Mod[2 Pi 2/3 + 2 dc, 2 Pi]/Degree, 12], " Grad (Faktor 2 auf dc, nicht 1)"]];
(* T2 Im-Kettenbaum *)
n3 = mulg[mulg[tN[[1]], tN[[2]]], tN[[3]]];
kette[d_] := Module[{U = Table[uu[2 Pi k/3 - d, tN[[k + 1]]], {k, 0, 2}], W, v, c2},
  W = mulg[mulg[U[[1]], U[[2]]], U[[3]]]; v = mulg[n3, W]; c2 = v[[1]]^2/(v[[1]]^2 + v[[9]]^2); {v[[1]], v[[9]], c2, 1/(3 c2), Norm[Delete[v, {{1}, {9}}]]}];
pr["T2 Kettenbaum, Im-Feldphase delta [Grad] -> {Re, Im(e8) des Kernanteils, cos^2 psi, K = 1/(3 cos^2), Rest ausserhalb Kern}:"];
Do[Module[{d = SetPrecision[dd Degree, prec], k},
  k = kette[d]; pr["  delta = ", N[dd, 6], ": cos^2 = ", N[k[[3]], 12], ", K = ", N[k[[4]], 12], ", K = 2/3: ", Abs[k[[4]] - 2/3] < 10^-20, ", Rest ", N[k[[5]], 3], "; Pruefgleichung |cos 6 delta| = ", N[Abs[Cos[6 d]], 8]]],
 {dd, {15, 7.5, 105, -75, 60, -30}}];
pr["Zuordnung: 15 Bestand; 7.5 = Halbierung (L1b/L2b/L4b als Regel auch im Im-Sektor); 105/-75 = L3a/b; 60/-30 = L3c/d."];
