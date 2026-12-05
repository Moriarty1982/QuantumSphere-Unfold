(* k709b (Test H479): exakte Gegenprobe zu k709 in Wolfram Language. Vorab: Vorab_H479.md. Kein Urteil, nur Ergebnisse. *)
(* Wandprodukt wie k494/k495: mul(x,y,gs), Komponentenreihenfolge (1, j, i, k) fuer Muster (+1,-1). *)

conj[x_List] := If[Length[x] == 1, x, With[{h = Length[x]/2}, Join[conj[Take[x, h]], -Drop[x, h]]]];
mul[x_List, y_List, gs_List] := If[Length[x] == 1, x*y,
  With[{h = Length[x]/2, g = Last[gs], rest = Most[gs]},
   With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
    Join[mul[a, c, rest] + g mul[conj[d], b, rest], mul[d, a, rest] + mul[b, conj[c], rest]]]]];
E8[n_, k_] := UnitVector[n, k + 1];
Lmat[u_List, gs_List] := Transpose[Table[mul[u, E8[Length[u], q], gs], {q, 0, Length[u] - 1}]];
Rmat[u_List, gs_List] := Transpose[Table[mul[E8[Length[u], q], u, gs], {q, 0, Length[u] - 1}]];
Gmat[X_List, gs_List] := -Lmat[X, gs]/2 - Rmat[X, gs];

GS = {1, -1};
m[x_, y_] := mul[x, y, GS];
one = E8[4, 0]; j = E8[4, 1]; i = E8[4, 2]; k = m[j, i];
ep = (one + j)/2; em = (one - j)/2;
np = m[m[em, i], ep]; nm = m[m[ep, i], em];
Lu[a_, b_, c_] := Lmat[a i + b j + c k, GS];
(* Koordinaten in der Basis (e+, e-, n+, n-) *)
B4 = Transpose[{ep, em, np, nm}];
co[v_] := LinearSolve[B4, v];

Print["H479 (k709b) exakte Gegenprobe, Wolfram Language"];
Print["\n=== Verifikation ==="];
Print["i^2 = ", m[i, i], ", j^2 = ", m[j, j], ", k^2 = ", m[k, k], ", k = j i = ", k, ", i j = ", m[i, j]];
Print["e+ idempotent: ", m[ep, ep] == ep, ", e- idempotent: ", m[em, em] == em, ", e+ e- = ", m[ep, em]];
Print["n+ = e- i e+ = ", np, " (== (i-k)/2: ", np == (i - k)/2, "), n- = e+ i e- = ", nm, " (== (i+k)/2: ", nm == (i + k)/2, ")"];
Print["u = A n+ + B n-: u^2 = ", Simplify[m[A np + B nm, A np + B nm]], ";  u = a i + b j + c k: u^2 = ", Simplify[m[a i + b j + c k, a i + b j + c k]]];
Gj = Gmat[j, GS];
Print["G_j auf e+, e-, n+, n- (Eigenwert): ", {Simplify[Gj.ep] == -3/2 ep, Simplify[Gj.em] == 3/2 em, Gj.np == -1/2 np, Gj.nm == 1/2 nm}, "  Spektrum G_j: ", Sort[Eigenvalues[Gj]]];
Print["Produkte: n+ e+ == n+ ", m[np, ep] == np, "; e- n+ == n+ ", m[em, np] == np, "; n+ e- == 0 ", m[np, em] == 0 one, "; e+ n+ == 0 ", m[ep, np] == 0 one];

Print["\n=== K1: Kern von L_u, u = A n+ + B n- ==="];
LAB = Lmat[A np + B nm, GS];
Print["Det L_u = ", Factor[Det[LAB]], ";  Rang(L_u) symbolisch (generisch): ", MatrixRank[LAB]];
Print["Kern von L_u fuer A != 0, B = 0 (in Komponenten 1,j,i,k): ", NullSpace[LAB /. {B -> 0, A -> 1}], "  in Koordinaten (e+,e-,n+,n-): ", co /@ NullSpace[LAB /. {B -> 0, A -> 1}]];
Print["Kern von L_u fuer A = 0, B != 0: ", NullSpace[LAB /. {A -> 0, B -> 1}], "  in Koordinaten: ", co /@ NullSpace[LAB /. {A -> 0, B -> 1}]];
Print["span{e-, n+} == Kern(B=0)? ", MatrixRank[Join[NullSpace[LAB /. {B -> 0, A -> 1}], {em, np}]] == 2 && Length[NullSpace[LAB /. {B -> 0, A -> 1}]] == 2,
  ";  span{e+, n-} == Kern(A=0)? ", MatrixRank[Join[NullSpace[LAB /. {A -> 0, B -> 1}], {ep, nm}]] == 2 && Length[NullSpace[LAB /. {A -> 0, B -> 1}]] == 2];
Do[Print["(A,B) = ", ab, ": dim Kern = ", Length[NullSpace[LAB /. {A -> ab[[1]], B -> ab[[2]]}]], ", Kern in (e+,e-,n+,n-): ", co /@ NullSpace[LAB /. {A -> ab[[1]], B -> ab[[2]]}]],
 {ab, {{1, 0}, {0, 1}, {1, 1}, {1, -1}, {2, 1/2}}}];

Print["\n=== K2: u = a i + b j + c k != 0 mit L_u (x + y j) = 0, (x,y) != 0 ==="];
Lugen = Lu[a, b, c];
eqs = Lugen.{x, y, 0, 0};
Print["L_u (x + y j) = ", eqs];
sol2 = Reduce[And @@ Thread[eqs == 0] && x^2 + y^2 > 0 && a^2 + b^2 + c^2 > 0, {a, b, c, x, y}, Reals];
Print["Reduce (reell): ", sol2];
Print["  Schnitt der Loesungsmenge mit dem Nullkegel a^2 = b^2 + c^2:"];
Print["  ", Reduce[And @@ Thread[eqs == 0] && x^2 + y^2 > 0 && a^2 + b^2 + c^2 > 0 && a^2 == b^2 + c^2, {a, b, c, x, y}, Reals]];
Print["Ruhende Strahlen: L_n+ auf span{1,j} Kern: ", NullSpace[Lu[1, 0, -1][[All, {1, 2}]]], ",  L_n- : ", NullSpace[Lu[1, 0, 1][[All, {1, 2}]]]];
Print["  also n+ ~ (a,b,c) = (1,0,-1) annulliert (x,y) ~ (1,-1) = e- (135 Grad), n- ~ (1,0,1) annulliert (1,1) = e+ (45 Grad)"];
Print["Nullkegel: u = a i + b j + c k mit a^2 = b^2 + c^2 (Parametrisierung a = s^2+t^2, b = s^2-t^2, c = 2 s t; Pruefung: ", Simplify[(s^2 + t^2)^2 - (s^2 - t^2)^2 - (2 s t)^2], ")"];
Do[Print["Nullelement (a,b,c) = ", abc, ": u^2 = ", m[abc[[1]] i + abc[[2]] j + abc[[3]] k, abc[[1]] i + abc[[2]] j + abc[[3]] k][[1]], ", Kern(L_u) = ", NullSpace[Lu @@ abc], ", in (e+,e-,n+,n-): ", co /@ NullSpace[Lu @@ abc],
   ", Dimension des Schnitts Kern(L_u) mit span{1,j}: ", Length[NullSpace[(Lu @@ abc)[[All, {1, 2}]]]]],
 {abc, {{1, 0, 1}, {1, 0, -1}, {5, 3, 4}, {5, -3, 4}, {5, 4, 3}, {1, 1, 0}, {1, -1, 0}, {13, 5, 12}, {13, 12, 5}}}];
(* Nullkegel symbolisch: Kern-Dimension *)
Lc = Lu[s^2 + t^2, s^2 - t^2, 2 s t];
Print["Nullkegel symbolisch: Rang L_u (generisch, s,t) = ", MatrixRank[Lc], ", also dim Kern = ", 4 - MatrixRank[Lc]];
Print["Ruhende Vektoren in span{1,j} auf dem Nullkegel: Reduce = ",
  Reduce[And @@ Thread[(Lc.{x, y, 0, 0}) == 0] && x^2 + y^2 > 0 && s^2 + t^2 > 0, {s, t, x, y}, Reals]];

Print["\n=== K3: Woerterbuecher Kern -> Wand ==="];
Print["G_K = {{0,3/2},{-3/2,0}}: Eigensystem = ", Eigensystem[{{0, 3/2}, {-3/2, 0}}], "  (Eigenvektor (1,-I) hat Eigenwert -3I/2: G_K.(1,-I) = ", {{0, 3/2}, {-3/2, 0}}.{1, -I}, ")"];
Print["Konvention: 1 - i e8 = (1,-i) hat G_K-Eigenwert -(3/2) i  <->  G_j e+ = -3/2, also (1 - i e8) -> 2 e+ ist DW; 1 + i e8 -> 2 e- (Eigenwert +(3/2) i <-> +3/2); DW' ist die vertauschte Zuordnung."];
f3[nmD_] := Module[{img = <|"D1" -> j, "D2" -> i, "D3" -> k|>[nmD], w, cone, cf},
  Print["\n--- ", nmD, ": 1 -> 1, e8 -> ", Which[nmD == "D1", "j", nmD == "D2", "i", True, "k"]];
  Do[cf = co[(one + sg img)/Sqrt[2]];
   Print["  D(v", If[sg == 1, "+", "-"], ") = ", Simplify[(one + sg img)/Sqrt[2]], " in (e+,e-,n+,n-) = ", Simplify[cf],
    "; Seitengewichte e+ : e- (Nenner 0 -> unbestimmt) = ", If[cf[[1]]^2 + cf[[2]]^2 == 0, "unbestimmt", {cf[[1]]^2/(cf[[1]]^2 + cf[[2]]^2), cf[[2]]^2/(cf[[1]]^2 + cf[[2]]^2)}]], {sg, {1, -1}}];
  w = x one + y img;
  Print["  L_u D(x + y e8) = ", Simplify[Lu[a, b, cc].w]];
  cone = Reduce[And @@ Thread[(Lu[a, b, cc].w) == 0] && x^2 + y^2 > 0 && a^2 + b^2 + cc^2 > 0 && a^2 == b^2 + cc^2, {a, b, cc, x, y}, Reals];
  Print["  ruhende (x,y) bei reellem Null-Erzeuger u (a,b,cc = i,j,k-Koeffizienten), Reduce: ", cone]];
Scan[f3, {"D1", "D2", "D3"}];

(* DW: w = p e+ + q e- mit p = x + I y, q = x - I y (x,y reell); u komplexer Nullerzeuger (a,b,c komplex) *)
Print["\n--- DW (komplex-linear): D(x + y e8) = x + I y j = (x + I y) e+ + (x - I y) e-"];
Print["  DW(1 - I e8) = ", "1 - I (I j) = 1 + j = 2 e+: ", Expand[one - I (I j)] == 2 ep, ";  1 + I (I j) = 1 - j = 2 e-: ", Expand[one + I (I j)] == 2 em];
Print["  Seitengewichte: |x + I y|^2 : |x - I y|^2 = ", ComplexExpand[Abs[x + I y]^2] // Simplify, " : ", ComplexExpand[Abs[x - I y]^2] // Simplify, " (x,y reell) => stets 1/2 : 1/2"];
Print["  D(v+) = (1 + I j)/Sqrt[2] = (1+I)/Sqrt[2] e+ + (1-I)/Sqrt[2] e-;  Betraege 1/Sqrt[2]... Gewichte: ", {Abs[(1 + I)/Sqrt[2]]^2/2, Abs[(1 - I)/Sqrt[2]]^2/2}];
(* Komplexe Loesungen: Unbekannte p, q komplex unabhaengig *)
wc = p ep + q em;
Lcx = Lu[a, b, c];
Print["  L_u (p e+ + q e-) = ", Simplify[Lcx.wc]];
solC = Reduce[And @@ Thread[(Lcx.wc) == 0] && (p != 0 || q != 0) && (a != 0 || b != 0 || c != 0) && a^2 == b^2 + c^2, {a, b, c, p, q}, Complexes];
Print["  Reduce ueber Complexes (p,q unabhaengig komplex, u komplexer Nullerzeuger): ", solC];
Print["  => ruhend sind nur p = 0 oder q = 0 (also nur e- bzw. e+ selbst); fuer reelle kappa ist (p,q) = (e^{I kappa}, e^{-I kappa}) beide != 0, also keiner."];
Print["  Kontrolle: p = e^{I ka}, q = e^{-I ka}: Reduce nach u: ", Quiet[Reduce[And @@ Thread[(Lcx.(Exp[I ka] ep + Exp[-I ka] em)) == 0] && (a != 0 || b != 0 || c != 0) && a^2 == b^2 + c^2, {a, b, c}, Complexes]]];
Print["  Fuer beliebige komplexe u: L_u (p e+ + q e-) = 0 mit pq != 0 ?: ", Reduce[And @@ Thread[(Lcx.wc) == 0] && p != 0 && q != 0 && (a != 0 || b != 0 || c != 0), {a, b, c}, Complexes]];
Print["  (Eigenvektoren e+ bzw. e- ruhen unter n- bzw. n+: ", {m[np, em] == 0 one, m[nm, ep] == 0 one}, ")"];

Print["\n=== K4: drei Waende, aeusserer Spiegel X = e4, Muster (g1,g2,+1) ==="];
X8 = E8[8, 4]; e08 = E8[8, 0];
f4[g12_] := (
 gs = {g12[[1]], g12[[2]], 1};
 mm[x_, y_] := mul[x, y, gs];
 Ep = (e08 + X8)/2; Em = (e08 - X8)/2;
 Gx = Gmat[X8, gs];
 Print["\nMuster ", gs, ": X^2 = ", mm[X8, X8], ", Spektrum G_X = ", Sort[Eigenvalues[Gx]], ", e+ idempotent ", mm[Ep, Ep] == Ep];
 Do[
  V = NullSpace[Gx - lam IdentityMatrix[8]];
  tvec = Table[Unique["t"], {Length[V]}];
  vv = tvec.V;
  Print["  Eigenraum G_X = ", lam, ": Dimension ", Length[V], ", Basis (Positionen 0..7): ", V];
  Print["    v e+ (Basis): ", (mm[#, Ep] & /@ V), ";  v e- (Basis): ", (mm[#, Em] & /@ V)];
  Print["    allgemeines v = t.Basis:  v e+ = ", Simplify[mm[vv, Ep]], ";  v e- = ", Simplify[mm[vv, Em]], ";  v^2 = ", Simplify[mm[vv, vv]]];
  Print["    Linksmultiplikation e+ v = ", Simplify[mm[Ep, vv]], ";  e- v = ", Simplify[mm[Em, vv]]],
  {lam, {-1/2, 1/2}}];
 Do[
  S = If[sd == "-", Em, Ep];
  M = Transpose[Table[mm[E8[8, q], S], {q, 1, 7}]]; (* u ohne 1-Anteil: Spalten e_q S *)
  Nn = NullSpace[M];
  Nfull = Map[Prepend[#, 0] &, Nn];
  M8 = Transpose[Table[mm[E8[8, q], S], {q, 0, 7}]];
  Print["  {u ohne 1-Anteil : L_u e", sd, " = 0}: Dimension ", Length[Nn], " (mit 1-Anteil: ", Length[NullSpace[M8]], "); Basis: ", Nfull];
  Do[
   V = NullSpace[Gx - lam IdentityMatrix[8]];
   Print["     == Eigenraum G_X = ", lam, " ? ", Length[V] == Length[Nfull] && MatrixRank[Join[Nfull, V]] == Length[V]],
   {lam, {-1/2, 1/2}}];
  tt = Table[Unique["r"], {Length[Nfull]}];
  uu = tt.Nfull;
  Print["     u^2 fuer allgemeines u im Raum: ", Simplify[mm[uu, uu]]],
  {sd, {"-", "+"}}]);
Scan[f4, Tuples[{1, -1}, 2]];

Print["\n=== K5 ==="];
Print["K(kappa) - 2/3 = (Tan[kappa]^2 - 1)/6 bei kappa = Pi/4: ", Simplify[(Tan[Pi/4]^2 - 1)/6], ";  K = ", 2/3 + (Tan[Pi/4]^2 - 1)/6];
Print["1/2 Log[3] = ", N[Log[3]/2, 15], ";  ArcTanh[1/2] = ", N[ArcTanh[1/2], 15], ";  gleich exakt: ", Simplify[ArcTanh[1/2] == Log[3]/2]];
