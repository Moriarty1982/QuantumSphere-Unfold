(* k663b (H433): unabhaengige Gegenprobe in Wolfram Language, kanonischer Fall (e1, e2, e4), 30 Stellen.
   Lagen a(x) = lage(Strom(x) - Strom(0)) fuer REF (kappa 2), C1, C2, C4, C5(a), C5(b), C5(d), C3(b); Kettenphasen; C3 (U_e, V_rel); Z01 und Ableitung.
   Nicht gegengerechnet: Massenfit / Winkel / s_b (Modell k525, Python). Ausgabe: k663b_out.txt *)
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
lage[Uf_, x_] := lageOf[ca[Uf[x]] - ca[Uf[0]]];
z01[x_] := -30 - x/(2 Degree);
nrm[v_] := v/Norm[v];
W3[U_] := p[p[U[[1]], U[[2]]], U[[3]]];
Wim = nrm[W3[fdc[Dm, "g", 0]]];
UREF[x_] := fdc[dcRe[x], "g", 0];
UC1[x_] := fdc[dcRe[x]/2, "g", 0];
UC2[x_] := fdc[dcRe[x] - Dm, "g", 0];
UC4[x_] := fdc[(dcRe[x] + Dm)/2, "g", 0];
UC5a[x_] := nrm[p[Wim, #]] & /@ fdc[dcRe[x], "g", 0];
UC5b[x_] := nrm[p[#, Wim]] & /@ fdc[dcRe[x], "g", 0];
UC5d[x_] := fdc[dcRe[x] + Dm, "g", 0];
pr["=== k663b Gegenprobe (Wolfram): Lagen und Phasen C1-C5, kanonisch (e1,e2,e4), 30 Stellen ==="];
pr["x = ", N[x0, 15], "; Z01(x) = ", N[z01[x0], 15], " Grad"];
names = {"REF", "C1", "C2", "C4", "C5a", "C5b", "C5d"}; funs = {UREF, UC1, UC2, UC4, UC5a, UC5b, UC5d};
Do[Module[{f = funs[[i]], h = SetPrecision[10^-10, prec], xs = {SetPrecision[0.03, prec], x0, SetPrecision[0.05, prec]}},
  pr[names[[i]], ": a(phi) = ", N[lage[f, x0], 15], "; a - Z01 = ", N[lage[f, x0] - z01[x0], 10], "; da/dx = ", N[(lage[f, x0 + h] - lage[f, x0 - h])/(2 h)/(180/Pi), 12],
     "; a - Z01 bei x = 0.03, phi, 0.05: ", N[Table[lage[f, xx] - z01[xx], {xx, xs}], 8]]], {i, Length[names]}];
pr["Erste Ordnung x = 1e-4, a: ", N[Table[lage[f, SetPrecision[10^-4, prec]], {f, funs}], 8], " (Z01 -> ", N[z01[SetPrecision[10^-4, prec]], 8], ")"];
(* Klassen j und Ordnung g^-1 fuer C1, C2 *)
dcs = <|"C1" -> (dcRe[#]/2 &), "C2" -> (dcRe[#] - Dm &)|>;
Do[pr[nm, " j=", j, " g: ", N[lageOf[ca[fdc[dcs[nm][x0], "g", j]] - ca[fdc[dcs[nm][0], "g", j]]], 12], "; g^-1: ", N[lageOf[ca[fdc[dcs[nm][x0], "g^-1", j]] - ca[fdc[dcs[nm][0], "g^-1", j]]], 12]], {nm, {"C1", "C2"}}, {j, 0, 2}];
(* Spiegel: Re-Phase umgedreht, Ordnung g^-1 *)
pr["C1 Re gespiegelt (sRe=-1) g, j=1: ", N[lageOf[ca[fdc[-dcRe[x0]/2, "g", 1]] - ca[fdc[-dcRe[0]/2, "g", 1]]], 12], "; g^-1, +, j=2: ", N[lageOf[ca[fdc[dcRe[x0]/2, "g^-1", 2]] - ca[fdc[dcRe[0]/2, "g^-1", 2]]], 12], "; 180 - Z01 = ", N[180 - z01[x0], 12]];
pr["C1 Vollspiegel (g^-1, sRe=-1), j=0: ", N[lageOf[ca[fdc[-dcRe[x0]/2, "g^-1", 0]] - ca[fdc[-dcRe[0]/2, "g^-1", 0]]], 12]];
(* C3 *)
S = Table[If[Mod[r - c - 1, 3] == 0, 1, 0], {r, 3}, {c, 3}];  (* S[k+1,k] = 1 *)
d = SetPrecision[225 Degree, prec];
Mc = IdentityMatrix[3] + (Exp[I d] S + Exp[-I d] Transpose[S])/Sqrt[2];
{vals, vecs} = Eigensystem[N[Mc, prec]];
ord = Ordering[Abs[vals]]; vals = vals[[ord]]; vecs = vecs[[ord]];
vecs = Table[Normalize[vecs[[i]]] Exp[-I Arg[vecs[[i, 1]]]], {i, 3}];
pr["C3: Eigenwerte C_g(d=225 Grad) (e, mu, tau): ", N[vals, 10], "; Betraege der Eigenvektoren: ", N[Abs[vecs], 8]];
Ue = Transpose[vecs];
VRe = DiagonalMatrix[Table[Exp[I (2 Pi m/3 - dcRe[x0])], {m, 0, 2}]];
pr["C3: V_rel = Ue^dagger V_Re, Phasen (Grad): ", N[Arg[ConjugateTranspose[Ue] . VRe]/Degree, 10]];
UeR = Transpose[Reverse[vecs]];
back[z_] := Sum[Re[z[[k]]] Join[tN[[k]][[;; 8]], ConstantArray[0, 8]] + Im[z[[k]]] Join[ConstantArray[0, 8], tN[[k]][[;; 8]]], {k, 3}];
zv[Uv_] := Table[Uv[[ ;; 8]] . tN[[k]][[;; 8]] + I Uv[[9 ;;]] . tN[[k]][[;; 8]], {k, 3}];
UC3b[x_] := (back[ConjugateTranspose[UeR] . zv[#]] & /@ fdc[dcRe[x], "g", 0]);
pr["C3(b): a(phi) = ", N[lage[UC3b, x0], 12], "; a(0.03) = ", N[lage[UC3b, SetPrecision[0.03, prec]], 12], "; a(0.05) = ", N[lage[UC3b, SetPrecision[0.05, prec]], 12]];
pr["C3(b) j=1: ", N[lageOf[ca[(back[ConjugateTranspose[UeR] . zv[#]] & /@ fdc[dcRe[x0], "g", 1])] - ca[(back[ConjugateTranspose[UeR] . zv[#]] & /@ fdc[dcRe[0], "g", 1])]], 12]];
pr["Ende k663b."];
