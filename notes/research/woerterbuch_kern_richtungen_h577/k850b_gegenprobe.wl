(* k850b: Wolfram-Gegenprobe zu k850 / H577. Kernel zustandslos: jeder Teil (T1, T2, T3) enthaelt die Vorspann-Definitionen (PRELUDE) und
   wurde einzeln mit dem Werkzeug WolframLanguageEvaluator (Grenze 60 s) ausgefuehrt; die Ausgaben stehen in k850b_out.txt. *)
(* ===== PRELUDE ===== *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mulR[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulR[a, c] - mulR[conj[d], b], mulR[d, a] + mulR[b, conj[c]]]]];
e[k_] := UnitVector[16, k + 1];
L8 = Transpose[Table[mulR[e[8], e[k]], {k, 0, 15}]]; R8 = Transpose[Table[mulR[e[k], e[8]], {k, 0, 15}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; XX = R8 . C16; G16 = -L8/2 - R8;
ig = {{0, 1}, {-1, 0}}; jg = {{1, 0}, {0, -1}}; kg = {{0, 1}, {1, 0}}; one = IdentityMatrix[2]; BAS = {one, ig, jg, kg};
co[M_] := {(M[[1, 1]] + M[[2, 2]])/2, (M[[1, 2]] - M[[2, 1]])/2, (M[[1, 1]] - M[[2, 2]])/2, (M[[1, 2]] + M[[2, 1]])/2};
Lm[x_] := Transpose[Table[co[x . b], {b, BAS}]]; Rm[x_] := Transpose[Table[co[b . x], {b, BAS}]];
Adm[x_] := Transpose[Table[co[x . b . Inverse[x]], {b, BAS}]];
kap = DiagonalMatrix[{1, -1, -1, -1}]; I4 = IdentityMatrix[4]; I16 = IdentityMatrix[16];
Gj = -Lm[jg]/2 - Rm[jg];
sysm[P_, Q_] := KroneckerProduct[Transpose[P], I4] - KroneckerProduct[I16, Q];
nd[blocks_List] := NullSpace[Join @@ blocks];
Dm[v_] := Transpose[Partition[v, 4]];   (* vec_col -> 4x16 *)
Amen = {I4, Adm[ig], Adm[jg], Adm[kg], kap, kap . Adm[ig], kap . Adm[jg], kap . Adm[kg]};
Sm = {ig, jg, kg}; sigs = {1, -1, I, -I};
ellM[idx_] := Module[{S = Quotient[idx, 32], s = Mod[Quotient[idx, 8], 4], a = Mod[idx, 8]}, sigs[[s + 1]]*Lm[Sm[[S + 1]]] . Amen[[a + 1]]];
rrM[idx_] := Module[{S = Quotient[idx, 32], s = Mod[Quotient[idx, 8], 4], a = Mod[idx, 8]}, sigs[[s + 1]]*Rm[Sm[[S + 1]]] . Amen[[a + 1]]];
dimIdx[i_] := Module[{ic = Quotient[i, 96*96], il = Mod[Quotient[i, 96], 96], ir = Mod[i, 96]},
  Length[nd[{sysm[L8, ellM[il]], sysm[R8, rrM[ir]], sysm[C16, Amen[[ic + 1]]]}]]];
(* ===== T1: Grunddaten und H577a ===== *)
Print["T1 Grunddaten: L8.L8==-1: ", L8 . L8 == -I16, "; R8.R8==-1: ", R8 . R8 == -I16, "; [L8,R8]=0: ", L8 . R8 == R8 . L8,
  "; C antikomm. L8,R8: ", C16 . L8 == -L8 . C16 && C16 . R8 == -R8 . C16, "; JB^2=X^2=1: ", JB . JB == I16 && XX . XX == I16,
  "; Rang Sektoren (JB,X)=(a,b): ", Table[MatrixRank[(I16 + a JB) . (I16 + b XX)/4], {a, {1, -1}}, {b, {1, -1}}]];
Print["T1 H577a(1): dim{D JB = L(j) D, D X = R(j) D} = ", Length[nd[{sysm[JB, Lm[jg]], sysm[XX, Rm[jg]]}]]];
Print["T1 H577a(2): dim mit D C = A'' D fuer A'' = 1, Ad(i), Ad(j), Ad(k), kap, kap.Ad(i), kap.Ad(j), kap.Ad(k): ",
  Table[Length[nd[{sysm[JB, Lm[jg]], sysm[XX, Rm[jg]], sysm[C16, Amen[[a]]]}]], {a, 8}]];
Do[Module[{ns = nd[{sysm[JB, Lm[jg]], sysm[XX, Rm[jg]], sysm[C16, Amen[[a]]]}]},
  Print["T1 A''=", {"Ad(i)", "Ad(k)"}[[a /. {2 -> 1, 4 -> 2}]], ": D L8 = L(j)A''D: ", AllTrue[ns, Dm[#] . L8 == Lm[jg] . Amen[[a]] . Dm[#] &],
   "; D R8 = R(j)A''D: ", AllTrue[ns, Dm[#] . R8 == Rm[jg] . Amen[[a]] . Dm[#] &],
   "; D G = +Gj A'' D: ", AllTrue[ns, Dm[#] . G16 == Gj . Amen[[a]] . Dm[#] &], "; D G = -Gj A'' D: ", AllTrue[ns, Dm[#] . G16 == -Gj . Amen[[a]] . Dm[#] &],
   "; D G = -A'' Gj D: ", AllTrue[ns, Dm[#] . G16 == -Amen[[a]] . Gj . Dm[#] &]]], {a, {2, 4}}];
Print["T1 H577a(3): (G_w, C_w=kappa, J_w) auf 16 Dimensionen, G_w in {I Gj, -I Gj, Gj, -Gj}, J_w in {kappa, Ad(i), Ad(k)}: Dimensionen ",
  Table[Length[nd[{sysm[G16, g], sysm[C16, kap], sysm[JB, jw]}]], {g, {I Gj, -I Gj, Gj, -Gj}}, {jw, {kap, Adm[ig], Adm[kg]}}],
  "; ohne J: ", Table[Length[nd[{sysm[G16, g], sysm[C16, kap]}]], {g, {I Gj, -I Gj, Gj, -Gj}}]];
(* ===== T2: Stichprobe des Rasters (idx -> Dimension), Vergleich mit k850c_out.txt ===== *)
py = {{0, 0}, {2411, 0}, {4822, 0}, {7233, 0}, {9644, 0}, {12055, 0}, {12417, 8}, {13872, 8}, {14466, 0}, {15489, 8}, {16877, 0}, {16931, 8}, {18432, 8}, {19288, 8}, {20178, 8}, {21699, 0}, {24110, 0}, {24672, 8}, {26112, 8}, {26521, 0}, {27648, 8}, {28932, 0}, {29394, 8}, {30816, 8}, {31343, 0}, {32256, 8}, {33754, 1}, {36165, 0}, {36864, 1}, {38576, 0}, {40065, 1}, {40987, 0}, {43169, 1}, {43398, 0}, {45809, 0}, {46080, 1}, {48220, 0}, {49281, 7}, {50631, 1}, {52385, 7}, {53042, 0}, {55296, 7}, {55453, 0}, {57864, 0}, {58497, 1}, {60275, 0}, {61601, 7}, {62686, 0}, {64512, 7}, {65097, 0}, {67508, 0}, {67713, 7}, {69919, 0}, {70817, 1}, {72330, 0}};
Print["T2 Stichprobe: ", Length[py], " Zuordnungen"];
res = Table[{p[[1]], p[[2]], dimIdx[p[[1]]]}, {p, py}];
Print["T2 (idx, Python-Dimension, Wolfram-Dimension): ", res];
Print["T2 Abweichungen: ", Count[res, {_, a_, b_} /; a != b]];
(* ===== T3: Klassen-Vertreter (idx): Dimension, Rang, Kern-Rang, Kerngerade, Sh^2, Strahlen-Test ===== *)
reps = {13904, 18512, 27696, 13872, 26192, 32304, 20178, 20321, 29394, 29409, 12656, 12467, 20336, 20243, 29424, 29522, 14081, 13890, 26418, 26131, 32467, 32274, 18432, 27648, 12417, 24737, 30849, 24672, 30816, 18497, 27681};
elQ[v_] := v[[1]] one + v[[2]] ig + v[[3]] jg + v[[4]] kg;
repInfo[i_] := Module[{ic = Quotient[i, 96*96], il = Mod[Quotient[i, 96], 96], ir = Mod[i, 96], ns, mem, T0, S0, typ},
  ns = nd[{sysm[L8, ellM[il]], sysm[R8, rrM[ir]], sysm[C16, Amen[[ic + 1]]]}];
  mem = Dm[Total[MapIndexed[(#1 (3 + #2[[1]] - I (2 #2[[1]] - 5))) &, ns]]];   (* festes ganzzahliges Gauss-Element *)
  T0 = elQ[Dm[ns[[1]]][[All, 1]]]; S0 = elQ[Dm[ns[[1]]][[All, 9]]];
  Module[{k = SelectFirst[ns, Dm[#][[All, 1]] != {0, 0, 0, 0} || Dm[#][[All, 9]] != {0, 0, 0, 0} &]},
   T0 = elQ[Dm[k][[All, 1]]]; S0 = elQ[Dm[k][[All, 9]]]];
  typ = If[Det[T0] =!= 0, With[{Sh = Simplify[S0 . Inverse[T0]]}, Simplify[Sh . Sh]], "D(1) singulaer"];
  {i, Length[ns], MatrixRank[mem], MatrixRank[mem[[All, {1, 9}]]], MatrixRank[mem[[All, Complement[Range[16], {1, 9}]]]],
   MatrixRank[Join[Table[Flatten[Join[Dm[n][[All, 1]], Dm[n][[All, 9]]]], {n, ns}]]], typ}];
Print["T3 Vertreter (idx, Dim, Rang D, Kern-Rang, Rang Richtungen, dK, Sh^2): "];
Do[Print[repInfo[r]], {r, reps}];
