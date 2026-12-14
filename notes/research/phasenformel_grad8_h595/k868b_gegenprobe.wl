(* H595 (k868b): Wolfram-Gegenprobe. Exakte symbolische Produkte fuer Stichproben-Woerter des Grads 8
   (zufaellige Klammerung, zufaellige Buchstaben, Lage N), freie Phasen a[0], a[1], a[2].
   Cayley-Dickson (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)). *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
cd[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]]; h = n/2;
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[cd[a, c] - cd[cj[d], b], cd[d, a] + cd[b, cj[c]]]];
e[k_] := UnitVector[16, k + 1];
uu[j_] := Cos[a[j]] e[2^j] + Sin[a[j]] e[2^j + 8];
randTree[n_] := If[n == 1, x, With[{k = RandomInteger[{1, n - 1}]}, {randTree[k], randTree[n - k]}]];
evalTree[t_, letters_] := Module[{it = 0, rec},
  rec[s_] := If[s === x, (it++; uu[letters[[it]]]), cd[rec[s[[1]]], rec[s[[2]]]]]; rec[t]];
SeedRandom[5952];
res = Table[Module[{t = randTree[8], ll = RandomInteger[{0, 2}, 8], w, core, th, n, s, ok, m, r, ang},
    w = TrigReduce /@ Expand[evalTree[t, ll]];
    core = AllTrue[Delete[w, {{1}, {9}}], # === 0 &];
    If[! core, {"kein Kern"},
     th = Cases[{w[[1]]}, Cos[z_] :> z, Infinity];
     th = If[th === {}, 0, First[th]];
     s = Simplify[w[[1]]/Cos[th]];
     (* Cos ist gerade: Vorzeichen von th aus dem Sin-Anteil *)
     If[th =!= 0 && Simplify[w[[9]] + s Sin[th]] === 0, th = -th];
     n = Table[Coefficient[th, a[j]], {j, 0, 2}];
     ok = Simplify[w[[1]] - s Cos[th]] === 0 && Simplify[w[[9]] - s Sin[th]] === 0;
     m = Total[n]/6; r = Mod[n[[2]]/2 + n[[3]], 3];
     ang = Simplify[(th /. {a[j_] :> 2 Pi j/3 - dd}) - (r Pi/3 - 6 m dd)];
     {"Kern", n, ok && AllTrue[n, EvenQ] && Abs[m] <= 1, ang}]], {200}];
Print["Stichproben Grad 8: ", Length[res], ", Kernwoerter: ", Count[res, {"Kern", __}]];
Print["Kernwoerter mit exakter Form s(Cos th, Sin th), n gerade, |m|<=1: ", Count[res, {"Kern", _, True, _}]];
Print["Differenz th(delta) - (r Pi/3 - 6 m delta) (muss ganzzahliges Vielfaches von Pi sein): ",
  Union[Cases[res, {"Kern", _, _, z_} :> z]]];
Print["Formen n: ", Tally[Cases[res, {"Kern", n_, _, _} :> n]]];
(* 45-Grad-Gleichung exakt: r Pi/3 - 6 m dd == Pi/4 + k Pi *)
Print["45 Grad bei m = 0: ", Reduce[Exists[{r, k}, Element[{r, k}, Integers] && r Pi/3 == Pi/4 + k Pi]]];
sol = Union[Flatten[Table[Mod[(r Pi/3 - Pi/4 - k Pi)/(6 m), Pi/18], {m, {-1, 1}}, {r, 0, 2}, {k, -3, 3}]]];
Print["delta-Werte (mod 10 Grad), bei denen ein m = +-1-Wort bei 45 Grad liegt (Grad): ", Union[sol 180/Pi]];
dm = N[Pi/12 - 395773/10^7, 20];
Print["gemessenes delta (Grad): ", dm 180/Pi, "; naechster 45-Grad-Wert Abstand (Grad): ",
  Min[Abs[Mod[dm - sol + Pi/36, Pi/18] - Pi/36]] 180/Pi];
Print["Strahl (r,m) = (2,1) am gemessenen delta (Grad): ", Mod[(2 Pi/3 - 6 dm) 180/Pi, 180]];
