(* HINWEIS: unter der Bezeichnung k851b/H578 erzeugt (siehe Kopf von k854_test_h578.py), als k854b/H581 umbenannt, nicht neu ausgefuehrt.
   k851b - unabhaengige Gegenprobe in Wolfram Language zu k851 (Test H578).
   Aufruf: wolframscript -file k854b_gegenprobe.wl  (oder Stuecke ueber den MCP-Kernel). Alle Rechnungen exakt (ganzzahlig/rational/Gauss-Zahlen). *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mul[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y,
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
e[k_] := UnitVector[16, k + 1];
Lmat[a_] := Transpose[Table[mul[e[a], e[k]], {k, 0, 15}]];
Rmat[a_] := Transpose[Table[mul[e[k], e[a]], {k, 0, 15}]];
L8 = Lmat[8]; R8 = Rmat[8]; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; XX = R8 . C16; JL = Inverse[L8] . R8; GG = -L8/2 - R8;
id2 = IdentityMatrix[2]; ig = {{0, 1}, {-1, 0}}; jg = {{1, 0}, {0, -1}}; kg = {{0, 1}, {1, 0}};
bas = {id2, ig, jg, kg};
co[M_] := {(M[[1, 1]] + M[[2, 2]])/2, (M[[1, 2]] - M[[2, 1]])/2, (M[[1, 1]] - M[[2, 2]])/2, (M[[1, 2]] + M[[2, 1]])/2};
Lw[x_] := Transpose[co[x . #] & /@ bas];
Rw[x_] := Transpose[co[# . x] & /@ bas];
Adw[x_] := Transpose[co[x . # . Inverse[x]] & /@ bas];
Kw = (Lw[ig] - Rw[ig])/2;
Gj = -Lw[jg]/2 - Rw[jg];
(* D als 4x16-Matrix aus 64 Unbekannten; Gleichung D.P = Q.D *)
dmat[v_] := Table[v[[(c - 1)*4 + r]], {r, 4}, {c, 16}];
vv = Array[t, 64];
eqn[P_, Q_] := Flatten[dmat[vv] . P - Q . dmat[vv]];
nsp[eqs_] := NullSpace[Normal[CoefficientArrays[eqs, vv][[2]]]];
Print["== H578a =="];
u[th_] := {0, s, Cos[th], Sin[th]};
Print["Ad(i) u = ", Simplify[Adw[ig] . u[th]]];
Print["Ad(j) u = ", Simplify[Adw[jg] . u[th]]];
Print["Ad(k) u = ", Simplify[Adw[kg] . u[th]]];
dd[th_] := MatrixExp[-th/2*ig];
Print["Ad_d(theta) = ", Simplify[Transpose[co[dd[th] . # . Inverse[dd[th]]] & /@ bas], Assumptions -> Element[th, Reals]]];
Print["Ad_d(Pi) == Ad(i): ", Simplify[Transpose[co[dd[Pi] . # . Inverse[dd[Pi]]] & /@ bas]] == Adw[ig]];
Print["Ad_d(theta) == MatrixExp[-theta Kw]: ", FullSimplify[Simplify[Transpose[co[dd[th] . # . Inverse[dd[th]]] & /@ bas]] - MatrixExp[-th*Kw], Assumptions -> Element[th, Reals]] == ConstantArray[0, {4, 4}]];
{tau0 = -2 ArcTan[3/Sqrt[2]], c0 = tau0/(2 Pi)};
Print["beta(+1) = ", N[2/(4 + c0), 20], "  beta(-1) = ", N[2/(4 - c0), 20]];
eqs0 = Join[eqn[JB, Lw[jg]], eqn[XX, Rw[jg]]];
nVi = nsp[Join[eqs0, eqn[C16, Adw[ig]]]]; nVk = nsp[Join[eqs0, eqn[C16, Adw[kg]]]]; n16 = nsp[eqs0];
Print["dim V_i = ", Length[nVi], ", dim V_k = ", Length[nVk], ", dim Klein16 = ", Length[n16]];
Print["dim V_i cap V_k = ", Length[nsp[Join[eqs0, eqn[C16, Adw[ig]], eqn[C16, Adw[kg]]]]]];
(* Dreh-Typ: Raster-Zuordnung K23: L8 -> L(i), R8 -> R(i), C -> Ad(j) *)
nK23 = nsp[Join[eqn[L8, Lw[ig]], eqn[R8, Rw[ig]], eqn[C16, Adw[jg]]]];
nK24 = nsp[Join[eqn[L8, Lw[ig]], eqn[R8, Rw[ig]], eqn[C16, Adw[kg]]]];
nK23i = nsp[Join[eqn[L8, Lw[ig]], eqn[R8, Rw[ig]], eqn[C16, Adw[ig]]]];
Print["Dreh-Typ L8->L(i), R8->R(i): dim mit C->Ad(j): ", Length[nK23], ", C->Ad(k): ", Length[nK24], ", C->Ad(i): ", Length[nK23i]];
(* D (C J_L) in V_i und V_k, D J_L *)
chkSp[ns_, P_, Q_] := AllTrue[ns, (dmat[#] . P - Q . dmat[#] === ConstantArray[0, {4, 16}]) &];
Print["V_i: D C J_L = Ad(k) D: ", chkSp[nVi, C16 . JL, Adw[kg]], "; V_k: D C J_L = Ad(i) D: ", chkSp[nVk, C16 . JL, Adw[ig]], "; D J_L = Ad(j) D in V_i,V_k: ", chkSp[nVi, JL, Adw[jg]] && chkSp[nVk, JL, Adw[jg]]];
Print["V_i: D G = Gj Ad(i) D: ", chkSp[nVi, GG, Gj . Adw[ig]], "; V_k: D G = Gj Ad(k) D: ", chkSp[nVk, GG, Gj . Adw[kg]]];
Print["Gj.Ad(i) = ", MatrixForm[Gj . Adw[ig]], "  Gj.Ad(k) = ", MatrixForm[Gj . Adw[kg]]];
Print["Eigenwerte: ", Eigenvalues[Gj . Adw[ig]], Eigenvalues[Gj . Adw[kg]]];
(* Vorzeichenoperator: Klein-Sektoren *)
Pj[a_, b_] := (IdentityMatrix[16] + a JB) . (IdentityMatrix[16] + b XX)/4;
Do[Sg = Sum[sg[[n]]*Pj @@ {{1, 1}, {1, -1}, {-1, 1}, {-1, -1}}[[n]], {n, 4}];
  ok = AllTrue[nVi, (dmat[#] . Sg . C16 - Adw[kg] . dmat[#] . Sg === ConstantArray[0, {4, 16}]) &] && AllTrue[nVi, (dmat[#] . Sg . JB - Lw[jg] . dmat[#] . Sg === ConstantArray[0, {4, 16}]) &];
  If[ok, Print["Sigma ", sg, " bildet V_i auf V_k ab"]], {sg, Tuples[{1, -1}, 4]}];
Print["== H578b: Urbilder =="];
(* Y2: D (x L_a + y R_a) = K_w D (c = 1), exakt *)
solDim[ns0eqs_, Y_] := Module[{ns = nsp[Join[ns0eqs, eqn[Y, Kw]]], mem},
  If[ns === {}, {0, 0, 0},
   mem = dmat[Sum[RandomInteger[{-5, 5}]*n, {n, ns}]]; {Length[ns], MatrixRank[mem], MatrixRank[mem[[All, {1, 9}]]]}]];
eqVi = Join[eqs0, eqn[C16, Adw[ig]]]; eqVk = Join[eqs0, eqn[C16, Adw[kg]]];
SeedRandom[851];
Do[Print["V_i  a=", a, " (1/2,-1/2): ", solDim[eqVi, Lmat[a]/2 - Rmat[a]/2], "  (-1/2,1/2): ", solDim[eqVi, -Lmat[a]/2 + Rmat[a]/2], "  (1/2,1/2): ", solDim[eqVi, Lmat[a]/2 + Rmat[a]/2]], {a, {1, 2, 3, 7, 9, 10, 15}}];
Do[Print["V_k  a=", a, " (1/2,-1/2): ", solDim[eqVk, Lmat[a]/2 - Rmat[a]/2], "  (-1/2,1/2): ", solDim[eqVk, -Lmat[a]/2 + Rmat[a]/2], "  (1/2,1/2): ", solDim[eqVk, Lmat[a]/2 + Rmat[a]/2]], {a, {1, 2, 3, 7, 9, 10, 15}}];
(* Y1: K23, K24: Y = (L8 - R8)/2 *)
Print["K23 (C->Ad(j)): Y = (L8-R8)/2: ", solDim[Join[eqn[L8, Lw[ig]], eqn[R8, Rw[ig]], eqn[C16, Adw[jg]]], (L8 - R8)/2]];
Print["K24 (C->Ad(k)): Y = (L8-R8)/2: ", solDim[Join[eqn[L8, Lw[ig]], eqn[R8, Rw[ig]], eqn[C16, Adw[kg]]], (L8 - R8)/2]];
(* Y1-Blocksatz in V_i, V_k: U = span{D(1), D(e8)}, K_w U in U? *)
Do[mem = dmat[Sum[RandomInteger[{-5, 5}]*n, {n, ns}]]; Um = Transpose[{mem[[All, 1]], mem[[All, 9]]}]; (* 4x2 *)
  Print["U-Invarianz: rank U = ", MatrixRank[Transpose[Um]], ", rank [U, Kw U] = ", MatrixRank[Join[Transpose[Um], Transpose[Kw . Um]]]], {ns, {nVi, nVk}}];
