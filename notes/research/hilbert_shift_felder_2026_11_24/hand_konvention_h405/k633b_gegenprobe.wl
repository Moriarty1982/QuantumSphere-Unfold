(* H405 (k633b): Wolfram-Gegenprobe zu k633_test_h405.py. Teil A exakt, Q/Q'-Spektren und Anomaliekoeffizienten exakt, C-Zeilen exakt, ein exaktes sigma-Beispiel. N vor Sort. *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, With[{h = Length[x]/2},
  Join[mul[x[[;; h]], y[[;; h]]] - mul[conj[y[[h + 1 ;;]]], x[[h + 1 ;;]]], mul[y[[h + 1 ;;]], x[[;; h]]] + mul[x[[h + 1 ;;]], conj[y[[;; h]]]]]]];
bas[i_] := UnitVector[16, i + 1];
Lop[x_] := Transpose[Table[mul[x, bas[i]], {i, 0, 15}]];
Rop[x_] := Transpose[Table[mul[bas[i], x], {i, 0, 15}]];
L8 = Lop[bas[8]]; R8 = Rop[bas[8]]; G = -L8/2 - R8;
Kk = DiagonalMatrix[Join[{1}, ConstantArray[-1, 15]]]; KGK = Kk . G . Kk;
Print["== Teil A (exakt) =="];
Print["K R8 K == -L8: ", Kk . R8 . Kk === -L8, "; K L8 K == -R8: ", Kk . L8 . Kk === -R8, "; KGK == L8 + R8/2: ", KGK === L8 + R8/2];
Print["Spektrum i G: ", Sort[Eigenvalues[I G]], "; Spektrum i KGK: ", Sort[Eigenvalues[I KGK]]];
dirs = Complement[Range[16], {1, 9}];
Print["G^2 + 9/4 und +1/4: (G^2+9/4)(G^2+1/4) == 0: ", Simplify[(G . G + 9/4 IdentityMatrix[16]) . (G . G + IdentityMatrix[16]/4)] === ConstantArray[0, {16, 16}]];
(* D_theta: Symbol-Operatoren mit symbolischem theta; Erzeugergleichung [X, A_mu] = dA_mu *)
uth[i_] := Cos[t] bas[i] + Sin[t] bas[i + 8];
A = Join[{IdentityMatrix[16]}, Table[Lop[uth[i]], {i, 1, 7}], {L8}];
dA = D[A, t];
Print["[G, A_mu(t)] == dA_mu/dt (exakt, symbolisch in t): ", And @@ Table[FullSimplify[G . A[[m]] - A[[m]] . G - dA[[m]]] === ConstantArray[0, {16, 16}], {m, Length[A]}]];
(* Eindeutigkeit: Loesungen X von [X,A_mu] = 0 (homogen) am Punkt t = 3/10 mit rationalem Cos/Sin geht nicht exakt; verwende t=0 und t = Pi/2 (A exakt rational) *)
Do[
  Aa = A /. t -> tt;
  Xs = Array[x, {16, 16}];
  eqs = Flatten[Table[Xs . Aa[[m]] - Aa[[m]] . Xs, {m, Length[Aa]}]];
  sol = Solve[eqs == 0, Flatten[Xs]];
  nfree = Length[Flatten[Xs]] - MatrixRank[Normal@CoefficientArrays[eqs, Flatten[Xs]][[2]]];
  Print["t = ", tt, ": Dimension des Kommutanten der Symbole {A_mu} (exakt): ", nfree], {tt, {0, Pi/2}}];
(* gespiegelte Gleichung *)
AR = Table[Kk . A[[m]] . Kk, {m, Length[A]}];
Print["[KGK, K A_mu K] == d/dt (K A_mu K): ", And @@ Table[FullSimplify[KGK . AR[[m]] - AR[[m]] . KGK - D[AR[[m]], t]] === ConstantArray[0, {16, 16}], {m, Length[A]}]];
Print["== Teil B: Q, Q' (8x8 auf C (x) O) =="];
L7 = Lop[bas[7]][[1 ;; 8, 1 ;; 8]]; R7 = Rop[bas[7]][[1 ;; 8, 1 ;; 8]]; Ko = DiagonalMatrix[Join[{1}, ConstantArray[-1, 7]]];
Print["K L7 K == -R7: ", Ko . L7 . Ko === -R7, "; K R7 K == -L7: ", Ko . R7 . Ko === -L7, "; [L7,R7]==0: ", L7 . R7 - R7 . L7 === ConstantArray[0, {8, 8}]];
Q0 = 3 IdentityMatrix[8] - I L7 - 2 I R7;
QK = Ko . Q0 . Ko; QKc = Conjugate[QK]; Qc = Conjugate[Q0];
Print["QK == 3 + iR + 2iL: ", QK === 3 IdentityMatrix[8] + I R7 + 2 I L7, "; QKc == 3 - iR - 2iL: ", QKc === 3 IdentityMatrix[8] - I R7 - 2 I L7, "; Qc == 3 + iL + 2iR: ", Qc === 3 IdentityMatrix[8] + I L7 + 2 I R7];
Js = <|"+iL" -> I L7, "-iL" -> -I L7, "+iR" -> I R7, "-iR" -> -I R7|>;
anomaly[Q6_, J_] := Module[{vals, Ps, Cm, rows, uq, s0 = -1/2, t3, a2, a3, t1},
  vals = Sort[DeleteDuplicates[Eigenvalues[Q6]]];
  Ps = Table[Module[{others = DeleteCases[vals, v]}, Simplify[Fold[Dot, IdentityMatrix[8], (Q6 - # IdentityMatrix[8])/(v - #) & /@ others]]], {v, vals}];
  Cm = (IdentityMatrix[8] + J)/2;
  rows = Table[{vals[[k]]/6, Tr[Ps[[k]]], Tr[Cm . Ps[[k]]]/Tr[Ps[[k]]], Simplify[Cm . Ps[[k]] - Tr[Cm . Ps[[k]]]/Tr[Ps[[k]]] Ps[[k]]] === ConstantArray[0, {8, 8}]}, {k, Length[vals]}];
  uq[q_] := q + s0;
  t3 = 2 Sum[r[[2]] uq[r[[1]]]^3, {r, rows}] + 3/2 Sum[r[[2]] (1 - r[[3]]) uq[r[[1]]], {r, rows}];
  a2 = 1/2 Sum[r[[2]] r[[3]] uq[r[[1]]], {r, rows}];
  a3 = uq[1/3] + uq[2/3]; t1 = 2 Sum[r[[2]] uq[r[[1]]], {r, rows}];
  {"Ladungen/Dimension: " <> ToString[{#[[1]], #[[2]]} & /@ rows], "ausgewaehlt: " <> ToString[Select[rows, #[[3]] == 1 &][[All, 1]]], "C skalar auf Eigenraeumen: " <> ToString[And @@ rows[[All, 4]]], "(Tr y^3, A2, A3) = " <> ToString[{t3, a2, a3}], "Tr y = " <> ToString[t1]}];
Do[
  Print["-- ", qn[[1]], ", Spektrum 6Q: ", Sort[Eigenvalues[qn[[2]]]]];
  Do[Print["   J = ", jk, ": ", StringRiffle[anomaly[qn[[2]], Js[jk]], "; "]], {jk, Keys[Js]}],
  {qn, {{"Q Bestand", Q0}, {"Q' = K Q K", QK}, {"Q'c = conj(K Q K)", QKc}, {"Qc = conj Q", Qc}}}];
Print["== Teil B: Q(e8) - 1/2 = (i/3) G auf C (x) S16 =="];
Q8 = IdentityMatrix[16]/2 - (I/6) (L8 + 2 R8); Q8K = Kk . Q8 . Kk;
Print["Q(e8) - 1/2 == (i/3) G: ", Q8 - IdentityMatrix[16]/2 === (I/3) G, "; Q'(e8) - 1/2 == (i/3) KGK: ", Q8K - IdentityMatrix[16]/2 === (I/3) KGK, "; gemischt Q(e8)-1/2 == (i/3) KGK: ", Q8 - IdentityMatrix[16]/2 === (I/3) KGK, "; gemischt Q'(e8)-1/2 == (i/3) G: ", Q8K - IdentityMatrix[16]/2 === (I/3) G];
Print["== Teil C (exakt): Zeilen D_theta x Q =="];
Do[Do[Print[gd[[1]], " x ", qn[[1]], ": Identitaet Q(e8)-1/2 == (i/3) Gd: ", (qn[[2]] - IdentityMatrix[16]/2 === (I/3) gd[[2]])], {qn, {{"Q Bestand", Q8}, {"Q' = KQK", Q8K}}}], {gd, {{"D_theta L (Gd = G)", G}, {"D_theta R (Gd = KGK)", KGK}}}];
Print["anomaliefreie J: Q Bestand -> ", Select[Keys[Js], (anomaly[Q0, Js[#]][[4]] === "(Tr y^3, A2, A3) = {0, 0, 0}") &], "; Q' -> ", Select[Keys[Js], (anomaly[QK, Js[#]][[4]] === "(Tr y^3, A2, A3) = {0, 0, 0}") &]];
Print["== sigma (exakt, ein Fall): Lage N (e1,e2,e4), delta = Pi/12, I2 = L8 (Phase +L8) und K-Bild =="];
com[a_, b_] := mul[a, b] - mul[b, a];
Jg = Table[Module[{M = ConstantArray[0, {3, 3}]}, M[[e[[1]], e[[2]]]] = I; M[[e[[2]], e[[1]]]] = -I; M], {e, {{1, 2}, {2, 3}, {1, 3}}}];
CF = Association@Flatten[Table[If[x == y, Nothing, {x, y} -> Table[Re[Tr[ConjugateTranspose[I Jg[[g]]] . (Jg[[x]] . Jg[[y]] - Jg[[y]] . Jg[[x]])]]/2, {g, 3}]], {x, 3}, {y, 3}]];
uu[ph_, q_] := Join[Cos[ph] q[[1 ;; 8]], Sin[ph] q[[1 ;; 8]]];
d0 = Pi/12;
fld[Iph_] := Table[Cos[d0] # + Sin[d0] (Iph . #) &[uu[2 Pi k/3, bas[{1, 2, 4}[[k + 1]]]]], {k, 0, 2}];
resid[U_, sg_, I2_] := Module[{Y, Ls, Rs, lam},
  Y = Table[com[U[[e[[1]]]], U[[e[[2]]]]]/2, {e, {{1, 2}, {2, 3}, {1, 3}}}];
  Ls = Flatten[Table[com[Y[[k[[1]]]], Y[[k[[2]]]]], {k, Keys[CF]}]];
  Rs = Flatten[Table[sg Sum[CF[k][[g]] (I2 . Y[[g]]), {g, 3}], {k, Keys[CF]}]];
  lam = Simplify[Ls . Rs/(Rs . Rs)];
  {Simplify[(Ls - lam Rs) . (Ls - lam Rs)/(Ls . Ls)], N[lam]}];
Do[Print["Zustand ", z[[1]], ", I2 = ", i2[[1]], ": sigma=+1 (Rest^2, lambda) = ", resid[z[[2]], 1, i2[[2]]], "; sigma=-1: ", resid[z[[2]], -1, i2[[2]]]],
  {z, {{"orig (Phase +L8)", fld[L8]}, {"K-Bild", Kk . # & /@ fld[L8]}}}, {i2, {{"+L8", L8}, {"-R8", -R8}}}];
Print["Ende k633b."];
