(* k902b: Wolfram-Gegenprobe zu H627 (k902). a1/a2 exakt; gamma_M, gamma_P mit FindRoot (abgebrochene Summe);
   Z_X und <a>_X mit NSum; Tabellen b1-b4 unabhaengig; Zufallsanteile exakt als Intervallmass. *)
wp = 40; nmax = 500; tol = 5/10000;
(* a1 exakt *)
q[n_, r_] := (r^n - 1)/(r^n + 1);
gLs = (1 + t^2)/(1 - t^2); e2s = (1 + t)/(1 - t);
Print["a1 Reste = ", FullSimplify[{q[1, gLs] - t^2, q[1, e2s] - t, q[2, Sqrt[e2s]] - t, Cosh[2 ArcTanh[t]] - gLs}, 0 < t < 1]];
(* a2 exakt *)
pp = 1/(1 + t^2); pm = t^2/(1 + t^2);
Print["a2 Reste = ", Simplify[{pp + pm - 1, pp^2 - pm^2 - (1 - t^2)/(1 + t^2), pp^2 - pm^2 - 1/gLs, pm^2/pp^2 - t^4}]];
area[n_] := Sqrt[(n/2) (n/2 + 1)];
ar = Table[N[area[n], wp + 10], {n, nmax}];
gM = g /. FindRoot[Total[2 Exp[-2 Pi g ar]] == 1, {g, 2375/10000}, WorkingPrecision -> wp];
gP = g /. FindRoot[Total[Range[2, nmax + 1] Exp[-2 Pi g ar]] == 1, {g, 274/1000}, WorkingPrecision -> wp];
gT = Log[2]/(Pi Sqrt[3]); gW = Log[3]/Pi;
gam = <|"T" -> N[gT, wp], "M" -> gM, "P" -> gP, "W" -> N[gW, wp]|>;
ns[f_] := NSum[f[n], {n, 1, Infinity}, WorkingPrecision -> wp, NSumTerms -> 500, PrecisionGoal -> 30, AccuracyGoal -> 32];
wt = <|"M" -> (2 &), "P" -> (# + 1 &)|>; aa = <|"M" -> area, "P" -> area, "W" -> (#/2 &)|>; wt["W"] = (2 &);
(* liefert {Z, Z <a>} *)
zz["T", th_] := With[{p = 2 Exp[-2 Pi gam["T"] N[Sqrt[3]/2, wp]/th]}, {p, p Sqrt[3]/2}];
zz[x_, th_] := zz[x, th] = Module[{b = N[th, wp], c = gam[x], w = wt[x], a = aa[x]},
  {ns[Function[n, w[n] Exp[-2 Pi c a[n]/b]]], ns[Function[n, w[n] a[n] Exp[-2 Pi c a[n]/b]]]}];
zed[x_, th_] := zz[x, th][[1]]; am[x_, th_] := zz[x, th][[2]]/zz[x, th][[1]];
fm[v_] := ToString[NumberForm[N[v, 15], 15, ExponentFunction -> (Null &)]];
sx = Association[Table[x -> 2 Pi gam[x] am[x, 1], {x, {"T", "M", "P", "W"}}]];
(* s_X unabhaengig auch als Differenzenquotient von -ln Z nach 1/theta *)
h = 10^-9;
Do[Print["Z_", x, "(1) = ", fm[zed[x, 1]]]; Print["s_", x, " = ", fm[sx[x]]];
  Print["a3 ", x, ": Z(1) - 1 = ", N[zed[x, 1] - 1, 3], ", Differenzenquotient - s = ", N[-(Log[zed[x, 1/(1 + h)]] - Log[zed[x, 1/(1 - h)]])/(2 h) - sx[x], 3]], {x, {"T", "M", "P", "W"}}];
gL = gam["M"]/gam["T"]; b2v = (gL - 1)/(gL + 1); beta = Sqrt[b2v]; eta = ArcTanh[beta];
Print["gamma_M = ", fm[gM]]; Print["gamma_P = ", fm[gP]]; Print["gamma_L = ", fm[gL]]; Print["beta^2 = ", fm[b2v]]; Print["beta_sym = ", fm[beta]];
Print["a2 Netto = ", fm[(1/(1 + b2v))^2 - (b2v/(1 + b2v))^2]]; Print["a2 Rueckweg/Hinweg = ", fm[b2v^2]];
Print["a4 T_M/T_T L1 = ", fm[gL], ", L2 = ", fm[gam["T"]/gam["M"]]];
(* Tabellen *)
rl = {gL, gam["P"]/gam["T"], gam["P"]/gam["M"], gam["W"]/gam["T"], gam["W"]/gam["M"], gam["W"]/gam["P"], Cosh[eta], Exp[eta], Exp[2 eta], N[Sqrt[3], wp], N[3, wp]};
rn = {"gamma_L", "gP/gT", "gP/gM", "gW/gT", "gW/gM", "gW/gP", "cosh eta", "e^eta", "e^2eta", "sqrt3", "3"};
marked = {"q1(gamma_L)", "q1(e^2eta)", "q2(e^eta)"};
v1 = Flatten[MapThread[Function[{r, s}, Transpose[{# <> "(" <> s <> ")" & /@ {"q1", "q2", "q3", "q4", "Carnot", "CA", "Sdot"},
    {q[1, r], q[2, r], q[3, r], q[4, r], 1 - 1/r, 1 - 1/Sqrt[r], (r - 1)^2/r}}]], {rl, rn}], 1];
v2 = Flatten[MapThread[Function[{r, s}, Flatten[Table[With[{tw = ((r^n + 1)/2)^(1/n), ns2 = ToString[n]},
    {{"w" <> ns2 <> "(" <> s <> ")", (tw - 1)/(r - 1)}, {"Tw" <> ns2 <> "/Th(" <> s <> ")", tw/r}, {"1-Tc/Tw" <> ns2 <> "(" <> s <> ")", 1 - 1/tw}}], {n, {2, 4}}], 1]], {rl, rn}], 1];
pick = {1, 2, 3, 7, 8};
v3 = Flatten[Table[With[{r = rl[[i]], s = rn[[i]]},
    Module[{ar0 = am[x, 1], arr = am[x, r], hi = am[x, Sqrt[r]], lo = am[x, 1/Sqrt[r]], z = zed[x, r]},
     {{x <> ": Q(" <> s <> ")", (arr - ar0)/(arr + ar0)}, {x <> ": Qs(" <> s <> ")", (hi - lo)/(hi + lo)},
      {x <> ": 1-a(1)/a(r) (" <> s <> ")", 1 - ar0/arr}, {x <> ": lnZ(" <> s <> ")", Log[z]}, {x <> ": 1-1/Z(" <> s <> ")", 1 - 1/z}}]],
    {x, {"M", "P", "W"}}, {i, pick}], 2];
ks0 = {{"cosh eta", Cosh[eta]}, {"gamma_L", gL}, {"e^eta", Exp[eta]}};
ks = Join[ks0, {"1/(" <> #[[1]] <> ")", 1/#[[2]]} & /@ ks0];
base = Join @@ MapThread[Function[{f, l}, {"[" <> f <> "] " <> #[[1]], #[[2]]} & /@ Select[l, ! MemberQ[marked, #[[1]]] &]], {{"b1", "b2", "b3"}, {v1, v2, v3}}];
v4 = Flatten[Table[{e[[1]] <> " * " <> k[[1]], e[[2]] k[[2]]}, {e, base}, {k, ks}], 1];
share[vals_, {lo_, hi_}] := Module[{m = IntervalIntersection[Interval @@ ({# - tol, # + tol} & /@ N[vals]), Interval[N[{lo, hi}]]]},
   Total[(#[[2]] - #[[1]]) & /@ (List @@ m)]/(hi - lo)];
Do[Module[{name = f[[1]], l = f[[2]]},
  Do[Module[{tn = tg[[1]], tv = tg[[2]], hits, non, key},
    key = name <> "_" <> tn;
    hits = Select[l, Abs[#[[2]] - tv] <= tol &];
    non = SortBy[Select[l, ! MemberQ[marked, #[[1]]] && ! Abs[#[[2]] - tv] < 10^-20 &], N[Abs[#[[2]] - tv], 30] &];
    Print[key, " Trefferzahl = ", Length[hits]];
    Print[key, " Treffer ohne Identitaet = ", Count[hits, e_ /; ! MemberQ[marked, e[[1]]] && ! Abs[e[[2]] - tv] < 10^-20]];
    Print[key, " Treffer = ", StringRiffle[(#[[1]] <> " : " <> fm[#[[2]]]) & /@ hits, "; "]];
    Print[key, " naechster Wert ohne Identitaet = ", fm[non[[1, 2]]], "  (", non[[1, 1]], ")"];
    Print[key, " Zufallsanteil (exakt, Intervallmass) = ", fm[share[non[[All, 2]], tg[[3]]]]]],
   {tg, {{"B2", b2v, {2/10, 4/10}}, {"B", beta, {45/100, 65/100}}}}];
  Print[name, " Anzahl Werte = ", Length[l]]],
 {f, {{"b1", v1}, {"b2", v2}, {"b3", v3}, {"b4", v4}}}];
all = Association[Join[{"b1", #[[1]]} -> #[[2]] & /@ v1, {"b2", #[[1]]} -> #[[2]] & /@ v2, {"b3", #[[1]]} -> #[[2]] & /@ v3, {"b4", #[[1]]} -> #[[2]] & /@ v4]];
keys = {{"b1", "q1(gamma_L)"}, {"b1", "q1(e^2eta)"}, {"b1", "q2(e^eta)"}, {"b1", "q1(e^eta)"}, {"b1", "q2(gamma_L)"}, {"b1", "Sdot(sqrt3)"}, {"b1", "Carnot(gP/gT)"},
  {"b2", "1-Tc/Tw2(sqrt3)"}, {"b2", "w2(gW/gM)"}, {"b2", "1-Tc/Tw2(e^eta)"}, {"b2", "1-Tc/Tw2(3)"}, {"b2", "w4(gP/gM)"}, {"b2", "w4(cosh eta)"},
  {"b3", "M: 1-a(1)/a(r) (e^eta)"}, {"b3", "M: 1-a(1)/a(r) (gamma_L)"}, {"b3", "P: 1-1/Z(gP/gM)"}, {"b3", "P: Q(gP/gT)"}, {"b3", "M: 1-1/Z(cosh eta)"},
  {"b3", "W: 1-1/Z(e^eta)"}, {"b3", "W: 1-1/Z(gamma_L)"}, {"b3", "M: 1-1/Z(gamma_L)"}, {"b3", "P: Qs(gamma_L)"}, {"b3", "W: Qs(gP/gT)"},
  {"b3", "M: lnZ(gP/gM)"}, {"b3", "P: lnZ(cosh eta)"}, {"b3", "W: Q(cosh eta)"},
  {"b4", "[b3] M: 1-1/Z(gamma_L) * 1/(cosh eta)"}, {"b4", "[b2] w2(sqrt3) * 1/(gamma_L)"}};
Do[Print["V", IntegerString[k, 10, 2], " = ", fm[all[keys[[k]]]], "   # ", keys[[k, 1]], " ", keys[[k, 2]]], {k, Length[keys]}];
