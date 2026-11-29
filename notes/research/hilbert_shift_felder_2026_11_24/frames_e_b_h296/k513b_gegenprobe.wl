(* k513b (Gegenprobe zu H296/k513): Feldtensor als Erzeuger, Frames auf der Achse b_S, Kandidatenliste. Wolfram Language, exakt/symbolisch,
   eigene Darstellung (komplexe Spinorform und 4x4-Erzeuger; keine reellen 2x2-Matrizen wie in k513). *)
out = {};
pr[x__] := AppendTo[out, StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {x}]];
fmt[x_] := ToString[NumberForm[N[x, 12], 10]];

(* Lauf 1 hatte einen Namenskonflikt (c2 zugleich Feldkomponente und Matrix) und eine nicht greifende Ersetzung in A3; beides hier berichtigt,
   keine Zahl hing daran. Ausgabe k513b_out.txt stammt aus dem berichtigten Lauf. *)
(* Konstanten *)
gL = g /. FindRoot[NSum[2^(1 - g Sqrt[k (k + 2)/3]), {k, 1, Infinity}, WorkingPrecision -> 40, NSumTerms -> 60] == 1, {g, 186/100}, WorkingPrecision -> 30];
beta = Sqrt[(gL - 1)/(gL + 1)]; p0 = Log[3]/2;
mZ = 911880/10000; mW0 = 803625/10000; sW = 77/10000;
mw[b_] := With[{gg = (1 + b^2)/(1 - b^2)}, mZ gg/Sqrt[1 + gg^2]];
z[b_] := (mw[b] - mW0)/sW;
lo = 549074/1000000; hi = 549784/1000000;
inW[b_] := lo <= b <= hi;
pr["Konstanten: gamma_L = ", fmt[gL], ", beta_sym = ", fmt[beta], ", z(beta_sym) = ", fmt[z[beta]], ", z(p0) = ", fmt[z[p0]]];

(* A1 *)
gen4[e_, b_] := {{0, e[[1]], e[[2]], e[[3]]}, {e[[1]], 0, b[[3]], -b[[2]]}, {e[[2]], -b[[3]], 0, b[[1]]}, {e[[3]], b[[2]], -b[[1]], 0}};
sig = PauliMatrix /@ {1, 2, 3};
spin[e_, b_] := Sum[(e[[n]] + I b[[n]]) sig[[n]], {n, 3}]/2;
feld[f_] := Module[{zz = Table[Tr[f . sig[[n]]], {n, 3}]}, {ComplexExpand[Re[zz]], ComplexExpand[Im[zz]]}];
e1 = {a1, a2, a3}; b1 = {c1, c2, c3}; e2 = {d1, d2, d3}; b2 = {h1, h2, h3};
cm4 = gen4[e1, b1] . gen4[e2, b2] - gen4[e2, b2] . gen4[e1, b1];
cm2 = spin[e1, b1] . spin[e2, b2] - spin[e2, b2] . spin[e1, b1];
{e3, b3} = feld[cm2];
pr["A1 Homomorphie [F1,F2] <-> [f1,f2] (symbolisch, alle sechs Feldkomponenten frei): Rest = ", Simplify[cm4 - gen4[e3, b3]] // Flatten // Union];
pr["A1 f^2 - s/4: ", Simplify[spin[e1, b1] . spin[e1, b1] - (e1 . e1 - b1 . b1 + 2 I e1 . b1)/4 IdentityMatrix[2]] // Flatten // Union];
pr["A1 Einschraenkung E in der Ebene, B laengs z: f^2 = ", Simplify[spin[{a1, a2, 0}, {0, 0, c3}] . spin[{a1, a2, 0}, {0, 0, c3}]] // Flatten // Union, " (= (E^2 - B^2)/4 mal 1 und 0)"];

(* A2 *)
u0 = {1, 0, 0, 0};
fN = gen4[{0, 1, 0}, {0, 0, 1}];
pr["A2 Nullfeld: F^3 = 0: ", MatrixPower[fN, 3] === ConstantArray[0, {4, 4}], "; U(tau) = ", Simplify[MatrixExp[fN t] . u0]];
psiN = MatrixExp[spin[{0, 1, 0}, {0, 0, 1}] t];
pr["A2 Nullfeld: Spinorloesung = 1 + f tau: ", Simplify[psiN - (IdentityMatrix[2] + spin[{0, 1, 0}, {0, 0, 1}] t)] // Flatten // Union];
uSp[psi_] := Module[{x = psi . ConjugateTranspose[psi]}, ComplexExpand[Join[{Tr[x]/2}, Table[Tr[x . sig[[n]]]/2, {n, 3}]]]];
res = Table[Simplify[ComplexExpand[uSp[MatrixExp[spin[eb[[1]], eb[[2]]] t]] - MatrixExp[gen4[eb[[1]], eb[[2]]] t] . u0], Assumptions -> t > 0],
   {eb, {{{0, 1, 0}, {0, 0, 0}}, {{0, 3/5, 0}, {0, 0, 1}}, {{0, 1, 0}, {0, 0, 1}}}}];
pr["A2 Spinor gegen 4x4 (elektrisch, magnetisch, Null; symbolisch in tau): Rest = ", FullSimplify[res, t > 0] // Flatten // Union];

(* A3 *)
eS = {0, 1, 0}; bS = {0, Cos[th], Sin[th]};
e45 = (eS + bS)/Sqrt[2]; b45 = (bS - eS)/Sqrt[2];
ratio2 = Simplify[(b45 . b45)/(e45 . e45)];
pr["A3 nach Drehung um 45 Grad: E'.B' = ", Simplify[e45 . b45], "; |B'|^2/|E'|^2 = ", ratio2, "; b_S' - cos(theta) = ", Simplify[(e45 . e45 - b45 . b45)/(e45 . e45 + b45 . b45) - Cos[th]]];
pr["A3 mit cos(theta) = 1/gamma_L, gamma_L = (1+b^2)/(1-b^2): |B'|^2/|E'|^2 - b^2 = ", FullSimplify[(ratio2 /. th -> ArcCos[(1 - bb^2)/(1 + bb^2)]) - bb^2, 0 < bb < 1]];
pr["A3 Zahlen fuer M: |B|/|E| = ", fmt[beta], ", E^2-Anteil = ", fmt[1/(1 + beta^2)], ", b_3 = ", fmt[2 beta/(1 + beta^2)], ", Tanh[2 ArcTanh[b]] - 2b/(1+b^2) = ", FullSimplify[TrigToExp[Tanh[2 ArcTanh[bb]]] - 2 bb/(1 + bb^2)]];

(* A4 *)
boost[e_, b_, v_] := Module[{gg = 1/Sqrt[1 - v . v], n = v/Sqrt[v . v]}, {gg (e + Cross[v, b]) - (gg - 1) (e . n) n, gg (b - Cross[v, e]) - (gg - 1) (b . n) n}];
{eB, bB} = boost[{0, 1, 0}, {0, 0, 0}, {v, 0, 0}];
pr["A4 Schub des reinen E-Felds: E^2 - B^2 = ", Simplify[eB . eB - bB . bB], ", E.B = ", Simplify[eB . bB], ", |B|^2/|E|^2 = ", Simplify[(bB . bB)/(eB . eB)], ", u/u_R = ", Simplify[eB . eB + bB . bB]];
pr["A4 u/u_R bei v = beta_sym minus gamma_L: ", fmt[(1 + beta^2)/(1 - beta^2) - gL]];

(* A5 *)
{eB, bB} = boost[{0, 1, 0}, {0, 0, t0}, {-Tanh[eta], 0, 0}];
pr["A5 Schub auf E senkrecht B: t' - (t + tanh)/(1 + t tanh) = ", FullSimplify[bB[[3]]/eB[[2]] - (t0 + Tanh[eta])/(1 + t0 Tanh[eta]), eta > 0]];
zz = (1 + I t0) Exp[I al];
pr["A5 Dualitaetsdrehung auf E parallel B: t' - (t + tan)/(1 - t tan) = ", FullSimplify[ComplexExpand[Im[zz]]/ComplexExpand[Re[zz]] - (t0 + Tan[al])/(1 - t0 Tan[al])]];
tt[s_] := aA Tan[Sqrt[aA bB2] s]/Sqrt[aA bB2];
pr["A5 Riccati t' = A + B t^2, t(0) = 0: Rest = ", FullSimplify[D[tt[s], s] - (aA + bB2 tt[s]^2)], "; mit A = a + b, B = a - b ist u^2 = -AB = b^2 - a^2"];

(* B *)
fl[aa_, bb2_, s_] := Which[aa bb2 == 0, aa s, aa bb2 > 0, aa Tan[Sqrt[aa bb2] s]/Sqrt[aa bb2], True, aa Tanh[Sqrt[-aa bb2] s]/Sqrt[-aa bb2]];
gew["NA", tau_] := {tau/(1 + tau), 1/(1 + tau)};
gew["NE", tau_] := {tau/Sqrt[1 + tau^2], 1/Sqrt[1 + tau^2]};
gew["NI", tau_] := {tau, 1};
les[norm_, tau_, s_] := Module[{w = gew[norm, tau]}, fl[w[[1]] + w[[2]], w[[1]] - w[[2]], s]];
pol[norm_, tau_, s_] := Module[{w = gew[norm, tau], ab}, ab = (w[[1]] + w[[2]]) (w[[1]] - w[[2]]); ab > 0 && Sqrt[ab] s >= Pi/2];
fix[frame_, norm_, s_] := Module[{tauF, gF, grid, vals, roots = {}},
   tauF = If[frame === "M", # &, 1/# &];
   gF[b_?NumericQ] := If[pol[norm, tauF[b], s], Indeterminate, les[norm, tauF[b], s] - b];
   grid = Range[1, 2999]/3000;
   vals = N[gF /@ grid, 20];
   Do[If[NumericQ[vals[[n]]] && NumericQ[vals[[n + 1]]] && vals[[n]] vals[[n + 1]] < 0,
     AppendTo[roots, b /. FindRoot[gF[b], {b, grid[[n]], grid[[n + 1]]}, WorkingPrecision -> 25, Method -> "Brent"]]], {n, Length[grid] - 1}];
   roots];
Do[Do[Do[
    With[{r = fix[fr, nm, sd[[2]]]},
     pr["B ", fr, " | ", nm, " | ", sd[[1]], " | ", If[r === {}, "keine Loesung", StringRiffle[(fmt[#] <> " (z = " <> ToString[NumberForm[N[z[#]], 4]] <> ", Fenster: " <> ToString[inW[#]] <> ")") & /@ r, "; "]]]],
    {sd, {{"p0", p0}, {"1", 1}}}], {nm, {"NA", "NE", "NI"}}], {fr, {"M", "T"}}];
pr["B feste Erzeuger bei p0: R ", fmt[Tanh[p0]], " (exakt ", FullSimplify[Tanh[p0]], "), P/NA ", fmt[p0], " (Fenster: ", inW[p0], "), P/NE ", fmt[Sqrt[2] p0], ", P/NI ", fmt[2 p0], ", Gegenpol ", fmt[Tan[p0]]];
pr["B feste Erzeuger bei 1: R ", fmt[Tanh[1]], ", P/NA 1, P/NE ", fmt[Sqrt[2]], ", P/NI 2, Gegenpol ", fmt[Tan[1]]];

(* C1 *)
c1[par_] := Module[{gg = 1 + par^2/2}, {Sqrt[1 - 1/gg^2], par/gg, (par^2/2)/gg, par, Sqrt[(gg - 1)/(gg + 1)], par/2}];
pr["C1 Vektorparameter p0: {|v|, v_quer, v_laengs, gamma v_quer, tanh(zeta/2), Spinorverhaeltnis} = ", fmt /@ c1[p0], "; im Fenster: ", inW /@ N[c1[p0], 20]];
pr["C1 Spinorparameter p0 (tau = 2 p0): ", fmt /@ c1[2 p0], "; im Fenster: ", inW /@ N[c1[2 p0], 20]];
pr["C1 Spinorverhaeltnis = Sinh[zeta/2] mit Cosh[zeta] = 1 + tau^2/2: ", FullSimplify[Sinh[ArcCosh[1 + t^2/2]/2] - t/2, t > 0]];

(* C2 *)
t1[s_] := Tan[Sqrt[bq] s]/Sqrt[bq];
sol = Solve[{2 b/(1 - bq b^2) == 1, (1 + b)/(1 - bq b) == 1/b, 0 < b < 1}, {b, bq}, Reals];
pr["C2 gleiche Schritte (Additionssatz fuer t' = 1 + B t^2): ", FullSimplify[sol], "; beta = ", fmt[b /. First[sol]]];

(* C3 *)
bz = bb2 /. FindRoot[Tan[Sqrt[bb2] p0]/Sqrt[bb2] == beta, {bb2, 2/1000}, WorkingPrecision -> 25];
pr["C3 Zaehlpostulat: B/A = ", fmt[bz], ", tau = ", fmt[(1 + bz)/(1 - bz)]];
blo = bb2 /. FindRoot[Tanh[Sqrt[-bb2] p0]/Sqrt[-bb2] == lo, {bb2, -4/1000}, WorkingPrecision -> 25];
bhi = bb2 /. FindRoot[Tan[Sqrt[bb2] p0]/Sqrt[bb2] == hi, {bb2, 8/1000}, WorkingPrecision -> 25];
pr["C3 Fenster B/A in [", fmt[blo], "; ", fmt[bhi], "]"];

StringRiffle[out, "\n"]
