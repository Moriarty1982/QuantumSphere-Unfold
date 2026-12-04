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
