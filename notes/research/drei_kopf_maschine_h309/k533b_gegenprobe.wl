(* k533b: Wolfram-Gegenprobe zu H309 (Drei-Kopf-Maschine auf dem Spinorband). Exakt/symbolisch. *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString /@ {s}]];

(* A1: ideale Flaeche h = y. Hoehen der Koepfe, Differenzen, Nullstellen *)
y[k_, th_] := Sin[th + 2 Pi k/3];
F[a_, b_, th_] := y[a, th] - y[b, th];
pr["A1 Summe F01+F12+F20 = ", FullSimplify[F[0, 1, th] + F[1, 2, th] + F[2, 0, th]]];
pr["A1 Verschiebung F01(th+2Pi/3) - F12(th) = ", FullSimplify[F[0, 1, th + 2 Pi/3] - F[1, 2, th]]];
pr["A1 Mittelwert von F01 ueber einen Umlauf = ", Integrate[F[0, 1, th], {th, 0, 2 Pi}]];
zeros = Table[{p, th /. Solve[F[p[[1]], p[[2]], th] == 0 && 0 <= th < 2 Pi, th]}, {p, {{0, 1}, {1, 2}, {0, 2}}}];
pr["A1 Nullstellen (Paar, Winkel): ", InputForm[zeros]];
alle = Sort[Flatten[zeros[[All, 2]]]];
pr["A1 Anzahl = ", Length[alle], ", Abstaende = ", InputForm[Differences[alle]]];
pr["A1 Amplitude von F01 = ", FullSimplify[Sqrt[F[0, 1, th]^2 + D[F[0, 1, th], th]^2]], " (Seite s fuer R = 1)"];
pr["A1 alle drei auf einer Linie loesbar? ", InputForm[Reduce[F[0, 1, th] == 0 && F[1, 2, th] == 0, th, Reals]]];

(* A4: Zopfgruppe B3, reduzierte Burau-Darstellung *)
s1 = {{-t, 1}, {0, 1}}; s2 = {{1, 0}, {t, -t}};
pr["A4 Zopfrelation s1 s2 s1 == s2 s1 s2: ", Simplify[s1.s2.s1 - s2.s1.s2] === {{0, 0}, {0, 0}}];
pr["A4 (s1 s2)^3 = ", InputForm[Simplify[MatrixPower[s1.s2, 3]]], " (voller Twist = t^3 mal Einheit)"];
pr["A4 Eigenwerte von s1 s2: ", InputForm[Simplify[Eigenvalues[s1.s2]]]];
m12 = s1.s2 /. t -> -1; dl = s1.s2.s1 /. t -> -1;
pr["A4 t = -1: s1 s2 = ", InputForm[m12], ", Det = ", Det[m12], ", (s1 s2)^3 = ", InputForm[MatrixPower[m12, 3]],
   ", Ordnung = ", First[Select[Range[24], MatrixPower[m12, #] === IdentityMatrix[2] &]]];
(* Lauf 1 verglich hier sortierte Listen und gab False (Sortierung algebraischer Formen); ersetzt durch das Polynom. *)
pr["A4 t = -1: Eigenwerte s1 s2 = ", InputForm[Eigenvalues[m12]], "; charakteristisches Polynom ",
   InputForm[CharacteristicPolynomial[m12, x]], " = (x - e^{i Pi/3})(x - e^{-i Pi/3}): ",
   FullSimplify[CharacteristicPolynomial[m12, x] == Expand[(x - Exp[I Pi/3]) (x - Exp[-I Pi/3])]]];
pr["A4 t = -1: Delta = s1 s2 s1 = ", InputForm[dl], ", Delta^2 = ", InputForm[dl.dl],
   ", Ordnung = ", First[Select[Range[24], MatrixPower[dl, #] === IdentityMatrix[2] &]]];
pr["A4 voller Twist bei t = Exp[I al]: Phase 3 al; endliche Ordnung nur fuer al/Pi rational"];

(* A7: Kegel mit n Dreiecken um die Spitze *)
pr["A7 n | Fehlwinkel (6-n)Pi/3 | Ecken dreifaerbbar (n gerade) | Spinorphase gegen flach Exp[I (n-6) Pi/6]"];
Do[pr["   ", n, " | ", InputForm[(6 - n) Pi/3], " | ", EvenQ[n], " | ", InputForm[FullSimplify[Exp[I (n - 6) Pi/6]]]], {n, 3, 12}];
pr["A7 flach: Rollen um eine Ecke = 3 Schritte zu 2Pi/3 = 2Pi, Spinorphase ", Exp[I Pi], "; sechs Schritte ", Exp[2 I Pi]];

(* A8: Rastertypen *)
hoehe = 3/2; (* Abstand Spitze - Grundlinie fuer R = 1 *)
gleich = FullSimplify[y[0, Pi/3] - y[1, Pi/3]]; (* drei gleich weit entfernte Linien bei theta = 60 Grad: Hoehen *)
pr["A8 Hoehen bei 30 Grad neben einer Ausnahmelage: ", InputForm[FullSimplify[Table[y[k, Pi/3], {k, 0, 2}]]]];
pr["A8 Typ A: Abstand Spitze-Grundlinie = ", hoehe, "; Typ B: Linienabstand = ", InputForm[Sqrt[3]/2],
   "; Verhaeltnis = ", InputForm[FullSimplify[hoehe/(Sqrt[3]/2)]], ", irrational: ", ! Element[Sqrt[3], Rationals]];

(* A9: Koide-Bild *)
w[k_, d_] := 1 + Sqrt[2] Cos[d + 2 Pi k/3];
pr["A9 Koide-Wert der Hoehen: ", FullSimplify[Sum[w[k, d]^2, {k, 0, 2}]/Sum[w[k, d], {k, 0, 2}]^2]];
pr["A9 zwei gleiche Hoehen: ", InputForm[Reduce[w[0, d] == w[1, d] && 0 <= d < Pi, d]], " und ",
   InputForm[Reduce[w[1, d] == w[2, d] && 0 <= d < Pi, d]], " und ", InputForm[Reduce[w[0, d] == w[2, d] && 0 <= d < Pi, d]]];
pr["A9 Hoehen bei d = Pi/6: ", InputForm[FullSimplify[Table[w[k, Pi/6], {k, 0, 2}]]], " (gleich weit entfernt)"];
g1 = FullSimplify[w[0, Pi/12] - w[2, Pi/12]]; g2 = FullSimplify[w[2, Pi/12] - w[1, Pi/12]];
pr["A9 Abstandsverhaeltnis bei d = Pi/12: ", InputForm[FullSimplify[g1/g2]], " = ", N[g1/g2, 10]];
pr["A9 Abstandsverhaeltnis 2:1 bei tan d = ", InputForm[Sqrt[3]/5], ", d = ", N[ArcTan[Sqrt[3]/5]/Degree, 8], " Grad"];

(* Kb4: Fall SL, Periode bei konstantem zweitem Eingang *)
f[rule_, l1_, l2_, s_] := BitAnd[BitShiftRight[rule, 4 l1 + 2 l2 + s], 1];
per[rule_, d_, b_, a_, st0_] := Module[{st = st0, seen = <||>, n = 0},
   While[! KeyExistsQ[seen, st], seen[st] = n; st = Append[Rest[st], f[rule, First[st], b, a]]; n++]; n - seen[st]];
Do[pr["Kb4 Fall SL, d = ", d, ": groesste Periode = ",
   Max[Table[per[r, d, b, a, IntegerDigits[s0, 2, d]], {r, 0, 255}, {b, 0, 1}, {a, 0, 1}, {s0, 0, 2^d - 1}]],
   " (2 d = ", 2 d, ")"], {d, {1, 2, 3, 5}}];

(* Kb5: Regel 110 aus Paaren, 16 Zellen, 12 Schritte, gegen CellularAutomaton *)
c0 = {0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0}; W = Length[c0];
r110[l_, c_, r_] := BitAnd[BitShiftRight[110, 4 l + 2 c + r], 1];
c = c0; ok = True; ref = CellularAutomaton[110, c0, 12];
Do[neu = ConstantArray[0, W];
  Do[With[{g = Function[i, c[[Mod[i, W] + 1]]]},
    neu[[Mod[x, W] + 1]] = r110[g[x - 1], g[x], g[x + 1]];
    neu[[Mod[x + 1, W] + 1]] = r110[g[x], g[x + 1], g[x + 2]]], {x, Mod[m + 1, 2], W - 1 + Mod[m + 1, 2], 2}];
  c = neu; ok = ok && (c === ref[[m + 2]]), {m, 0, 11}];
pr["Kb5 Paar-Schritte gleich CellularAutomaton[110] (16 Zellen, 12 Schritte): ", ok];
StringRiffle[out, "\n"]
