(* k490b: unabhaengige Gegenprobe zu k490 (H273). Exakte Minimierung in delta (FindMinimum aus 25 Startwerten),
   fuehrende Ordnung symbolisch, Kraefte, Endpunkte, Empfindlichkeiten, Grenzfall C. *)
q = -852/10000; xl = Pi/12 - 2222220470731/10^13; xnu = 4336/100000;
vIm[d_, p_, qq_] := -Cos[2 (d - Pi/4 - p)] + qq Cos[3 d];
vRe[d_, p_, qq_] :=  Cos[2 (d - p)] + qq Cos[3 d];
(* NMinimize/DifferentialEvolution blieb in einem ersten Lauf in Nebenminima haengen (vgl. H232); daher FindMinimum aus 25 Starts *)
eG[v_, p_, qq_] := Min[Table[First@Quiet@FindMinimum[v[d, p, qq], {d, s}, WorkingPrecision -> 20], {s, 0., 2. Pi, Pi/12.}]];
Print["Tausch e_Re(p) - e_Im(Pi/4-p), symbolisch: ", FullSimplify[vRe[-d, Pi/4 - p, qq] - vIm[d, p, qq]]];
(* fuehrende Ordnung *)
eI0[p_] := -1 + q Abs[Cos[Pi/4 - 3 p]]; eR0[p_] := -1 + q Abs[Sin[3 p]];
Print["LO gegen exakt bei q=-1e-4, phi=0.1: ", N[{-1 - 10^-4 Abs[Cos[Pi/4 - 3/10]], eG[vIm, 1/10, -10^-4]}, 12], "  ", N[{-1 - 10^-4 Abs[Sin[3/10]], eG[vRe, 1/10, -10^-4]}, 12]];
fI = -D[-1 + q Cos[Pi/4 - 3 p], p] /. p -> xl; fR = -D[-1 + q Sin[3 p], p] /. p -> xnu;
Print["F_Im = ", N[fI, 12], ", F_Re = ", N[fR, 12], ", F_Delta = ", N[(fI - fR)/2, 12], ", F_Sigma = ", N[fI + fR, 12]];
fIp = -D[-1 + q Cos[Pi/4 - 3 p], p] /. p -> Pi/8; fRp = -D[-1 + q Sin[3 p], p] /. p -> Pi/8;
Print["bei Pi/8: F_Im = ", N[fIp, 12], ", F_Re = ", N[fRp, 12], ", F_Delta = ", N[(fIp - fRp)/2, 12]];
Print["LO Minima: Im ", Solve[Pi/4 - 3 p == 0, p], ", Re ", Solve[3 p == Pi/2, p], ", Mittel = ", (Pi/12 + Pi/6)/2];
Print["e'' am Endpunkt (Im) = ", N[D[-1 + q Cos[Pi/4 - 3 p], {p, 2}] /. p -> Pi/12, 10], " = -9q = ", N[-9 q, 10]];
Print["Energien LO: Daten ", N[eI0[xl] + eR0[xnu], 10], ", Pi/8 ", N[eI0[Pi/8] + eR0[Pi/8], 10], ", getrennt ", N[eI0[Pi/12] + eR0[Pi/6], 10]];
(* endliches q global *)
Print["endliches q: e_Im(Pi/12) = ", N[eG[vIm, Pi/12, q], 12], ", e_Re(Pi/6) = ", N[eG[vRe, Pi/6, q], 12], ", Summe ", N[eG[vIm, Pi/12, q] + eG[vRe, Pi/6, q], 12],
  ", gemeinsam Pi/8: ", N[eG[vIm, Pi/8, q] + eG[vRe, Pi/8, q], 12]];
Print["Minimalwert e_Im ueber phi (Gitter 0..Pi, 61 Punkte): ", N[Min[Table[eG[vIm, k Pi/60, q], {k, 0, 60}]], 10], "  (1 - q = ", N[-1 + q, 10], ")"];
(* Re-Versatz bei endlichem q: kleinster Versatz pi/6 - fold(delta) ueber phi *)
fold[d_] := Module[{m = Mod[d, 2 Pi/3]}, Min[m, 2 Pi/3 - m]];
offRe[p_] := Module[{best = Infinity, dd = 0, r}, Do[r = Quiet@FindMinimum[vRe[d, p, q], {d, s}, WorkingPrecision -> 20]; If[r[[1]] < best - 10^-12, best = r[[1]]; dd = d /. r[[2]]], {s, 0., 2. Pi, Pi/12.}]; Pi/6 - fold[dd]];
Print["min_phi off_Re bei q=-0.0852 (Gitter -Pi/3..Pi/3, 41): ", N[Min[Table[offRe[k Pi/60], {k, -20, 20}]], 8]];
(* Spektrum am Endpunkt: delta = 0 *)
rts[d_] := Table[1 + Sqrt[2] Cos[d + 2 Pi k/3], {k, 0, 2}];
Print["Endpunkt delta = 0: sqrt m ~ ", rts[0], ", m/m3 = ", N[Sort[rts[0]^2]/Max[rts[0]^2], 8]];
(* Empfindlichkeiten *)
me[o_] := Min[rts[Pi/12 - o]^2];
kk = First@Ordering[N[rts[Pi/12 - xl]^2], 1] - 1;
Print["d ln m_e/d phi_Im = ", N[D[Log[(1 + Sqrt[2] Cos[Pi/12 - o + 2 Pi kk/3])^2], o] /. o -> xl, 10]];
mR[o_] := Sort[N[rts[Pi/6 - o]^2, 30]];
Rr[o_?NumericQ] := With[{m = mR[o]}, (m[[2]]^2 - m[[1]]^2)/(m[[3]]^2 - m[[1]]^2)];
d21[o_?NumericQ] := With[{m = mR[o]}, m[[2]]^2 - m[[1]]^2];
s31[o_?NumericQ] := With[{m = mR[o]}, Sqrt[2511/10^6/(m[[3]]^2 - m[[1]]^2)] Total[m]];
h = 10^-8;
Print["d ln R/d phi = ", N[(Log[Rr[xnu + h]] - Log[Rr[xnu - h]])/(2 h), 8], ", d ln dm21/d phi = ", N[(Log[d21[xnu + h]] - Log[d21[xnu - h]])/(2 h), 8],
  ", d ln Sum(fest dm31)/d phi = ", N[(Log[s31[xnu + h]] - Log[s31[xnu - h]])/(2 h), 8]];
Print["Sum m_nu (fest dm31) [meV]: x_nu ", N[1000 s31[xnu], 8], ", Pi/8 ", N[1000 s31[N[Pi/8, 30]], 8], ", Pi/6 ", N[1000 s31[N[Pi/6, 30] - 10^-12], 8]];
Print["Brannen-Summe feste Skala konstant: ", FullSimplify[Total[rts[d]^2]]];
(* Teil C *)
mz = 911880/10000; mw[v_] := With[{b = ArcTanh[v]}, With[{g = (1 + b^2)/(1 - b^2)}, mz g/Sqrt[1 + g^2]]];
Print["m_W(1/2) = ", N[mw[1/2], 10], ", d m_W/dv = ", N[mw'[1/2], 10], ", Grenze v = Tanh[1] = ", N[Tanh[1], 10], ", Limit m_W -> ", Limit[mw[v], v -> Tanh[1], Direction -> "FromBelow"], ", v->0: ", mw[0]];
