(* k846b: Wolfram-Gegenprobe zu k846 (Test H573). Teil a hochgenau, dazu ein kleiner unabhaengig geschriebener Lauf des Automaten
   (n = 1, s = +1, Schwelle 1/2, Start S1 auf k0 = 8, 40 Windungen, nsub = 200). Vergleich mit k846_out.txt (Python). *)
tau0 = -2 ArcTan[3/Sqrt[2]];
c = tau0/(2 Pi);
Print["cos(tau0) exakt = ", FullSimplify[Cos[tau0]]];
Print["c = ", N[c, 30]];
Print["f+ = ", N[Mod[c, 1], 30], "   f- = ", N[Mod[-c, 1], 30], "   Summe = ", N[Mod[c, 1] + Mod[-c, 1], 30]];
delta[n_, k_, s_] := Mod[(k + s c)/n, 1];
Print["Periode n in k: ", And @@ Flatten[Table[Abs[N[delta[n, k + n, s] - delta[n, k, s], 40]] < 10^-35, {n, 1, 4}, {k, 1, 12}, {s, {1, -1}}]]];
Print["Symmetrie delta_n(k,s) = 1 - delta_n(n-k,-s): ",
  And @@ Flatten[Table[If[N[delta[n, k, s], 40] > 10^-35, Abs[N[delta[n, k, s] - (1 - delta[n, n - k, -s]), 40]] < 10^-35, True],
     {n, 1, 4}, {k, 1, 12}, {s, {1, -1}}]]];
Print["l_(k+1) - l_k = 1: ", And @@ Flatten[Table[Simplify[(k + 1 + s c) - (k + s c)] == 1, {k, 1, 12}, {s, {1, -1}}]]];
Print["delta_n(k,+1), n=2..4, k=1..4 (6 Stellen):"];
Print[Table[N[delta[n, k, 1], 6], {n, 2, 4}, {k, 1, 4}]];

(* Automat, unabhaengige Implementierung *)
ns = 200; thr = 1/2; eps = 10.^-9; k0 = 8;
cN = N[c, 20];
edgesF[ell_] := Module[{nw = Floor[ell + eps], d},
  d = ell - nw; If[d < eps, d = 0.];
  DeleteDuplicates[Join[Range[0., nw - 1.], If[d > 0, {1. nw}, {}], {ell}], Abs[#1 - #2] < eps &]];
stepF[old_, ell_] := Module[{No = Length[old], P, tot, F, fr, E, cells, vals, nbs},
  P = Prepend[Accumulate[old], 0]; tot = Last[P];
  F[m_] := Floor[m/No]*tot + P[[Mod[m, No] + 1]];
  fr[i0_, i1_] := (F[i1] - F[i0])/(i1 - i0);
  E = edgesF[ell];
  cells = Partition[E, 2, 1];
  vals = Map[Function[ab, Module[{a = ab[[1]], b = ab[[2]], w, ya, yb, Ia, Ib, W, l, cc, r},
      If[b <= 1 + eps, 0,
       w = b - a; ya = Max[a - 1, 0.]; yb = b - 1;
       Ia = Round[ya ns]; Ib = Max[Round[yb ns], Ia + 1]; W = Max[Round[w ns], 1];
       l = Boole[fr[Ia - W, Ia] >= thr - eps]; cc = Boole[fr[Ia, Ib] >= thr - eps]; r = Boole[fr[Ib, Ib + W] >= thr - eps];
       BitAnd[BitShiftRight[110, 4 l + 2 cc + r], 1]]]], cells];
  nbs = Round[E ns]; nbs[[-1]] = Round[ell ns]; nbs[[1]] = 0;
  Flatten[MapThread[ConstantArray[#1, #2] &, {vals, Differences[nbs]}]]];
ell0 = k0 + cN;
cur = ConstantArray[0, Round[ell0 ns]];
x0 = Floor[(ell0 - 1)/2];
cur[[x0 ns + 1 ;; (x0 + 1) ns]] = 1;
tots = {}; Ns = {};
Do[cur = stepF[cur, k0 + t + cN]; AppendTo[tots, Total[cur]]; AppendTo[Ns, Length[cur]], {t, 1, 40}];
Print["Einsen-Stuetzstellen je Windung t = 1..40:"]; Print[tots];
Print["Windungslaenge in Stuetzstellen:"]; Print[Ns];
Print["Einsen-Anteil je Windung (6 Stellen):"]; Print[N[tots/Ns, 6]];
