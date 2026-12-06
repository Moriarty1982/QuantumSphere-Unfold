(* k733b (Test H502): unabhaengige Wolfram-Gegenprobe zu K1 (induzierte Abbildung J_K) und K2 (Dimensionstabelle fuer A = K und A = (g_s,K)).
   Unabhaengig implementiert: der aequivariante Raum (Z01) wird wie in k732b als Nullraum bestimmt (Zahlenmatrizen gt, gs aus k732); keine Linien aus Python.
   J_K wird hier aus o_k(d) = Cos[d + 2 Pi k/3] direkt gebildet (Pseudoinverse), nicht aus dem Python-Skript.
   HINWEIS: Ausgabe von Hand nach k733b_out.txt uebertragen (Wolfram-Evaluator, ein Aufruf). *)
T = {{0,0,1},{-1,0,0},{0,-1,0}};
gt = {{0,0,-1},{1,0,0},{0,1,0}}; gs = {{1,0,0},{0,0,-1},{0,-1,0}};
Sc = Transpose[Table[UnitVector[3, Mod[k+1,3]+1], {k,0,2}]]; Rr = Transpose[Table[UnitVector[3, Mod[-k,3]+1], {k,0,2}]];
Dsp = {{1,1},{-1,1},{0,-2}}; pinv = Inverse[Transpose[Dsp].Dsp].Transpose[Dsp];
Sd = pinv.Sc.Dsp; Rd = pinv.Rr.Dsp;
gm = {{{0,1,0},{1,0,0},{0,0,0}},{{0,-I,0},{I,0,0},{0,0,0}},{{1,0,0},{0,-1,0},{0,0,0}},{{0,0,1},{0,0,0},{1,0,0}},{{0,0,-I},{0,0,0},{I,0,0}},{{0,0,0},{0,0,1},{0,1,0}},{{0,0,0},{0,0,-I},{0,I,0}},{{1,0,0},{0,1,0},{0,0,-2}}/Sqrt[3]};
x = Array[xx, {2,8}]; A[k_] := Sum[x[[k,j]] gm[[j]], {j,8}];
Lw[w_] := w[[1]] A[1] + w[[2]] A[2];
eqs = Flatten[Join[
  Table[Lw[Sd.UnitVector[2,j]] - gt.Lw[UnitVector[2,j]].Transpose[gt], {j,2}],
  Table[Lw[Rd.UnitVector[2,j]] - gs.Conjugate[Lw[UnitVector[2,j]]].Transpose[gs], {j,2}]]];
eqs = DeleteCases[Flatten[{ComplexExpand[Re[eqs]], ComplexExpand[Im[eqs]]}], 0];
circ = {T + Transpose[T], I (T - Transpose[T])};
eqs = Join[eqs, Flatten[Table[{ComplexExpand[Re[Tr[ConjugateTranspose[c].A[k]]]], ComplexExpand[Im[Tr[ConjugateTranspose[c].A[k]]]]}, {c,circ},{k,2}]]];
vars = Flatten[x];
M = Normal[CoefficientArrays[eqs, vars]][[2]];
ns = NullSpace[M];
Print["Dimension des aequivarianten Raums (Z01) = ", Length[ns]];
cc = {c1,c2,c3};
Lg[k_] := Simplify[A[k] /. Thread[vars -> cc.ns]];

(* K1: J_K aus o_k(d) *)
Bk = Table[{Cos[2 Pi k/3], -Sin[2 Pi k/3]}, {k,0,2}];
Bp = Inverse[Transpose[Bk].Bk].Transpose[Bk];
Msub[a_] := {{Cos[a], Sin[a]}, {Sin[a], -Cos[a]}};
Mfld[a_] := {{Cos[a], Sin[a]}, {-Sin[a], Cos[a]}};
okk[d_] := Table[Cos[d + 2 Pi k/3], {k,0,2}];
onew[d_, a_, kind_] := Table[If[kind == "s", Cos[-d + a + 2 Pi k/3], Cos[-(d + 2 Pi k/3) + a]], {k,0,2}];
Won = DiagonalMatrix[{1/Sqrt[2], 1/Sqrt[6]}];
vars2 = {{"V1s", -Pi/2, "s"}, {"V1f", -Pi/2, "f"}, {"V2s", -Pi/4, "s"}, {"V2f", -Pi/4, "f"}, {"V4s", 0, "s"}, {"V4f", 0, "f"}};
JWs = {};
Do[
  Module[{nm = v[[1]], a = v[[2]], kind = v[[3]], M2, J3, Jw, Ju, rest},
   M2 = If[kind == "s", Msub[a], Mfld[a]];
   J3 = Simplify[Bk.M2.Bp];
   rest = Simplify[TrigExpand[onew[d, a, kind] - J3.okk[d]]];
   Jw = Simplify[pinv.J3.Dsp]; Ju = Simplify[Inverse[Won].Jw.Won];
   AppendTo[JWs, {nm, Jw}];
   Print["K1 ", nm, ": Rest o'(d) - J3.o(d) = ", rest, "; J_K (u-Koordinaten) = ", Ju, "; det = ", Simplify[Det[Ju]], "; Eigenwerte = ", Simplify[Eigenvalues[Ju]], "; Ordnung = ", Catch[Do[If[Simplify[MatrixPower[Ju, n] - IdentityMatrix[2]] === {{0,0},{0,0}}, Throw[n]], {n, 1, 24}]]]],
  {v, vars2}];
Rot90u = {{0,-1},{1,0}};
JWs = Join[JWs, {{"+1", IdentityMatrix[2]}, {"-1", -IdentityMatrix[2]}, {"R", Rd}, {"Rot+90", Won.Rot90u.Inverse[Won]}, {"Rot-90", Won.Transpose[Rot90u].Inverse[Won]}, {"S", Sd}, {"RS", Rd.Sd}, {"J*=-RS2", -Rd.Sd.Sd}}];
(* Versatz: Delta o(-phi) = -R_j Delta o(phi), R_j = R S S (3x3: Rr.Sc.Sc) *)
Do2[ph_] := okk[Pi/6 - ph] - okk[Pi/6];
Print["Versatz: Delta o(-phi) + Rr.Sc.Sc.Delta o(phi) = ", Simplify[(Do2[-ph] + Rr.Sc.Sc.Do2[ph]) /. {}], " (symbolisch in ph)"];

(* K2: Dimension fuer A = K und A = (g_s,K) *)
dimK[g_, kfl_, Jw_] := Module[{e},
  e = Flatten[Table[ (If[kfl, g.ComplexExpand[Conjugate[Lg[j]]].Transpose[g], g.Lg[j].Transpose[g]]) - (Jw[[1,j]] Lg[1] + Jw[[2,j]] Lg[2]), {j,2}]];
  e = DeleteCases[Flatten[{ComplexExpand[Re[e]], ComplexExpand[Im[e]]}], 0];
  If[e === {}, 3, 3 - MatrixRank[Normal[CoefficientArrays[e, cc]][[2]]]]];
Print["K2 Dimensionen (Spalten: ", JWs[[All,1]], ")"];
Print["  A = K          : ", Table[dimK[IdentityMatrix[3], True, j[[2]]], {j, JWs}]];
Print["  A = (g_s,K)    : ", Table[dimK[gs, True, j[[2]]], {j, JWs}]];
Print["  A = (g_s, ohne K) (linear, Vergleich): ", Table[dimK[gs, False, j[[2]]], {j, JWs}]];
