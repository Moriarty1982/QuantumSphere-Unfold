(* k474b (Gegenprobe H257): Restsymmetrie sigma = (0<->2) o K, Wirkung auf G_anti, Wurzel-Verhalten von b, Skalierung von i[A,B], Spektrum-Blindheit.
   Eigener Aufbau ohne Python-Maschinerie. Aufruf: wolframscript -file k474b_gegenprobe.wl > k474b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
o[d_, k_] := Cos[d + 2 Pi k/3];
(* N^ wie k370: Eigenwerte l_k = 1 + Sqrt2 o_k, nach Betrag sortiert; bei delta = pi/6 - x: |l| = (1 - Sqrt2 o1... ) *)
Nh[d_, sb_] := Module[{c = Sqrt[2] o[d, 1], b2 = -o[d, 0] o[d, 2]}, {{1, sb Sqrt[b2], c}, {sb Sqrt[b2], 1, -sb Sqrt[b2]}, {c, -sb Sqrt[b2], 1}}];
Print["Kontrolle N^ = k370-Form: Eigenwerte bei x = 1/100 ", Sort[N[Eigenvalues[Nh[Pi/6 - 1/100, 1]], 12]], " vs 1 + Sqrt2 o_k: ", Sort[N[Table[1 + Sqrt[2] o[Pi/6 - 1/100, k], {k, 0, 2}], 12]]];
Print["b^2(x) = ", FullSimplify[-o[Pi/6 - x, 0] o[Pi/6 - x, 2]], ";  bei x = 0: ", -o[Pi/6, 0] o[Pi/6, 2], ";  Reihe: ", Series[-o[Pi/6 - x, 0] o[Pi/6 - x, 2], {x, 0, 2}] // Normal];
g = {{0, 0, 1}, {0, 1, 0}, {1, 0, 0}};
sig[M_] := g.Conjugate[M].Transpose[g];
Print["sigma C(r, d) - C(r, d) (r, d reell): ", Simplify[ComplexExpand[sig[Cm[r, d]] - Cm[r, d]]] // Flatten // Union];
Print["sigma N^(d, sb) - N^(d, -sb) (Wurzel reell, x klein): ", Simplify[sig[Nh[Pi/6 - x, sb]] - Nh[Pi/6 - x, -sb], 0 < x < 1/10 && Element[sb, Reals]] // Flatten // Union];
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[a_, b_] := I (E2[a, b] - E2[b, a]);
ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
Print["sigma auf G_anti: sigma e1 + e1 = ", Max[Abs[sig[e1] + e1]], ", sigma e2 - e2 = ", Max[Abs[sig[e2] - e2]], ", sigma U - U = ", Max[Abs[sig[um] - um]]];
Print["F3-Lage -30 Grad unter sigma: ", ArcTan @@ ({ip[e1, #], ip[e2, #]} &[sig[Cos[-Pi/6] e1 + Sin[-Pi/6] e2]])/Degree, " Grad"];
(* i[A,B] am Baum minus Wert, Reihe in t = Sqrt[x] *)
rr = 99999670/100000000; dT = Pi/12 + 2 Pi/3;
pr[P_] := Module[{R = P - ip[um, P]/ip[um, um] um}, {ip[e1, R], ip[e2, R]}];
Kab[x_, sb_] := I (Cm[rr, dT - x].Nh[Pi/6 - x, sb] - Nh[Pi/6 - x, sb].Cm[rr, dT - x]);
ser = Series[pr[Kab[t^2, sb]] - pr[Kab[0, sb]], {t, 0, 2}] // Normal // Simplify;
Print["i[A,B] minus Baum, Reihe in t = sqrt(x): e1 = ", N[Collect[ser[[1]], t], 6], ";  e2 = ", N[Collect[ser[[2]], t], 6]];
Print["i[A,B] bei x = 0 (e1, e2): ", N[pr[Kab[0, 1]], 8]];
(* Spektrum-Blindheit: G_anti liegt im Tangentialraum der unitaeren Bahn von C: P = i[H, C] loesbar *)
C0 = N[Cm[rr, dT - 0.0395773407`30], 25];
herm = Join[Table[E2[k, k], {k, 0, 2}], Flatten[Table[E2[k, l] + E2[l, k], {k, 0, 2}, {l, k + 1, 2}], 1], Flatten[Table[I (E2[k, l] - E2[l, k]), {k, 0, 2}, {l, k + 1, 2}], 1]];
tang = Table[Flatten[{Re[#], Im[#]}] &[I (H.C0 - C0.H)], {H, herm}];
Print["Rang Tangentialraum der Bahn von C: ", MatrixRank[tang, Tolerance -> 10^-15], "; Rang mit e1, e2 dazu: ",
  MatrixRank[Join[tang, {Flatten[{Re[e1], Im[e1]}], Flatten[{Re[e2], Im[e2]}]}], Tolerance -> 10^-15], " (gleich => G_anti in der Bahn, Massen fest)"];
Print["Ende k474b."];
