(* k507b (H290): unabhaengige Gegenprobe in Wolfram Language, exakt/symbolisch.
   Aufruf: wolframscript -file k507b_gegenprobe.wl > k507b_out.txt
   Ausgefuehrt am 29.11.2026 im Wolfram-Cloud-Kern in zwei Laeufen (Teile A/B, Teil C) mit gleichem Vorspann. *)
out = {}; pr[s___] := (AppendTo[out, StringJoin[ToString /@ {s}]]; Print[s]);
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_, gs_] := If[Length[x] == 1, x*y,
  Module[{h = Length[x]/2, a, b, c, d, g = Last[gs], in = Most[gs]},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c, in] + g*mulg[cj[d], b, in], mulg[d, a, in] + mulg[b, cj[c], in]]]];
gs = {-1, -1, -1, -1};
tens[g_] := With[{n = 2^Length[g]}, Table[mulg[UnitVector[n, i], UnitVector[n, j], g], {i, n}, {j, n}]];
T = tens[gs]; TO = tens[Most[gs]];
p[x_, y_] := Expand[y . (x . T)];   (* Komponente k: Summe x_i y_j T[i,j,k] *)
ee[i_] := UnitVector[16, i + 1];
sp[x_] := {x[[1]] + I x[[9]], x[[2 ;; 8]] + I x[[10 ;; 16]]};
jn[z_, w_] := Join[{ComplexExpand[Re[z]]}, ComplexExpand[Re[w]], {ComplexExpand[Im[z]]}, ComplexExpand[Im[w]]];
cr[a_, b_] := Rest[Prepend[b, 0] . (Prepend[a, 0] . TO)];
cc[e_] := e /. Complex[a_, b_] :> Complex[a, -b];
uu[al_, q_] := Join[{0}, Cos[al] q, {0}, Sin[al] q];
unit[k_] := UnitVector[7, k];

pr["k507b (H290): Gegenprobe Wolfram, exakt"];
(* A1 symbolisch *)
xs = Array[x, 16]; ys = Array[y, 16];
{z1, w1} = sp[xs]; {z2, w2} = sp[ys];
kern = z1 z2 - cc[w1] . w2;
rich = cc[z1] w2 + z2 w1 + cc[cr[w1, w2]];
fo = Join[{Expand[(kern + cc[kern])/2]}, Expand[(rich + cc[rich])/2], {Expand[(kern - cc[kern])/(2 I)]}, Expand[(rich - cc[rich])/(2 I)]];
pr["A1 Formel symbolisch (32 freie Variablen), Rest: ", Union[Expand[p[xs, ys] - fo]]];
(* A2/A3 *)
leck = Simplify[Sum[If[i == j, 0, Module[{v = p[uu[th, unit[i]], uu[th, unit[j]]], w}, w = v[[2 ;; 8]] + I v[[10 ;; 16]];
      Total[ComplexExpand[Im[w Exp[-I th]]]^2]]], {i, 7}, {j, 7}]];
pr["A3 Leck(theta) - 42 Sin[3 theta]^2 = ", FullSimplify[leck - 42 Sin[3 th]^2]];
pr["A2 Nullstellen in [0, Pi]: ", th /. Solve[42 Sin[3 th]^2 == 0 && 0 <= th <= Pi, th]];
(* A4 *)
mph[c_] := Transpose[Table[Module[{s = sp[ee[k]]}, jn[s[[1]], c s[[2]]]], {k, 0, 15}]];
mkj = Transpose[Table[Module[{s = sp[ee[k]]}, jn[cc[s[[1]]], cc[s[[2]]]]], {k, 0, 15}]];
aut[m_] := Union[Flatten[Table[Simplify[m . p[ee[i], ee[j]] - p[m . ee[i], m . ee[j]]], {i, 0, 15}, {j, 0, 15}]]];
W = mph[Exp[2 Pi I/3]];
pr["A4 Phase e^(2 Pi I/3): Rest ", aut[W], "; Konjugation: Rest ", aut[mkj], "; W^3 = 1: ", MatrixPower[W, 3] == IdentityMatrix[16],
   "; C W C = W^-1: ", Simplify[mkj . W . mkj - Inverse[W]] == ConstantArray[0, {16, 16}]];
pr["   Phasen e^(2 Pi I/n), n = 1..12, Automorphismus bei n = ", Select[Range[12], aut[mph[Exp[2 Pi I/#]]] === {0} &]];
(* A5 *)
Le8 = Transpose[Table[p[ee[8], ee[k]], {k, 0, 15}]]; Re8 = Transpose[Table[p[ee[k], ee[8]], {k, 0, 15}]];
G = -Le8/2 - Re8;
ik = Transpose[Table[Module[{s = sp[ee[k]]}, jn[-(3 I/2) s[[1]], -(I/2) s[[2]]]], {k, 0, 15}]];
pr["A5 G = (-I/2 auf C^7) + (-3I/2 auf dem Kern): ", G == ik];
(* A6 *)
zd = Flatten[Table[If[b == a + 8, Nothing, {(ee[a] + ee[b])/Sqrt[2], (ee[a] - ee[b])/Sqrt[2]}], {a, 1, 7}, {b, 9, 15}], 2];
pa = Select[Tuples[zd, 2], Union[p[#[[1]], #[[2]]]] === {0} &];
pr["A6 ", Length[zd], " Basis-Nullteiler, ", Length[pa], " Paare; h = ", Union[(cc[sp[#[[1]]][[2]]] . sp[#[[2]]][[2]]) & /@ pa],
   "; Kreuzprodukt = ", Union[Flatten[cr[sp[#[[1]]][[2]], sp[#[[2]]][[2]]] & /@ pa]], "; q = ", Union[(sp[#][[2]] . sp[#][[2]]) & /@ zd]];
(* A7 symbolisch: allgemeines p auf der Sphaere *)
q7 = Array[q, 7];
F = ((ee[0] + ee[8])/Sqrt[2] + uu[de, q7])/Sqrt[2];
f3 = Simplify[Expand[p[p[F, F], F]] //. q[7]^k_ /; k >= 2 :> q[7]^(k - 2) (1 - Sum[q[i]^2, {i, 6}])];
pr["A7 (F/Sqrt2)^3 + 1 fuer Kern bei 45 Grad, allgemeines delta und p (|p| = 1): ", Union[Simplify[f3 + ee[0]]]];
zc = Cos[ka] ee[0] + Sin[ka] ee[8];
Fk = (zc + uu[de, unit[1]])/Sqrt[2];
f3k = Simplify[p[p[Fk, Fk], Fk]];
pr["   allgemeiner Kernwinkel kappa: (F/Sqrt2)^3 = ", InputForm[f3k[[1]]], " + (", InputForm[f3k[[9]]], ") e8 + (", InputForm[Simplify[f3k[[2]]]], ") e1 + (", InputForm[Simplify[f3k[[10]]]], ") e9"];
pr["   Bedingung (F/Sqrt2)^3 = -1: kappa = ", InputForm[ka /. Solve[f3k[[1]] == -1 && f3k[[9]] == 0 && -Pi < ka <= Pi, ka]]];
(* B1/B2 an Beispielen *)
Fb = z0 ee[0] + z8 ee[8] + uu[de, unit[1]];
wb = {p[Fb, Fb], p[p[Fb, Fb], Fb], p[Fb, p[Fb, Fb]], p[p[Fb, Fb], p[Fb, Fb]], p[p[p[Fb, Fb], Fb], Fb]};
pr["B1 d/d delta des Kernanteils von F^2, (F^2)F, F(F^2), (F^2)(F^2), ((F^2)F)F: ", Union[Flatten[Simplify[D[#[[{1, 9}]], de]] & /@ wb]]];
a1 = uu[al, unit[1]]; b2 = uu[be, unit[2]]; c3 = uu[ga, unit[3]]; d4 = uu[ga, unit[4]];
pr["B2 Kern von (ab)(ab), (ab)(ba), ((ab)a)b fuer a = u_alpha(e1), b = u_beta(e2): ",
   Simplify[#[[{1, 9}]]] & /@ {p[p[a1, b2], p[a1, b2]], p[p[a1, b2], p[b2, a1]], p[p[p[a1, b2], a1], b2]}];
pr["B3 Kern von (ab)c, c = u_gamma(e3): ", InputForm[TrigReduce[p[p[a1, b2], c3][[{1, 9}]]]], "; mit c = u_gamma(e4): ", Simplify[p[p[a1, b2], d4][[{1, 9}]]]];
d7 = uu[et, unit[7]];
pr["B3+ Kern von ((ab)c)d, a,b,c,d entlang e1,e2,e4,e7 mit Phasen alpha,beta,gamma,eta: ", InputForm[TrigReduce[p[p[p[a1, b2], d4], d7][[{1, 9}]]]]];
(* C: Stichprobe, Woerter bis Grad 3, exakt *)
xz = 395773/10^7; eng = 156/10^8;
cand[sig_] := Module[{z, FI, FR, w1, w2, w3, all, fs},
  z = (ee[0] + sig ee[8])/Sqrt[2];
  FI = z + uu[Pi/12 - ph, unit[1]]; FR = z + uu[Pi/6 - ph, unit[2]];
  w1 = {FI, FR}; w2 = Flatten[Table[p[a, b], {a, w1}, {b, w1}], 1];
  w3 = Join[Flatten[Table[p[a, b], {a, w1}, {b, w2}], 1], Flatten[Table[p[a, b], {a, w2}, {b, w1}], 1]];
  all = Join[w2, w3];
  fs = Select[Flatten[TrigReduce[all]], ! FreeQ[#, ph] &];
  {Length[all], Union[Flatten[Simplify[D[#[[{1, 9}]], ph]] & /@ all]], Length[fs], Union[fs /. {a_. Cos[b_] :> Cos[b], a_. Sin[b_] :> Sin[b]}]}];
Do[Module[{r = cand[sig], fn, res, alle},
   fn = r[[4]];
   res = Union[Flatten[Table[{ph /. Solve[f == 0 && 0 < ph < Pi/12, ph], ph /. Solve[D[f, ph] == 0 && 0 < ph < Pi/12, ph]}, {f, fn}]]] /. ph -> Nothing;
   alle = Union[Flatten[Table[{ph /. Solve[f == 0 && 0 <= ph < Pi/2, ph], ph /. Solve[D[f, ph] == 0 && 0 <= ph < Pi/2, ph]}, {f, fn}]]] /. ph -> Nothing;
   pr["C Variante ", If[sig == 1, "V+", "V-"], ": ", r[[1]], " Woerter bis Grad 3; d/dphi des Kernanteils: ", r[[2]], "; nicht konstante Komponenten: ", r[[3]]];
   pr["   verschiedene Funktionen von phi (bis auf konstante Faktoren): ", InputForm[fn]];
   pr["   Kandidaten exakt in (0, Pi/12): ", res, "; im engen Fenster: ", Select[res, Abs[N[# - xz, 20]] <= eng &]];
   pr["   zur Einordnung: alle Nullstellen und Extrema in [0, Pi/2): ", InputForm[alle]]], {sig, {1, -1}}];
StringRiffle[out, "\n"]
