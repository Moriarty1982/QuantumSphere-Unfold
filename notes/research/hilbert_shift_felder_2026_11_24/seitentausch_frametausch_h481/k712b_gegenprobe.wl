(* k712b (Test H481): unabhaengige Gegenprobe in Wolfram Language zu k712. Vorab: Vorab_H481.md. Kein Urteil, nur Ergebnisse.
   Drei getrennt ausgefuehrte Stuecke (zustandsloser Kernel; Cayley-Dickson je Stueck neu implementiert). Stueck 1: n=4, k=1..4 exakt (K1/K2);
   Stueck 2: K1-Konjugationsrelationen n=4, 8; Stueck 3: K4. Nicht in der Gegenprobe: n=8, 16 (H_k), K3, K5, F_k ueber (J_B*)^-1 kappa_*. *)

(* ===== Stueck 1 ===== *)
Print["H481 (k712b) Stueck 1: n=4, k=1..4 exakt (Harmonische, ker L_D, D_k, q_K)"];
cj[x_List] := If[Length[x] == 1, x, Prepend[-Rest[x], First[x]]];
mu[x_List, y_List, gs_List] := If[Length[x] == 1, x y,
   With[{h = Length[x]/2, g = Last[gs], in = Most[gs]},
    With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
     Join[mu[a, c, in] + g mu[cj[d], b, in], mu[d, a, in] + mu[b, cj[c], in]]]]];
n = 4; gs = ConstantArray[-1, Log2[n]]; Id = IdentityMatrix[n]; e = Id[[n/2 + 1]];
L = Transpose[Table[mu[e, Id[[j]], gs], {j, n}]]; R = Transpose[Table[mu[Id[[j]], e, gs], {j, n}]];
G = -L/2 - R; ki = {1, n/2 + 1}; di = Complement[Range[n], ki];
GK = G; GK[[di, All]] = 0; GK[[All, di]] = 0; GD = G - GK;
Print["G = ", G, "; GK = ", GK, "; GD = ", GD, "; G blockdiagonal (Kern-Richtung-Bloecke 0): ", Max[Abs[G[[ki, di]]]] == 0 && Max[Abs[G[[di, ki]]]] == 0];
xs = Array[x, n];
lie[M_, f_] := Sum[D[f, xs[[a]]] (M . xs)[[a]], {a, n}];
lap[f_] := Sum[D[f, xs[[a]], xs[[a]]], {a, n}];
cv[f_, exs_] := With[{as = Association[CoefficientRules[Expand[f], xs]]}, Lookup[as, Key[#], 0] & /@ exs];
mon[ee_] := Times @@ (xs^ee);
Do[Module[{ex, ex2, Hb, h, bp, Hm, LDm, LKm, ker, dk, KM, LKr, evK},
   ex = Select[Tuples[Range[0, k], n], Total[#] == k &];
   ex2 = If[k >= 2, Select[Tuples[Range[0, k - 2], n], Total[#] == k - 2 &], {}];
   Hb = If[k >= 2, NullSpace[Transpose[Table[cv[lap[mon[q]], ex2], {q, ex}]]], IdentityMatrix[Length[ex]]];
   h = Length[Hb]; bp = Hb . (mon /@ ex); Hm = Transpose[Hb];
   LDm = Transpose[Table[LinearSolve[Hm, cv[lie[GD, p], ex]], {p, bp}]];
   LKm = Transpose[Table[LinearSolve[Hm, cv[lie[GK, p], ex]], {p, bp}]];
   Print["k=", k, ": dim H_k = ", h, " (Soll ", Binomial[k + n - 1, n - 1] - If[k >= 2, Binomial[k + n - 3, n - 1], 0], "); [LK,LD]=0: ", LKm . LDm == LDm . LKm];
   ker = NullSpace[LDm]; dk = Length[ker];
   Print["   D_k = dim ker L_D = ", dk];
   KM = Transpose[ker];
   LKr = Transpose[Table[LinearSolve[KM, LKm . v], {v, ker}]];
   evK = Eigenvalues[LKr];
   Print["   Eigenwerte L_K auf ker L_D (q_K = Eigenwert/I): ", Sort[evK/I]];
   Print["   w0^k in ker L_D: ", LDm . LinearSolve[Hm, cv[(x[1] + I x[3])^k, ex]] == ConstantArray[0, h],
     "; conj(w0)^k in ker L_D: ", LDm . LinearSolve[Hm, cv[(x[1] - I x[3])^k, ex]] == ConstantArray[0, h]];
   Print["   Eigenwerte L_D auf H_k (q_D=Eig/I) mit Vielfachheit: ", Tally[Sort[Eigenvalues[LDm]/I]]]], {k, 1, 4}];

(* ===== Stueck 2 ===== *)
Print["H481 (k712b) Stueck 2: K1-Konjugationsrelationen auf Matrixebene, n=4 und 8"];
cj[x_List] := If[Length[x] == 1, x, Prepend[-Rest[x], First[x]]];
mu[x_List, y_List, gs_List] := If[Length[x] == 1, x y,
   With[{h = Length[x]/2, g = Last[gs], in = Most[gs]},
    With[{a = Take[x, h], b = Drop[x, h], c = Take[y, h], d = Drop[y, h]},
     Join[mu[a, c, in] + g mu[cj[d], b, in], mu[d, a, in] + mu[b, cj[c], in]]]]];
Do[Module[{gs, Id, e, L, R, G, C, JB, kap, ki, di, GK, GD, Ji},
  gs = ConstantArray[-1, Log2[n]]; Id = IdentityMatrix[n]; e = Id[[n/2 + 1]];
  L = Transpose[Table[mu[e, Id[[j]], gs], {j, n}]]; R = Transpose[Table[mu[Id[[j]], e, gs], {j, n}]];
  G = -L/2 - R; C = DiagonalMatrix[Join[ConstantArray[1, n/2], ConstantArray[-1, n/2]]]; JB = L . C;
  kap = DiagonalMatrix[Join[{1}, ConstantArray[-1, n - 1]]];
  ki = {1, n/2 + 1}; di = Complement[Range[n], ki];
  GK = G; GK[[di, All]] = 0; GK[[All, di]] = 0; GD = G - GK; Ji = Inverse[JB];
  Print["n=", n, ": G=GK+GD, Kern-Richtung-Bloecke 0: ", Max[Abs[G[[ki, di]]]] == 0 && Max[Abs[G[[di, ki]]]] == 0,
    "; [A,GK] fuer Kern/Richt-Bloecke trivial; GK nonzero: ", GK =!= 0 GK, "; GD nonzero: ", GD =!= 0 GD];
  Print["  kappa GK kappa = -GK: ", kap . GK . kap == -GK, "; kappa GD kappa = +GD: ", kap . GD . kap == GD];
  Print["  J_B GK J_B^-1 = -GK: ", JB . GK . Ji == -GK, "; J_B GD J_B^-1 = -GD: ", JB . GD . Ji == -GD];
  Print["  J_B^2 = -1: ", JB . JB == -Id, "; [GK,GD]=0: ", GK . GD == GD . GK]], {n, {4, 8}}];

(* ===== Stueck 3 ===== *)
Print["H481 (k712b) Stueck 3: K4 (FindRoot, WorkingPrecision 30, 400 Terme)"];
fk[kk_] := Sqrt[kk (kk + 2)]/Sqrt[3];
solve[Nf_] := x /. FindRoot[Sum[Nf[kk] x^fk[kk], {kk, 1, 400}] == 1, {x, 0.25, 0.01, 0.9}, WorkingPrecision -> 30, MaxIterations -> 200];
win = {549074/1000000, 549784/1000000};
Do[Module[{nm = c[[1]], Nf = c[[2]], xx, gam, be},
  xx = solve[Nf]; gam = -Log[2, xx]; be = Sqrt[(gam - 1)/(gam + 1)];
  Print[nm, ": x = ", NumberForm[xx, 14], ", gamma_L = ", NumberForm[gam, 12], ", beta = ", NumberForm[be, 12], ", Fenster: ", If[win[[1]] <= be <= win[[2]], "ja", "nein"]]],
 {c, {{"N=2", 2 &}, {"N=k+1 (= D_k n=4 = S_k n=4)", (# + 1) &}}}];
Print["Kontrolle N=2: |beta-0.5494056| = ", ScientificForm[N[Abs[Sqrt[((-Log[2, solve[2 &]]) - 1)/((-Log[2, solve[2 &]]) + 1)] - 5494056/10000000], 5]]];
Print["T-Variante: N(1)=2 -> x_T = 1/2, gamma = Log[x]/Log[x_T]: N=2: ", NumberForm[Log[solve[2 &]]/Log[1/2], 12], "; N=k+1: ", NumberForm[Log[solve[(# + 1) &]]/Log[1/2], 12]];
