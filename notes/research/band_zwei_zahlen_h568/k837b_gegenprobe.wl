(* k837b: Gegenprobe zu H568 (k837), unabhaengig; nur echte Zielwerte, ohne Zufallskontrolle *)
phi = 395773/10000000; xlo = 36378188/10000000; xhi = 36425228/10000000;
r[m_, x_] := m x - Round[m x]; fold[y_] := y - Round[y];
thetas = {Pi/4, Pi/6, Pi/12}; qs = {1, 3}; ms = {1, 2, 3, 4};
grid = N[Subdivide[xlo, xhi, 4000]];
roots[f_] := Module[{v = f /@ grid, idx},
  idx = Select[Range[Length[grid] - 1], v[[#]] v[[# + 1]] < 0 && Abs[v[[#]] - v[[# + 1]]] < 1/10 &];
  (x /. FindRoot[f[x], {x, grid[[#]], grid[[# + 1]]}]) & /@ idx];
(* V1: (C', D): |r_m'(x)| / |r_1(x)| = q phi / theta, alpha = theta/|r_1| <= 2 Pi *)
v1 = Flatten[Table[
   With[{f = Function[x, N[Abs[r[mp, x]] - q phi/th Abs[r[1, x]]]]},
    {th, q, mp, #, 2/#, th/Abs[r[1, #]]} & /@ Select[roots[f], th/Abs[r[1, #]] <= 2 Pi &]],
   {th, thetas}, {q, qs}, {mp, ms}], 3];
Print["V1 (C',D) Loesungen {theta, q, m', x, beta, alpha}: ", N[v1, 12]];
(* V1: B im Fenster? *)
Print["V1 x=(n+1/2)/m im Fenster: ", Select[Flatten[Table[(n + 1/2)/m, {m, {1, 2, 4}}, {n, 0, 45}]], xlo <= # <= xhi &]];
(* V1: F4 *)
dB[x_] := Min[Table[Abs[Abs[r[m, x]] - 1/2], {m, {1, 2, 4}}]];
dD[x_, th_] := Min[Flatten[Table[N[Abs[Abs[r[mp, x]] - q phi Abs[r[1, x]]/th]], {q, qs}, {mp, ms}]]];
f4 = Min[Table[Min[Max[dB[#], dD[#, th]] & /@ grid], {th, thetas}]];
Print["V1 F4 (Gitter 4001): ", N[f4, 12], "  min d_B im Fenster: ", N[Min[dB /@ grid], 12]];
(* V2: (C', D): v_1 = s theta/alpha, v_m' = fold((m'-1) x + s theta/alpha), |v_m'| = q phi/alpha *)
v2 = Flatten[Table[
   If[th/al <= 1/2 && mp > 1,
    With[{f = Function[x, N[Abs[fold[(mp - 1) x + s th/al]] - q phi/al]]},
     {al, s, th, q, mp, #, 2/#, Mod[N[s th/al] - #, 1]} & /@ roots[f]], {}],
   {al, {Pi, 2 Pi}}, {s, {1, -1}}, {th, thetas}, {q, qs}, {mp, ms}], 5];
Print["V2 (C',D) Loesungen {alpha, s, theta, q, m', x, beta, h}: ", N[v2, 12]];
(* V2: (B, C'): |v_m| = 1/2 heisst (m-1) x + s theta/alpha == 1/2 (mod 1); pruefe, ob das im Fenster geht *)
bc = Flatten[Table[If[th/al <= 1/2 && m > 1,
    Select[Table[(n + 1/2 - s th/al)/(m - 1), {n, 0, 15}], xlo <= # <= xhi &], {}],
   {al, {Pi, 2 Pi}}, {s, {1, -1}}, {th, thetas}, {m, {2, 4}}]];
Print["V2 (B,C') Loesungen im Fenster: ", N[bc, 12]];
(* V2: (B, D): h = 1/2 - m x, dann |fold((m'-m) x + 1/2)| = q phi/alpha *)
bd = Flatten[Table[If[mp != m,
    With[{f = Function[x, N[Abs[fold[(mp - m) x + 1/2]] - q phi/al]]}, roots[f]], {}],
   {al, {Pi, 2 Pi}}, {q, qs}, {m, {1, 2, 4}}, {mp, ms}]];
Print["V2 (B,D) Loesungen im Fenster: ", N[bd, 12]];
