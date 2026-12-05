(* Unabhängige Gegenprobe der Krypto-Werkzeuge (krypto_scan.py) in Wolfram Language.
   Strom = beispiel_k419_strom.txt (eingebettet, der Evaluator hat keinen Dateizugriff).
   Ausgabe: krypto_gegenprobe_out.txt *)
s = {2,0,2,1,1,2,1,2,0,2,1,1,2,0,3,0,2,0,1,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,1,2,0,2,1,1,2,0,2,0,2,0,1,2,0,2,0,2,1,0,2,0,2,0,2,1,1,2,2,2,0,2,1,0,3,0,2,0,2,1,1,2,0,2,1,2,1,1,2,0,2,0,2,1,1,3,0,2,0,0,1,1,2,3,2,0,2,1,3,2,0,2,0,2,1,1,2,0,2,0,0,1,1,1,0,2,0,2,3,1,2,0,2,0,2,1,1,0,0,2,0,3,1,1,3,0,2,0,2,1,1,2,1,2,0,2,1,1,2,0,2,0,2,1,1,2,0,2,2,2,1,3,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,0,2,2,2,1,1,2,0,2,0,2,1,1,2,0,2,0,2,1,2,2,0,2,0,2,1,1,2,0,2,1,2,1,1,3,0,2,0,1,1,1,2,2,2,0,2,1,1,2,0,1,2,2,1,1,2,0,2,0,2,0,2,1,0,2,0,2,1,1,2,2,2,0,2,1,3,2,0,2,1,0,1,1,2,0,1,1,2,1,1,2,3,2,0,2,1,1,2,2,2,0,2,1,1,2,2,2,0,2,1,0,1,0,2,0,2,1,1,3,1,2,0,3,1,1,2,0,2,0,2,1,1,2,0,2,0,2,1,1,2,0,3,0,2,1,1,2,3,2,0,2,1,1,2,0,2,0,1,2,1,2,0,2,0,2,1,2,2,3,2,0,2,2,1,2,0,2,0,2,1,1,3,0,2,0,2,1,1,2,3,2,0,2,1,3,1,0,2,0,2,1,1,2,0,2,0,3,1,1,2,0,0,0,2,1,2,2,0};
icOf[x_] := With[{n = Length[x]}, Total[(# (# - 1)) & /@ Values[Counts[x]]]/(n (n - 1))];
colIC[x_, L_] := Mean[Table[icOf[x[[i ;; ;; L]]], {i, 1, L}]];
Print["N = ", Length[s], "  globaler IC = ", NumberForm[N[icOf[s]], 10]];
Print["Spalten-IC L=7 = ", NumberForm[N[colIC[s, 7]], 10]];
Print["Kamm (Ueberschuss > halbes Maximum), L=2..21: ",
  With[{ex = Table[{L, N[colIC[s, L] - icOf[s]]}, {L, 2, 21}]}, Select[ex, #[[2]] > 0.5 Max[ex[[All, 2]]] &][[All, 1]]]];
cnt = Counts[s]; e = Length[s]/4;
chi = Total[(Values[cnt] - e)^2/e];
Print["chi2 gegen Gleichverteilung = ", N[chi], "  p = ", ScientificForm[N[SurvivalFunction[ChiSquareDistribution[3], chi]], 6]];
Print["Entropie Bit = ", NumberForm[N[-Total[# Log2[#] & /@ (Values[cnt]/Length[s])]], 10]];
(* Markov-Fläche, Fenster 1: bedingte Entropie und Informationsgewinn *)
pairs = Partition[s, 2, 1]; tot = Length[pairs];
pc = Counts[pairs]; rows = Counts[pairs[[All, 1]]];
hc = -Total[KeyValueMap[#2/tot Log2[#2/rows[#1[[1]]]] &, pc]];
h0 = -Total[# Log2[#] & /@ (Values[Counts[pairs[[All, 2]]]]/tot)];
Print["Markov H(next) = ", NumberForm[N[h0], 10], "  H(next|Fenster) = ", NumberForm[N[hc], 10], "  Gewinn = ", NumberForm[N[h0 - hc], 10]];
(* Vernam: Muster der Periode 7 als Mehrheit je Spalte *)
tmpl = Table[First[Commonest[s[[i ;; ;; 7]]]], {i, 1, 7}];
Print["Muster = ", tmpl, "  Deckung = ", N[Total[Table[Count[s[[i ;; ;; 7]], tmpl[[i]]], {i, 1, 7}]]/Length[s]]];
(* Chi2-Schwanz-Referenzen fuer die Tests *)
Print["chi2 sf (3,1) = ", NumberForm[N[SurvivalFunction[ChiSquareDistribution[1], 3], 16], 16],
  "  (10,9) = ", NumberForm[N[SurvivalFunction[ChiSquareDistribution[9], 10], 16], 16],
  "  (50,3) = ", ScientificForm[N[SurvivalFunction[ChiSquareDistribution[3], 50], 16], 16]];
(* Zufallsabschaetzung k235 *)
ps = {0.7302, 0.1204, 0.17, 0.2882};
pb = CoefficientList[Times @@ (1 - # + # z & /@ ps), z];
Print["Poisson-Binomial: Summe p = ", Total[ps], "  P(>=4) = ", pb[[5]], "  Bonferroni 36*0.0226 = ", 36*0.0226, "  Sidak = ", 1 - (1 - 0.0226)^36];
(* lineare Komplexitaet: LFSR x^4+x+1 *)
st = {1, 0, 0, 0}; Do[AppendTo[st, BitXor[st[[-4]], st[[-3]]]], {56}];
Print["LFSR-Folge Periode 15: ", st[[1 ;; 15]] == st[[16 ;; 30]]];
(* Erweiterung methoden/laeufe.py (04.12.2026): Laeufe und Erwartung bei gleichen Haeufigkeiten *)
runs = Length[Split[s]]; erw = 1 + (Length[s]^2 - Total[Values[Counts[s]]^2])/Length[s];
Print["Laeufe = ", runs, "  erwartet = ", N[erw, 12], "  Statistik |R-E| = ", N[Abs[runs - erw], 12]];
(* Erweiterung methoden/spektrum.py (04.12.2026): Wiener-Chintschin exakt, Fisher-g-Verteilung, Feldsignal *)
wk[s_] := Module[{n = Length[s], al = Union[s], S, C},
  S = Table[Total[Table[Abs[Sum[Boole[s[[t + 1]] == a] Exp[-2 Pi I k t/n], {t, 0, n - 1}]]^2, {a, al}]], {k, 0, n - 1}];
  C = Table[Sum[Boole[s[[t + 1]] == s[[Mod[t + d, n] + 1]]], {t, 0, n - 1}], {d, 0, n - 1}];
  Simplify[S - Table[Sum[C[[d + 1]] Exp[-2 Pi I k d/n], {d, 0, n - 1}], {k, 0, n - 1}]]];
Print["Wiener-Chintschin exakt, alle 3^5 Stroeme N=5 Alphabet 3: ", AllTrue[Tuples[{0, 1, 2}, 5], Union[FullSimplify /@ wk[#]] === {0} &]];
Print["Wiener-Chintschin exakt, alle 2^6 Stroeme N=6: ", AllTrue[Tuples[{0, 1}, 6], Union[FullSimplify /@ wk[#]] === {0} &]];
fisher[x_, m_] := Sum[(-1)^(j - 1) Binomial[m, j] (1 - j x)^(m - 1), {j, 1, Floor[1/x]}];
Print["m=2, x=3/5: ", fisher[3/5, 2], "  direkt: ", Probability[Max[u, 1 - u] > 3/5, u \[Distributed] UniformDistribution[{0, 1}]]];
p3 = Integrate[Boole[Max[a, b, 1 - a - b] > 2/5] 2, {a, 0, 1}, {b, 0, 1 - a}];
Print["m=3, x=2/5: Formel ", fisher[2/5, 3], "  Integral ", p3];
Print["m=3, x=1/3: ", fisher[1/3, 3]];
SeedRandom[1]; d = RandomVariate[ExponentialDistribution[1], {200000, 4}]; g = Max /@ d/Total /@ d;
Print["m=4, x=0.4: Formel ", N[fisher[2/5, 4]], "  MC ", N[Count[g, _?(# > 0.4 &)]/200000]];
Print["Sinus Periode 7, N=420: Leistung k=60: ", FullSimplify[Abs[Sum[Sin[2 Pi t/7] Exp[-2 Pi I 60 t/420], {t, 0, 419}]]^2], " (N^2/4 = ", 420^2/4, "), k=61: ", Chop[N[Abs[Sum[Sin[2 Pi t/7] Exp[-2 Pi I 61 t/420], {t, 0, 419}]]^2]]];
(* Erweiterung persistenz.py (05.12.2026): Vielfaches-Test, Kasiski-Kennzahl, Newton-Ziel, gedaempfte Schwingung *)
s300 = s[[1 ;; 300]];
vt[s_, d_, L_] := Module[{chi = 0, dof = 0},
  Do[Module[{rows = Table[Counts[s[[r + j d + 1 ;; ;; L]]], {j, 0, L/d - 1}], col, tot, syms},
     col = Merge[rows, Total]; tot = Total[col]; syms = Keys[col];
     chi += Total[Flatten[Table[(Lookup[rw, a, 0] - Total[rw] col[a]/tot)^2/(Total[rw] col[a]/tot), {rw, rows}, {a, syms}]]];
     dof += (Length[rows] - 1) (Length[syms] - 1)], {r, 0, d - 1}]; {N[chi, 12], dof, N[SurvivalFunction[ChiSquareDistribution[dof], chi], 12]}];
Print["vielfaches 7->14: ", vt[s300, 7, 14], "   7->21: ", vt[s300, 7, 21]];
kd[s_] := Module[{n = Length[s], res = {}, L = 3, found = True},
  While[found && L <= Floor[n/2], found = False; Module[{last = <||>},
     Do[With[{b = s[[i ;; i + L - 1]]}, If[KeyExistsQ[last, b], AppendTo[res, i - last[b]]; found = True]; last[b] = i], {i, 1, n - L + 1}]]; L++]; res];
dd = kd[s300]; ksc[L_] := L Count[dd, x_ /; Divisible[x, L]]/Length[dd] - 1;
Print["kasiski s(7)=", N[ksc[7], 12], " s(14)=", N[ksc[14], 12]];
xs = Table[Cos[2 Pi n/73*10 + 2/5], {n, 0, 199}]; xs = xs - Mean[xs];
Pw[w_?NumericQ] := Abs[Sum[xs[[n + 1]] Exp[-I w n], {n, 0, 199}]]^2;
Print["Periodogramm-Maximum: ", FindMaximum[Pw[w], {w, 2 Pi 27/200}, WorkingPrecision -> 30]];
ys = Table[3/10 + 3/2 Exp[-n/100] Cos[4 n/5 + 1/5], {n, 0, 149}];
Print["gedaempft FindFit: ", FindFit[Transpose[{Range[0, 149], N[ys, 30]}], mu + A Exp[-g t] Cos[w t + ph], {{mu, 0.3}, {A, 1.4}, {g, 0.}, {w, 0.79}, {ph, 0.2}}, t, WorkingPrecision -> 25],
  "  omega0 = ", N[Sqrt[(4/5)^2 + (1/100)^2], 16], "  Q = ", N[Sqrt[(4/5)^2 + (1/100)^2]/(2/100), 16]];
