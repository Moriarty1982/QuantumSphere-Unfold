(* k901b: Wolfram-Gegenprobe zu H626 (k901). Exakte Summen fuer T und W, FindRoot fuer M und P, Tabellen b1-b4 unabhaengig. *)
wp = 40; nmax = 400; tol = 5/10000;
ar = Table[N[Sqrt[(n/2) (n/2 + 1)], wp + 10], {n, nmax}];
wM = ConstantArray[2, nmax]; wP = Range[2, nmax + 1];
zM[g_?NumericQ] := Total[wM Exp[-2 Pi g ar]]; zP[g_?NumericQ] := Total[wP Exp[-2 Pi g ar]];
gM = g /. FindRoot[zM[g] == 1, {g, 2375/10000}, WorkingPrecision -> wp];
gP = g /. FindRoot[zP[g] == 1, {g, 274/1000}, WorkingPrecision -> wp];
gT = Log[2]/(Pi Sqrt[3]); gW = Log[3]/Pi;
(* T und W exakt *)
pT = 2 Exp[-2 Pi gT Sqrt[3]/2]; sT = Simplify[-pT Log[pT/2]]; aT = pT Sqrt[3]/2;
nW = Sum[2 3^-k, {k, 1, Infinity}]; kW = Sum[k 2 3^-k, {k, 1, Infinity}];
sW = Sum[-2 3^-k (-k Log[3]), {k, 1, Infinity}]; aW = kW/2;
Print["T: Summe p = ", Simplify[pT], ", s_T - ln 2 = ", Simplify[sT - Log[2]], ", s_T - 2 Pi gamma_T <a>_T = ", Simplify[sT - 2 Pi gT aT]];
Print["W: Summe p = ", nW, ", <k> = ", kW, ", s_W - (3/2) ln 3 = ", Simplify[sW - 3/2 Log[3]], ", s_W - 2 Pi gamma_W <a>_W = ", Simplify[sW - 2 Pi gW aW]];
dist[g_, w_] := w Exp[-2 Pi g ar];
pM = dist[gM, wM]; pP = dist[gP, wP];
sM = -Total[pM Log[pM/wM]]; sP = -Total[pP Log[pP/wP]];
aM = pM . ar; aP = pP . ar;
Print["M, P: Summe p - 1 = ", N[{Total[pM] - 1, Total[pP] - 1}, 3], ", s - 2 Pi gamma <a> = ", N[{sM - 2 Pi gM aM, sP - 2 Pi gP aP}, 3]];
gL = gM/gT; b = N[(gL - 1)/(gL + 1), wp - 5]; eta = ArcTanh[Sqrt[b]]; d = Log[3]/2;
sigM = 2 Pi gM; sigT = 2 Pi gT;
Print["(sigma_M - sigma_T)/(sigma_M + sigma_T) - beta^2 = ", N[(sigM - sigT)/(sigM + sigT) - b, 3]];
fm[x_] := ToString[NumberForm[N[x, 15], 15, ExponentFunction -> (Null &)]];
Print["gamma_M = ", fm[gM]]; Print["gamma_P = ", fm[gP]]; Print["gamma_L = ", fm[gL]]; Print["beta^2 = ", fm[b]];
Print["s_M = ", fm[sM]]; Print["s_P = ", fm[sP]]; Print["s_T = ", fm[sT]]; Print["s_W = ", fm[sW]];
Print["<a>_M = ", fm[aM]]; Print["<a>_P = ", fm[aP]]; Print["<a>_T = ", fm[aT]]; Print["<a>_W = ", fm[aW]];
(* Tabellen *)
isId[v_] := Abs[v - b] < 10^-20;
v1 = Flatten[Table[n/q, {n, {sigM + sigT, sigM - sigT, sigM, sigT}}, {q, {sigM, sigT, sigM + sigT, Sqrt[sigM sigT], (sigM + sigT)/2}}]];
pair[{x_, y_}] := Module[{h = Max[N[x, 35], N[y, 35]], l = Min[N[x, 35], N[y, 35]]}, {(h - l)/(h + l), 1 - l/h, l/h, l/(h + l)}];
v2 = Flatten[Map[pair, Join[Subsets[{sM, sT, sP, sW}, {2}], Subsets[{aM, aT, aP, aW}, {2}]]]];
hb[x_] := With[{q = 1/(1 + Exp[x])}, -q Log[q] - (1 - q) Log[1 - q]];
xs = {d, 2 d, Pi d, 2 Pi d, eta, 2 eta, Pi eta, 2 Pi eta, Log[gL]};
v3a = Flatten[Table[{Tanh[x/2], Tanh[x/2]^2, 1/(1 + Exp[x]), hb[x]/Log[2], 1 - hb[x]/Log[2]}, {x, xs}]];
ks3 = {Cosh[eta], Exp[eta], Exp[2 eta], Sqrt[3], 3, Cosh[d], Cosh[2 d]};
v3 = Join[v3a, Flatten[Table[{1 - 1/k, 1 - 1/Sqrt[k], (k - 1)/(k + 1)}, {k, ks3}]]];
{v1, v2, v3} = N[{v1, v2, v3}, 30];
ks4 = N[{Cosh[eta], gL, Exp[eta], 1/Cosh[eta], 1/gL, Exp[-eta]}, 30];
base = Select[Join[v1, v2, v3], ! isId[#] &];
v4 = Flatten[Outer[Times, base, ks4]];
(* exakter Trefferanteil: Mass der Vereinigung der Intervalle [v - tol, v + tol] in [0,2; 0,4] *)
share[vals_] := Module[{iv = Interval @@ ({# - tol, # + tol} & /@ N[vals]), m}, m = IntervalIntersection[iv, Interval[{0.2, 0.4}]]; Total[(#[[2]] - #[[1]]) & /@ (List @@ m)]/0.2];
Do[Module[{name = f[[1]], vals = f[[2]], hits, non},
  hits = Select[vals, Abs[# - b] <= tol &]; non = SortBy[Select[vals, ! isId[#] &], Abs[# - b] &];
  Print[name, " Anzahl Werte = ", Length[vals], ", ohne Identitaet = ", Length[non]];
  If[name =!= "b4", Print[name, " Tabelle = ", StringRiffle[fm /@ vals, ", "]]];
  Print[name, " Trefferzahl = ", Length[hits]];
  Print[name, " Treffer ohne Identitaet = ", Count[hits, v_ /; ! isId[v]]];
  Print[name, " Treffer {Wert, Identitaet} = ", StringRiffle[("{" <> fm[#] <> ", " <> If[isId[#], "ja", "nein"] <> "}") & /@ hits, ", "]];
  Print[name, " naechster Wert ohne Identitaet = ", fm[First[non]]];
  Print[name, " fuenf naechste = ", StringRiffle[fm /@ Take[non, 5], ", "]];
  Print[name, " Zufallsanteil (exakt, Intervallmass) = ", fm[share[non]]]],
 {f, {{"b1", v1}, {"b2", v2}, {"b3", v3}, {"b4", v4}}}];
