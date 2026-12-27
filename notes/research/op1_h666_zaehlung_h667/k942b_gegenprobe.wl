(* k942b - Gegenprobe zu k942 (H667) in Wolfram, ausgefuehrt ueber WolframLanguageEvaluator.
   Die Zufallskontrolle (H667c, Saat 667) wird nicht in Wolfram gerechnet;
   gegengeprueft werden gamma-Werte, alle 56 Wurzeln der Ring-Zaehlgleichung,
   min |k* - n| und min |F(k=4)|. *)

t0 = -2 ArcTan[3/Sqrt[2]]; c = t0/(2 Pi);
a[n_] := N[Sqrt[n/2 (n/2 + 1)], 45];
ar = Table[a[n], {n, 2000}];
gM = g /. FindRoot[2 Total[Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 35];
gP = g /. FindRoot[Total[Range[2, 2001] Exp[-2 Pi g ar]] == 1, {g, 0.25}, WorkingPrecision -> 35];
gT = g /. FindRoot[2 Exp[-2 Pi g ar[[1]]] == 1, {g, 0.13}, WorkingPrecision -> 35];
Print["gamma_T = ", N[gT, 25]]; Print["gamma_M = ", N[gM, 25]]; Print["gamma_P = ", N[gP, 25]];
GAM = <"T" -> gT, "M" -> gM, "P" -> gP|>;

F[k_, s_, cc_, area_, g_, rng_, gam_] := Module[{D, e, x, q, S, N, y, nu, n},
  D = k + s cc; e = s cc; x = 2 Pi gam/D; q = Exp[-x];
  If[area == "A1" || area == "A3",
    S = Exp[-x Abs[e]] + Exp[-x (1 + e)]/(1 - q);
    If[rng == "Z", S += Exp[-x (1 - e)]/(1 - q)];
    If[area == "A3", S *= Exp[-Pi gam]];
    Return[g S - 1]];
  N = Ceiling[80/x] + 2; y = 2 Pi gam;
  S = Total[Table[nu = Abs[n + e]/D; Exp[-y Sqrt[nu (nu + 1)]], {n, 0, N - 1}]];
  If[rng == "Z", S += Total[Table[nu = Abs[-n + e]/D; Exp[-y Sqrt[nu (nu + 1)]], {n, 1, N - 1}]]];
  g S - 1];

EQS = Flatten[Table[{area, g, rng, gn}, {area, {"A1", "A2", "A3"}}, {g, {1, 2}}, {rng, {"Z", "N0"}}, {gn, {"T", "M", "P"}}], 3];
grid = Table[k, {k, 0.5, 12, 0.005}];
allroots = {};
Do[
  {area, g, rng, gn} = eq;
  Do[
    v = Table[F[k, s, c, area, g, rng, GAM[gn]], {k, grid}];
    idx = Select[Range[Length[grid] - 1], Sign[v[[#]]] != Sign[v[[# + 1]]] &];
    rl = Table[r /. FindRoot[F[k, s, c, area, g, rng, GAM[gn]] == 0, {k, grid[[i]], grid[[i + 1]]}, WorkingPrecision -> 40], {i, idx}];
    allroots[{s, area, g, rng, gn}] = rl;
    , {s, {1, -1}}];
  , {eq, EQS}];

nroots = Total[Length /@ Values[allroots]];
Print["n_roots = ", nroots];
Print["n_roots_sp = ", Total[Length /@ Select[Values[allroots], # =!= {} &]]];

minD = 1; minEntry = "";
Do[
  {s, area, g, rng, gn} = key;
  Do[
    n = Round[r]; d = Abs[r - n];
    If[d < minD, minD = d; minEntry = StringJoin["s", ToString[s], "_", area, "_g", ToString[g], "_", rng, "_", gn, " kstar=", ToString[N[r, 30]], " n=", ToString[n], " d=", ToString[N[d, 10]]]];
    Print["kstar_s", If[s == 1, "p", "m"], "_", area, "_g", g, "_", rng, "_", gn, " = ", N[r, 30]];
    , {r, allroots[key]}];
  , {key, Keys[allroots]}];
Print["min_dist_to_int = ", N[minD, 12]];
Print["min_dist_entry = ", minEntry];

minF4 = 1;
Do[{area, g, rng, gn} = eq; Do[v = Abs[F[4, s, c, area, g, rng, GAM[gn]]]; If[v < minF4, minF4 = v], {s, {1, -1}}], {eq, EQS}];
Print["min_abs_F_at_k4 = ", N[minF4, 12]];
