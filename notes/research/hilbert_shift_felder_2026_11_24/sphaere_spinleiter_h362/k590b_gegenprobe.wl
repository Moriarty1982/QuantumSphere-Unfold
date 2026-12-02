(* k590b / H362: Gegenprobe in Wolfram Language. Eigenwerte, Dimensionen, Zählungen B1-B14, Auswahl in Teil C. *)
(* Teil A: Dimensionen harmonischer Polynome und Eigenwert über Gegenbauer-/Kugelfunktionen *)
vars4 = {x1, x2, x3, x4}; vars3 = {y1, y2, y3};
hdim[k_, vs_] := Module[{mons, c, p, eqs},
  mons = MonomialList[Total[vs]^k, vs] /. n_Integer*m_ :> m;
  c = Array[a, Length[mons]]; p = c . mons;
  eqs = CoefficientList[Laplacian[p, vs], vs] // Flatten;
  Length[mons] - MatrixRank[D[eqs, {c}]]];
Print["S3 dims k=1..6: ", Table[hdim[k, vars4], {k, 1, 6}], " soll ", Table[(k + 1)^2, {k, 1, 6}]];
Print["S2 dims l=1..5: ", Table[hdim[l, vars3], {l, 1, 5}], " soll ", Table[2 l + 1, {l, 1, 5}]];
(* zonale Moden auf S3: U_k(cos chi) = sin((k+1)chi)/sin(chi); Laplace-Beltrami radial *)
Print["S3 zonale Moden, Rest gegen -k(k+2): ", Table[FullSimplify[
   (D[Sin[ch]^2 D[Sin[(k + 1) ch]/Sin[ch], ch], ch]/Sin[ch]^2 + k (k + 2) Sin[(k + 1) ch]/Sin[ch])], {k, 1, 6}]];
Print["S2 zonale Moden, Rest gegen -l(l+1): ", Table[FullSimplify[
   D[Sin[t] D[LegendreP[l, Cos[t]], t], t]/Sin[t] + l (l + 1) LegendreP[l, Cos[t]]], {l, 1, 5}]];
(* Teil B *)
loese[w_, c_, w1_] := Module[{f, g},
  f[gg_?NumericQ] := Sum[w[k]*w1^(-gg*c[k]), {k, 1, 600}] - 1;
  g /. FindRoot[f[g], {g, 1.2, 2.5}, WorkingPrecision -> 30, Method -> "Secant"]];
beta[g_] := Sqrt[(g - 1)/(g + 1)];
s3[k_] := Sqrt[k (k + 2)/3]; s3g[k_] := (k + 1)/2; s2[l_] := Sqrt[l (l + 1)/2];
mono[k_] := Sqrt[(k (k + 2) - 1)/2];
faelle = {{"B1", 2 &, s3, 2}, {"B2", (# + 1)^2 &, s3, 4}, {"B3", # + 1 &, s3, 2}, {"B4", 2 (# + 1) &, s3, 4},
   {"B5", 4 &, s3, 4}, {"B6", 2 &, s3g, 2}, {"B7", (# + 1)^2 &, s3g, 4}, {"B8", # + 1 &, s3g, 2},
   {"B9", 2 &, s2, 2}, {"B10", 2 # + 1 &, s2, 3}, {"B11", 2 &, mono, 2}, {"B12", # + 1 &, mono, 2},
   {"B13", 2 &, # &, 2}, {"B14", # + 1 &, # &, 2}};
Do[Module[{g = loese[f[[2]], f[[3]], f[[4]]], b}, b = beta[g];
   Print[f[[1]], ": gamma = ", N[g, 10], ", beta = ", N[b, 10], ", im 2-sigma-Fenster: ",
    0.549074 <= b <= 0.549784]], {f, faelle}];
(* Teil C: Dimension der Bigrad-Räume = k+1 je Faser-Ladung; Überlapp-Schluss *)
Print["Moden je Faser-Ladung auf Stufe k (Bigrad (p,q), dim = (p+1)(q+1) - p q): ",
  Table[Table[(p + 1) (k - p + 1) - p (k - p), {p, 0, k}], {k, 1, 6}]];
Print["Überlapp-Schluss 2X/(1-X) = 1: ", Solve[2 X/(1 - X) == 1, X], ", cos(th) = ", 2/3 - 1];
Print["B3 gegen Ghosh-Mitra aus H47 (0,604468): ", N[beta[loese[# + 1 &, s3, 2]], 10]];
