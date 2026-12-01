(* k478b (Gegenprobe H261): straffer Rahmen der Kopien, Anteil c = (2/3) o, Kraft/Steifigkeit in c-Koordinaten, kappa(x) der Varianten, exakt.
   Aufruf: wolframscript -file k478b_gegenprobe.wl > k478b_out.txt *)
w = Table[{Cos[2 Pi k/3], -Sin[2 Pi k/3]}, {k, 0, 2}];
u[d_] := {Cos[d], Sin[d]}; o[d_] := w . u[d];
Print["T1: Summe w_k w_k^T = ", Simplify[Transpose[w] . w], " (Soll 3/2 Eins)"];
Print["T1: o_k - cos(d + 2 pi k/3) = ", Simplify[o[d] - Table[Cos[d + 2 Pi k/3], {k, 0, 2}]]];
Print["T1: u - (2/3) Summe o_k w_k = ", Simplify[u[d] - (2/3) Transpose[w] . o[d]]];
(* Potential V = cos 6 delta auf dem Kopien-Kreis; in Ueberlapp-Koordinaten o (Laenge |o|^2 = 3/2) bzw. Anteils-Koordinaten c = (2/3) o *)
V[d_] := Cos[6 d];
(* Bogenlaenge pro delta: |do/dd| und |dc/dd| *)
so = FullSimplify[Norm[D[o[t], t]] /. t -> d, Element[d, Reals]]; sc = FullSimplify[Norm[D[(2/3) o[t], t]] /. t -> d, Element[d, Reals]];
Print["Metrik: |do/dd| = ", so, ", |dc/dd| = ", sc];
(* Kraft (Gradient) und Steifigkeit (zweite Ableitung) bezogen auf Bogenlaenge s: F_s = -V'/s', K_s = V''/s'^2 am Baum *)
Fo = -D[V[t], t]/so; Fc = -D[V[t], t]/sc; Ko = (D[V[t], {t, 2}] /. t -> Pi/6)/so^2; Kc = (D[V[t], {t, 2}] /. t -> Pi/6)/sc^2;
Print["Kraft c/o = ", Simplify[Fc/Fo], ", Steifigkeit c/o = ", Simplify[Kc/Ko], ", Verschiebung F/K in c relativ zu o : ", Simplify[(Fc/Kc)/(Fo/Ko)]];
Print["  (Verschiebung F/K in c-Laenge ist (2/3)-mal die in o-Laenge, also Delta c = (2/3) Delta o)"];
x0 = 0.0395773407`20;
kV = 2/3*2*Sqrt[6] Sin[x/2]; kK = 2/3*2*Norm[6 Sin[6 (Pi/6 - x)] (D[o[t], t] /. t -> Pi/6 - x)]/36;
Print["kappa Versatz (2/3 * H258) = ", FullSimplify[kV], " = ", N[kV /. x -> x0, 10]];
Print["kappa Kraft (2/3 * 2|F|/36) = ", FullSimplify[kK, 0 < x < 1/10], " = ", N[kK /. x -> x0, 10]];
Print["kappa Knotenkopie (F3, ohne 2/3) = 2 Sqrt[2/3] Sin[x] = ", N[2 Sqrt[2/3] Sin[x] /. x -> x0, 10]];
Print["Reihen: Versatz ", Series[kV, {x, 0, 3}] // Normal, "; Kraft ", Series[FullSimplify[kK, 0 < x < 1/10], {x, 0, 3}] // Normal, "; Knotenkopie ", Series[2 Sqrt[2/3] Sin[x], {x, 0, 3}] // Normal];
