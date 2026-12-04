(* k653b (H423) Gegenprobe Wolfram: [Q_*, g], [Q_*, tau] exakt; Fall n3 = e7 (e1,e2,e4) und n3 = e3 (e1,e4,e6).
   P3, P3b (Farbprojektoren, als SparseArray der Nichtnull-Eintraege, aus op3_family_su2_right_action_2026_11_14.py setup(); alle Eintraege in {0, +-1/2, +-i/2}) exakt eingesetzt. *)
conj[x_] := Join[{First[x]}, -Rest[x]] // Flatten;
mulRek[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, x y, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulRek[a, c] - mulRek[conj[d], b], mulRek[d, a] + mulRek[b, conj[c]]]]];
bas[i_] := UnitVector[16, i + 1];
e8 = bas[8];
Lop[x_] := Transpose[Table[mulRek[x, bas[i]], {i, 0, 15}]];
Rop[x_] := Transpose[Table[mulRek[bas[i], x], {i, 0, 15}]];
Gm = -1/2 Lop[e8] - Rop[e8];
P0 = DiagonalMatrix[Table[If[MemberQ[{0, 7, 8, 15}, i], 1, 0], {i, 0, 15}]];
P3 = SparseArray[{{2,2} -> (1/2) + I (0), {2,7} -> (0) + I (1/2), {3,3} -> (1/2) + I (0), {3,6} -> (0) + I (-1/2), {4,4} -> (1/2) + I (0), {4,5} -> (0) + I (-1/2), {5,4} -> (0) + I (1/2), {5,5} -> (1/2) + I (0), {6,3} -> (0) + I (1/2), {6,6} -> (1/2) + I (0), {7,2} -> (0) + I (-1/2), {7,7} -> (1/2) + I (0), {10,10} -> (1/2) + I (0), {10,15} -> (0) + I (1/2), {11,11} -> (1/2) + I (0), {11,14} -> (0) + I (-1/2), {12,12} -> (1/2) + I (0), {12,13} -> (0) + I (-1/2), {13,12} -> (0) + I (1/2), {13,13} -> (1/2) + I (0), {14,11} -> (0) + I (1/2), {14,14} -> (1/2) + I (0), {15,10} -> (0) + I (-1/2), {15,15} -> (1/2) + I (0)}, {16, 16}] // Normal;
P3b = SparseArray[{{2,2} -> (1/2) + I (0), {2,7} -> (0) + I (-1/2), {3,3} -> (1/2) + I (0), {3,6} -> (0) + I (1/2), {4,4} -> (1/2) + I (0), {4,5} -> (0) + I (1/2), {5,4} -> (0) + I (-1/2), {5,5} -> (1/2) + I (0), {6,3} -> (0) + I (-1/2), {6,6} -> (1/2) + I (0), {7,2} -> (0) + I (1/2), {7,7} -> (1/2) + I (0), {10,10} -> (1/2) + I (0), {10,15} -> (0) + I (-1/2), {11,11} -> (1/2) + I (0), {11,14} -> (0) + I (1/2), {12,12} -> (1/2) + I (0), {12,13} -> (0) + I (1/2), {13,12} -> (0) + I (-1/2), {13,13} -> (1/2) + I (0), {14,11} -> (0) + I (-1/2), {14,14} -> (1/2) + I (0), {15,10} -> (0) + I (1/2), {15,15} -> (1/2) + I (0)}, {16, 16}] // Normal;
Print["Dimensions Lop, Rop, P0, P3, P3b: ", Dimensions /@ {Lop[e8], Rop[e8], P0, P3, P3b}];
Qs = P0 . (IdentityMatrix[16]/2 - I/2 Lop[e8]) . P0 + 2/3 P3 + 1/3 P3b;
QR = P0 . (IdentityMatrix[16]/2 - I/2 Rop[e8]) . P0 + 2/3 P3 + 1/3 P3b;
comm[A_, B_] := A . B - B . A;
nrm[M_] := Sqrt[Total[Abs[Flatten[M]]^2]] // Simplify;
Print["Test: Spur Q_* = ", Tr[Qs] // Simplify, "; Q_* hermitesch: ", Simplify[ConjugateTranspose[Qs] == Qs], "; |[Q_*,G]| = ", nrm[comm[Qs, Gm]], "; |[Q^R,G]| = ", nrm[comm[QR, Gm]]];
rotm[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
PSI = rotm[2 Pi/3] // FullSimplify;
Print["|[Q_*,psi]| = ", nrm[comm[Qs, PSI]]];
o8[a_, b_] := mulRek[Join[a, ConstantArray[0, 8]], Join[b, ConstantArray[0, 8]]][[;; 8]];
frame[n0_, n1_, m_] := Module[{q = o8[n0, n1]}, {UnitVector[8, 1], n0, n1, q, m, o8[n0, m], o8[n1, m], o8[q, m]}];
autom[src_, dst_] := Transpose[frame @@ dst] . frame @@ src;
both[P_] := ArrayFlatten[{{P, 0}, {0, P}}];
ev[i_] := UnitVector[8, i + 1];
run[name_, tr_] := Module[{n0, n1, n2, g, tau, n3},
  {n0, n1, n2} = tr; g = both[autom[{n0, n1, n2}, {n1, n2, n0}]]; tau = PSI . g;
  n3 = mulRek[mulRek[Join[n0, ConstantArray[0, 8]], Join[n1, ConstantArray[0, 8]]], Join[n2, ConstantArray[0, 8]]];
  Print[name, ": n3 = ", n3[[;; 8]] . Range[0, 7], "-Index-Gewicht, n3 (Komponenten 0..7) = ", n3[[;; 8]]];
  Print["   g^3 = 1: ", Simplify[MatrixPower[g, 3] == IdentityMatrix[16]], "; g e7 = e7: ", g . bas[7] == bas[7]];
  Print["   |[Q_*, g]|   = ", nrm[comm[Qs, g]]];
  Print["   |[Q_*, tau]| = ", nrm[comm[Qs, tau]]];
  Print["   |[Q^R, g]|   = ", nrm[comm[QR, g]], ";  |[Q^R, tau]| = ", nrm[comm[QR, tau]]];];
run["Fall n3 = e7: (e1, e2, e4)", {ev[1], ev[2], ev[4]}];
run["Fall n3 = e3: (e1, e4, e6)", {ev[1], ev[4], ev[6]}];
