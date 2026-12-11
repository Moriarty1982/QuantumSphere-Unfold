(* k845b - Wolfram-Gegenprobe zu H572, nur Teile a und b (numerisch, N[..,30]) *)
tau0 = -2 ArcTan[3/Sqrt[2]];
c = N[tau0/(2 Pi), 30];
Print["cos(tau0) exakt: ", FullSimplify[Cos[-2 ArcTan[3/Sqrt[2]]]]];
Print["c = ", c];
nn[x_] := Abs[x - Round[x]];
(* Teil a *)
Do[Print["delta n=", n, " k=", k, " s=+1: ", N[Mod[(k + c)/n, 1], 12], "  s=-1: ", N[Mod[(k - c)/n, 1], 12]], {n, 2, 4}, {k, 1, n}];
Print["a2 Periode n in k: ", And @@ Flatten@Table[Abs[Mod[(k + s c)/n, 1] - Mod[(k + n + s c)/n, 1]] < 10^-25, {n, 2, 12}, {s, {1, -1}}, {k, 1, 3 n}]];
Print["a3 s-Abhaengigkeit: ", And @@ Flatten@Table[Abs[Mod[(k + c)/n, 1] - Mod[(k - c)/n, 1]] > 10^-8, {n, 2, 4}, {k, 1, n}]];
Print["a4 k mod n: ", And @@ Flatten@Table[Length[DeleteDuplicates[Table[Round[Mod[(k + s c)/n, 1], 10^-8], {k, 1, n}]]] == n, {n, 2, 4}, {s, {1, -1}}]];
dmin = Min@Flatten@Table[nn[Mod[(k + s c)/n, 1] - t], {n, 2, 12}, {k, 1, 50}, {s, {1, -1}}, {t, {0, 1/4, 1/2, 3/4}}];
Print["a5 Mindestabstand zu {0,1/4,1/2,3/4}, n=2..12, k<=50: ", N[dmin, 10]];
(* Teil b *)
Print["Tabelle D_{n,t}(k,s):"];
Do[
  kk = If[Mod[4, n] == 0, n, Mod[4, n]];
  grid = Flatten@Table[{{k, s}, N[Abs[nn[(k + s c)/n] - t], 12]}, {k, 1, n}, {s, {1, -1}}, 1];
  vmin = Min[grid[[All, 2]]];
  argm = Select[grid, Abs[#[[2]] - vmin] < 10^-12 &][[All, 1]];
  Print["n=", n, " t=", t, ": ", grid];
  Print["   Minimum ", vmin, " bei ", argm, " eindeutig: ", Length[argm] == 1, "; Punkt (", kk, ",+1): D = ", Select[grid, #[[1]] == {kk, 1} &][[1, 2]], "; eindeutiges Minimum dort: ", argm == {{kk, 1}}],
  {n, 2, 4}, {t, {0, 1/4, 1/2}}];
Print["Handwerte ||(4+c)/n||, n=2,3,4: ", Table[N[nn[(4 + c)/n], 6], {n, 2, 4}]];
Print["Abstand n=3,t=1/4 bei (4,+1): ", N[Abs[nn[(4 + c)/3] - 1/4], 6], "; |c|/4 = ", N[Abs[c]/4, 6], "; ||(4-c)/4|| = ", N[nn[(4 - c)/4], 6]];
cnt[cp_] := Count[Flatten@Table[
   Module[{kk = If[Mod[4, n] == 0, n, Mod[4, n]], grid, vmin, argm},
    grid = Flatten@Table[{{k, s}, Abs[nn[(k + s cp)/n] - t]}, {k, 1, n}, {s, {1, -1}}, 1];
    vmin = Min[grid[[All, 2]]]; argm = Select[grid, Abs[#[[2]] - vmin] < 10^-12 &][[All, 1]];
    argm == {{kk, 1}} && Select[grid, #[[1]] == {kk, 1} &][[1, 2]] < 0.02], {n, 2, 4}, {t, {0, 1/4, 1/2}}], True];
SeedRandom[572];
Print["wahre Trefferzahl: ", cnt[c], "; Zufallskontrolle (Wolfram-Zufall, Saat 572, andere Folge als numpy), 2000 c': Verteilung ",
  Tally[Table[cnt[RandomReal[{-1/2, 1/2}]], 2000]]];
