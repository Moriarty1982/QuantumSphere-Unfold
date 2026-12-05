(* k710b (Test H480): unabhaengige Gegenprobe in Wolfram Language zu k710. Vorab: Vorab_H480.md. Kein Urteil, nur Ergebnisse.
   Die Datei besteht aus vier getrennt ausgefuehrten Stuecken (das WolframLanguageEvaluator-Kernel ist zustandslos; jedes Stueck enthaelt die noetigen Definitionen
   selbst, Cayley-Dickson in Wolfram neu implementiert). Stueck 1: K1, K2a, K2b, K5; Stueck 2: K2c; Stueck 3: K3b; Stueck 4: K4.
   K3a (symbolischer Pullback) und K3c (Modenraeume) sind NICHT in der Gegenprobe (nicht verlangt). *)

(* ===== Stueck 1: K1, K2a (49 Paare), K2b, K5 ===== *)
Print["H480 (k710b) Gegenprobe Wolfram Language -- Stueck 1: K1, K2a, K2b, K5"];
Print["\n=== K1 (exakt) ==="];
Clear[k, w, s, wp];
a1 = k + w; a2 = -(k + 2 - w);
img1 = -a1 - s; img2 = -a2 - s;
wpSol = First[wp /. Solve[img2 == k + wp, wp]];
Print["Bild-Paar: ", Expand[img1], " und ", Expand[img2], "; w' = ", wpSol,
  "; Rest aeusserer Exponent: ", Simplify[img1 + (k + 2 - wpSol)]];
Print["Flaeche^2 vorher: ", Expand[(k + 1)^2 - (1 - w)^2], "; nachher: ", Expand[(k + 1)^2 - (1 - wpSol)^2],
  "; Versatz-Differenz (1-w')^2-(1-w)^2 = ", Expand[(1 - wpSol)^2 - (1 - w)^2]];
Print["Casimir(w=0)->glatt (w'=1): s = ", s /. Solve[wpSol == 1 /. w -> 0, s], "; Casimir(w=2)->glatt: s = ", s /. Solve[wpSol == 1 /. w -> 2, s],
  "; glatt(w=1)->Casimir ((1-w')^2=1): s = ", s /. Solve[((1 - wpSol)^2 == 1) /. w -> 1, s]];
Print["Tabelle s | w | w' | (1-w)^2 -> (1-w')^2 | Casimir->glatt"];
Do[Module[{wpv = wpSol /. {s -> sv, w -> wv}, a, b},
   a = (1 - wv)^2; b = (1 - wpv)^2;
   Print["s=", sv, " w=", wv, " w'=", wpv, " ", a, " -> ", b, " ", If[a == 1 && b == 0, "JA", "nein"]]],
  {sv, {0, 2, 3, 1, -1}}, {wv, {0, 1, 3/2, 2}}];

Print["\n=== K2a: 49 Paare (FindRoot, WorkingPrecision 40, 400 Terme) ==="];
fun = <|"L0" -> (#1 &), "L1/2" -> (#1 + 1/2 &), "L1" -> (#1 + 1 &), "L3/2" -> (#1 + 3/2 &), "L2" -> (#1 + 2 &),
   "G0" -> (Sqrt[#1 (#1 + 2)] &), "G3/2" -> (Sqrt[(#1 + 1/2) (#1 + 3/2)] &)|>;
nm = Keys[fun];
betaOf[fM_, aT_] := Module[{xx, sol, gam},
   sol = x /. FindRoot[2 Sum[x^(fM[kk]/aT), {kk, 1, 400}] == 1, {x, 0.3, 0.01, 0.9}, WorkingPrecision -> 40, MaxIterations -> 200];
   gam = -Log[2, sol];
   {sol, gam, If[gam >= 1, Sqrt[(gam - 1)/(gam + 1)], None]}];
window = {549074/1000000, 549784/1000000};
res = {}; hits = {};
Do[Module[{r = betaOf[fun[a], fun[b][1]], inW},
   inW = r[[3]] =!= None && window[[1]] <= r[[3]] <= window[[2]];
   If[inW, AppendTo[hits, {a, b}]];
   AppendTo[res, {a, b, r}];
   Print[a, " ", b, " x=", NumberForm[N[r[[1]], 12], 12], " gamma=", NumberForm[N[r[[2]], 10], 10], " beta=", If[r[[3]] === None, "gamma<1 kein beta", NumberForm[N[r[[3]], 10], 10]], " Fenster: ", If[inW, "ja", "nein"]]],
  {a, nm}, {b, nm}];
Print["Anzahl Paare im Fenster: ", Length[hits], "; Paare: ", hits];
Print["Anzahl gamma<1: ", Count[res, {_, _, {_, _, None}}]];

Print["\n=== K2b: sechs Zuordnungen (+ Kontrolle w=1) ==="];
Do[Module[{r1, r2},
   r1 = betaOf[(#1 + wv &), 3 - wv]; r2 = betaOf[(#1 + 2 - wv &), 1 + wv];
   Print["w=", wv, " M innen/T aussen: f_T(1)=", 3 - wv, " gamma=", NumberForm[N[r1[[2]], 10], 10], " beta=", If[r1[[3]] === None, "gamma<1 kein beta", NumberForm[N[r1[[3]], 10], 10]]];
   Print["w=", wv, " M aussen/T innen: f_T(1)=", 1 + wv, " gamma=", NumberForm[N[r2[[2]], 10], 10], " beta=", If[r2[[3]] === None, "gamma<1 kein beta", NumberForm[N[r2[[3]], 10], 10]]]],
  {wv, {0, 1, 3/2, 2}}];

Print["\n=== K5 ==="];
r = betaOf[fun["G0"], fun["G0"][1]];
Print["(G0,G0): beta=", NumberForm[N[r[[3]], 12], 12], " |Delta zu 0.5494056| = ", ScientificForm[N[Abs[r[[3]] - 5494056/10000000], 5]]];
r = betaOf[fun["L1"], fun["L1"][1]];
Print["(L1,L1): beta=", NumberForm[N[r[[3]], 12], 12], " 1/Sqrt[3]=", NumberForm[N[1/Sqrt[3], 12], 12], " |Delta|=", ScientificForm[N[Abs[r[[3]] - 1/Sqrt[3]], 5]]];

(* ===== Stueck 2: K2c (Nullstellen w*) ===== *)
Print["H480 (k710b) Stueck 2: K2c"];
betaW[fM_, aT_, wv_?NumericQ, wpr_: 30] := Module[{sol, gam},
   sol = x /. FindRoot[2 Sum[x^(fM[kk, wv]/aT), {kk, 1, 400}] == 1, {x, 0.3, 0.01, 0.9}, WorkingPrecision -> wpr, MaxIterations -> 200];
   gam = -Log[2, sol];
   If[gam >= 1, Sqrt[(gam - 1)/(gam + 1)], Indeterminate]];
fA[kk_, wv_] := kk + wv;      (* M innen, T aussen: f_T(1) = 3 - w *)
fB[kk_, wv_] := kk + 2 - wv;  (* M aussen, T innen: f_T(1) = 1 + w *)
bA[wv_?NumericQ] := betaW[fA, 3 - wv, wv];
bB[wv_?NumericQ] := betaW[fB, 1 + wv, wv];
cen = (549074/1000000 + 549784/1000000)/2;
Print["Fenstermitte = ", N[cen, 10]];
Print["Grobraster w=0..2 Schritt 0.1 (WorkingPrecision 30): beta_A, beta_B"];
Do[Print["w=", NumberForm[N[wv, 3], 3], " beta_A=", NumberForm[bA[wv], 8], " beta_B=", NumberForm[bB[wv], 8]], {wv, 0, 2, 1/10}];
Do[Module[{ws, name, bf},
   {name, bf, ws} = c;
   Do[Module[{wl, wm, wu},
     wl = w /. FindRoot[bf[w] == lvl[[2]], {w, w0, w0 + 0.001}, WorkingPrecision -> 30, AccuracyGoal -> 15, MaxIterations -> 100];
     Print[name, " beta = ", lvl[[1]], " bei w* = ", NumberForm[wl, 15], "; beta(w*) = ", NumberForm[bf[wl], 15],
       "; Abstand zu w=0: ", NumberForm[Abs[wl], 8], ", w=1: ", NumberForm[Abs[wl - 1], 8], ", w=3/2: ", NumberForm[Abs[wl - 3/2], 8], ", w=2: ", NumberForm[Abs[wl - 2], 8]]],
    {lvl, {{"untere Grenze 0.549074", 549074/1000000}, {"Mitte", cen}, {"obere Grenze 0.549784", 549784/1000000}}}, {w0, ws}]],
  {c, {{"Kurve A (M innen/T aussen)", bA, {1.0836}}, {"Kurve B (M aussen/T innen)", bB, {0.9164}}}}];
Print["Vorzeichenwechsel von beta - Mitte auf dem Raster Schritt 0.02 (WorkingPrecision 30):"];
Do[Module[{nm = p[[1]], bf = p[[2]], vals, sc},
   vals = Table[{wv, N[bf[wv], 12] - cen}, {wv, 0, 2, 1/50}];
   sc = Select[Partition[vals, 2, 1], (NumericQ[#[[1, 2]]] && NumericQ[#[[2, 2]]] && #[[1, 2]] #[[2, 2]] < 0) &];
   Print[nm, ": Wechsel zwischen w-Paaren: ", N[sc[[All, All, 1]], 4], "; Indeterminate (gamma<1) an ", Count[vals, {_, Indeterminate}], " von ", Length[vals], " Punkten"]],
  {p, {{"A", bA}, {"B", bB}}}];

(* ===== Stueck 3: K3b (Cayley-Dickson neu in Wolfram), n = 4, 8, 16 ===== *)
Print["H480 (k710b) Stueck 3: K3b"];
cj[x_List] := If[Length[x] == 1, x, Prepend[-Rest[x], First[x]]];
mu[x_List, y_List, gs_List] := If[Length[x] == 1, x y,
   With[{h = Length[x]/2, g = Last[gs], in = Most[gs]},
    With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
     Join[mu[a, c, in] + g mu[cj[d], b, in], mu[d, a, in] + mu[b, cj[c], in]]]]];
Do[Module[{gs = ConstantArray[-1, Log2[n]], E, e, L, R, G, C, JB, kap, ki, di, blk, X, Xi, Gc, kLk},
   E = IdentityMatrix[n]; e = E[[n/2 + 1]];
   L = Transpose[Table[mu[e, E[[j]], gs], {j, n}]];
   R = Transpose[Table[mu[E[[j]], e, gs], {j, n}]];
   G = -L/2 - R; C = DiagonalMatrix[Join[ConstantArray[1, n/2], ConstantArray[-1, n/2]]]; JB = L . C;
   kap = DiagonalMatrix[Join[{1}, ConstantArray[-1, n - 1]]];
   ki = {1, n/2 + 1}; di = Complement[Range[n], ki];
   blk[M_, a_, b_] := M[[a, b]];
   Print["\nn = ", n, ": e^2 = ", mu[e, e, gs][[1]], "; G antisymmetrisch: ", G == -Transpose[G], "; Kern-Richtungs-Block von G (Frobenius-Norm): ", Norm[blk[G, ki, di], "Frobenius"], " / ", Norm[blk[G, di, ki], "Frobenius"]];
   Print["G Kernblock = ", blk[G, ki, ki], "; Spektrum G (Imag): ", Sort[Im[Eigenvalues[G]]]];
   Do[Module[{nmx = xx[[1]]},
     X = xx[[2]]; Xi = Inverse[X]; Gc = X . G . Xi;
     Print[nmx, ": X G X^-1 == -G (ganz): ", Gc == -G, "; == +G (ganz): ", Gc == G, 
       " | Kern: -G ", blk[Gc, ki, ki] == -blk[G, ki, ki], ", +G ", blk[Gc, ki, ki] == blk[G, ki, ki],
       " | Richtungen: -G ", blk[Gc, di, di] == -blk[G, di, di], ", +G ", blk[Gc, di, di] == blk[G, di, di],
       " | Kern-Richt/Richt-Kern-Bloecke alle 0 (G und X G X^-1): ", Max[Abs[Join[Flatten[blk[G, ki, di]], Flatten[blk[G, di, ki]], Flatten[blk[Gc, ki, di]], Flatten[blk[Gc, di, ki]]]]] == 0]],
    {xx, {{"kappa", kap}, {"C", C}, {"J_B", JB}}}];
   kLk = kap . L . Inverse[kap];
   Print["kappa L(e) kappa^-1 == -R(e): ", kLk == -R, "; == +R(e): ", kLk == R, "; == -L(e): ", kLk == -L, "; == +L(e): ", kLk == L,
     "; kappa R(e) kappa^-1 == -L(e): ", kap . R . Inverse[kap] == -L];
   Print["J_B^2 = -1: ", JB . JB == -IdentityMatrix[n], "; J_B orthogonal: ", JB . Transpose[JB] == IdentityMatrix[n]]],
  {n, {4, 8, 16}}];

(* ===== Stueck 4: K4 exakt (Wand-Algebra (+1,-1)) ===== *)
Print["H480 (k710b) Stueck 4: K4"];
cj[x_List] := If[Length[x] == 1, x, Prepend[-Rest[x], First[x]]];
mu[x_List, y_List, gs_List] := If[Length[x] == 1, x y,
   With[{h = Length[x]/2, g = Last[gs], in = Most[gs]},
    With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
     Join[mu[a, c, in] + g mu[cj[d], b, in], mu[d, a, in] + mu[b, cj[c], in]]]]];
GS = {1, -1}; m[x_, y_] := mu[x, y, GS];
one = {1, 0, 0, 0}; jj = {0, 1, 0, 0}; ii = {0, 0, 1, 0}; kk = m[jj, ii];
ep = (one + jj)/2; em = (one - jj)/2; np = m[m[em, ii], ep]; nm = m[m[ep, ii], em];
B4 = Transpose[{ep, em, np, nm}];
ko[v_] := LinearSolve[B4, v];   (* Koordinaten in (e+, e-, n+, n-) *)
Print["i^2 = ", m[ii, ii], ", j^2 = ", m[jj, jj], ", k = j i = ", kk, ", k^2 = ", m[kk, kk]];
Print["e+ = ", ep, ", e- = ", em, ", n+ = e- i e+ = ", np, ", n- = e+ i e- = ", nm];
Print["e+ idempotent: ", m[ep, ep] == ep, ", e- idempotent: ", m[em, em] == em, ", e+ e- = ", m[ep, em]];
Do[Print["conj(", p[[1]], ") = ", cj[p[[2]]], "; Koordinaten (e+,e-,n+,n-): ", ko[cj[p[[2]]]]], {p, {{"e+", ep}, {"e-", em}, {"n+", np}, {"n-", nm}}}];
xs = Array[X, 4]; ys = Array[Y, 4];
Print["conj(xy) - conj(y) conj(x) (symbolisch): ", Simplify[cj[m[xs, ys]] - m[cj[ys], cj[xs]]]];
Print["conj(xy) - conj(x) conj(y) (Kontrolle, symbolisch): ", Simplify[cj[m[xs, ys]] - m[cj[xs], cj[ys]]]];
Print["Produkte, Koordinaten (e+,e-,n+,n-):"];
Do[Print["  ", n[[1]], " ", e[[1]], " = ", ko[m[n[[2]], e[[2]]]], ";   ", e[[1]], " ", n[[1]], " = ", ko[m[e[[2]], n[[2]]]]],
  {n, {{"n+", np}, {"n-", nm}}}, {e, {{"e+", ep}, {"e-", em}}}];
Print["Konjugierte: conj(n e) vs conj(e) conj(n):"];
Do[Print["  conj(", n[[1]], " ", e[[1]], ") = ", ko[cj[m[n[[2]], e[[2]]]]], "; conj(", e[[1]], ") conj(", n[[1]], ") = ", ko[m[cj[e[[2]]], cj[n[[2]]]]], "; gleich: ", cj[m[n[[2]], e[[2]]]] == m[cj[e[[2]]], cj[n[[2]]]]],
  {n, {{"n+", np}, {"n-", nm}}}, {e, {{"e+", ep}, {"e-", em}}}];
Print["L_{n+} e- = ", m[np, em], "; L_{n-} e+ = ", m[nm, ep], "; e+ n+ (R_{n+} e+) = ", m[ep, np], "; e- n- (R_{n-} e-) = ", m[em, nm]];
Print["conj(n+) = -n+: ", cj[np] == -np, "; conj(n-) = -n-: ", cj[nm] == -nm, "; conj(e+) = e-: ", cj[ep] == em, "; conj(e-) = e+: ", cj[em] == ep];
Print["u = A n+ + B n-: u^2 = ", Simplify[m[A np + B nm, A np + B nm]], "; conj(u) = ", Simplify[cj[A np + B nm]], "; conj(u)^2 = ", Simplify[m[cj[A np + B nm], cj[A np + B nm]]]];
Print["D1: 1->1, e8->j: v(a) = cos a + sin a j; conj(v(a)) = ", Simplify[cj[Cos[a] one + Sin[a] jj]], "; = v(-a): ", Simplify[cj[Cos[a] one + Sin[a] jj] == Cos[-a] one + Sin[-a] jj]];
Print["v(45 Grad) = Sqrt[2] e+: ", Simplify[Cos[Pi/4] one + Sin[Pi/4] jj == Sqrt[2] ep], "; v(135 Grad) = -Sqrt[2] e-: ", Simplify[Cos[3 Pi/4] one + Sin[3 Pi/4] jj == -Sqrt[2] em]];
Print["conj(v(45)) = -v(135): ", Simplify[cj[Cos[Pi/4] one + Sin[Pi/4] jj] == -(Cos[3 Pi/4] one + Sin[3 Pi/4] jj)]];
