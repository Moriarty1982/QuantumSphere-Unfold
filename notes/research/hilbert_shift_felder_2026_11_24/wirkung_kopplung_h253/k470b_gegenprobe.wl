(* k470b (Gegenprobe H253): Gradient der Kommutator-Kopplung, Projektion auf G und G_anti, Winkel a_W; Massenfit entlang X(a_W).
   Eigener Aufbau, unabhaengig von k463/k466. Aufruf: wolframscript -file k470b_gegenprobe.wl > k470b_out.txt *)
x = 0.0395773407`30; de = Pi/12 - x + 2 Pi/3;
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm[r_, d_] := IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
l = N[Table[1 + Sqrt[2] Cos[Pi/6 - x + 2 Pi k/3], {k, 0, 2}], 30]; l = SortBy[l, Abs];
c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8];
Nn = {{1, b, c}, {b, 1, -b}, {c, -b, 1}};
E2[i_, j_] := Normal[SparseArray[{{i, j} -> 1}, {3, 3}]];
K2 = I (-E2[1, 2] + E2[2, 1] + E2[2, 3] - E2[3, 2])/Sqrt[2]; Kp = I (E2[1, 2] - E2[2, 1] + E2[2, 3] - E2[3, 2])/Sqrt[2]; K1 = I (E2[1, 3] - E2[3, 1]);
nrm[A_] := Sqrt[Re[Tr[ConjugateTranspose[A].A]]]; ip[A_, B_] := Re[Tr[ConjugateTranspose[A].B]];
e1 = K2/nrm[K2]; e2 = (1/Sqrt[3]) Kp/nrm[Kp] - Sqrt[2/3] K1/nrm[K1];
Print["Basis: <e1,e2> = ", Chop[N[ip[e1, e2]]], ", |e2| = ", N[nrm[e2]]];
(* Ladungsbasis: Eigenvektoren von T *)
{ev, vv} = Eigensystem[N[T, 30]]; U = Transpose[Normalize /@ vv];
projG[A_] := Module[{M = ConjugateTranspose[U].A.U}, U.(M - DiagonalMatrix[Diagonal[M]]).ConjugateTranspose[U]];
Print["Kontrolle: e1, e2 in G: ", N[{nrm[e1 - projG[e1]], nrm[e2 - projG[e2]]}, 3]];
comm[A_, B_] := A.B - B.A;
A0 = N[Cm[1, de], 30];
g1 = 2 comm[Nn, comm[Nn, A0]];
N2 = Nn.Nn; Y = comm[N2, comm[A0.A0, N2]]; g2 = -2 (A0.Y + Y.A0);
Do[
  {nm, g} = gg; D0 = -g; DG = projG[D0]; Da = ip[e1, D0] e1 + ip[e2, D0] e2;
  fout = 1 - nrm[DG]^2/nrm[D0]^2; fanti = nrm[Da]^2/nrm[DG]^2;
  aW = ArcTan[ip[e1, D0], ip[e2, D0]]/Degree;
  Print[nm, ": |D| = ", N[nrm[D0], 8], ", Anteil ausserhalb G = ", N[fout, 6], ", f_anti = ", N[fanti, 6], ", a_W = ", N[aW, 8], " Grad"];
  , {gg, {{"W1", g1}, {"W2", g2}}}];
(* Teil 2 (Maschinengenauigkeit; die 30-stellige Fassung lief in das 60-s-Zeitlimit): Massenfit entlang X(a_W) fuer W1 *)
x = 0.0395773407; de = Pi/12 - x + 2 Pi/3;
l = SortBy[N[Table[1 + Sqrt[2] Cos[Pi/6 - x + 2 Pi k/3], {k, 0, 2}]], Abs];
c = l[[1]] - 1; b = Sqrt[((l[[2]] - l[[3]])^2 - c^2)/8]; Nn = {{1, b, c}, {b, 1, -b}, {c, -b, 1}};
e1 = N[K2/nrm[K2]]; e2 = N[(1/Sqrt[3]) Kp/nrm[Kp] - Sqrt[2/3] K1/nrm[K1]];
A0 = N[Cm[1, de]]; D0 = -2 comm[Nn, comm[Nn, A0]];
aW1 = ArcTan[ip[e1, D0], ip[e2, D0]]; Xw = Cos[aW1] e1 + Sin[aW1] e2;
sq = Sqrt[{0.51099895, 105.6583755, 1776.93}]; tgt = sq/sq[[3]];
f[k_?NumericQ, r_?NumericQ, d_?NumericQ] := Module[{s = Sort[Abs[Eigenvalues[N[Cm[r, d] + k Xw]]]]}, ({s[[1]]/s[[3]], s[[2]]/s[[3]]} - tgt[[;; 2]])/tgt[[;; 2]]];
st = {1., N[de]}; res = {};
Do[sol = Quiet[FindRoot[f[k, r, d], {{r, st[[1]]}, {d, st[[2]]}}]]; st = {r, d} /. sol;
  AppendTo[res, {k, st[[1]], st[[2]]/Degree, nrm[comm[N[Cm @@ st] + k Xw, Nn]]^2}], {k, 0, 0.26, 0.02}];
Print[NumberForm[TableForm[res], 7]];
Print["V monoton fallend: ", And @@ Thread[Differences[res[[All, 4]]] < 0]];
