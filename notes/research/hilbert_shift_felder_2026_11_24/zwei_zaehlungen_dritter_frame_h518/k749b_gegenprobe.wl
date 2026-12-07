(* H518 Gegenprobe (Wolfram, ausgefuehrt 07.12.2026 ueber den Wolfram-Kernel): Zaehlgleichungen unabhaengig geloest
   (endliche Summe bis n = 500, FindRoot, WorkingPrecision 25), Paare, Lesarten V1/V2, Fenster. Rueckgabewert in k749b_out.txt.
   Erster Lauf mit NSum (WorkingPrecision 30) brach am Zeitlimit von 60 s ab, ohne Ausgabe. *)
spec = <|"S" -> Function[j, Sqrt[j (j + 1)]], "E" -> Function[j, j + 1/2]|>;
wt = <|"1" -> Function[j, 1], "2" -> Function[j, 2], "3" -> Function[j, 2 j + 1]|>;
f[g_, a_, x_?NumericQ] := Sum[g[n/2] Exp[-2 Pi x a[n/2]], {n, 1, 500}] - 1;
gam = Association@Flatten@Table[s <> w -> (x /. FindRoot[f[wt[w], spec[s], x], {x, 0.1`25, 0.5`25}, WorkingPrecision -> 25]), {s, Keys[spec]}, {w, Keys[wt]}];
b = 5494056/10^7; win = 35/10^5; abck = Log[2]/(Pi Sqrt[3]);
rows = Table[{p, r = Max[gam /@ p]/Min[gam /@ p], Tanh[ArcCosh[r]/2], Tanh[ArcCosh[r]]}, {p, Subsets[Keys[gam], {2}]}];
{N[gam, 12], N[Tanh[ArcCosh[gam["S2"]/abck]/2], 12], N[rows, 8], Select[rows, Abs[#[[3]] - b] <= win || Abs[#[[4]] - b] <= win &], N[Min[Abs[Flatten[rows[[All, 3 ;; 4]]] - b]], 6]}
