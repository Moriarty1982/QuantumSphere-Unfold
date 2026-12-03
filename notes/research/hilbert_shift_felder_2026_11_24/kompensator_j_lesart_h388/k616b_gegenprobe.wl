(* H388 k616b: Wolfram-Gegenprobe der Fälle, die J_B und J_L = L8^-1 R8 unterscheiden. Exakt/symbolisch.
   Cayley-Dickson: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)); e8 = Einheit Nr. 8 (0-basiert). C = diag(1^8,-1^8), J_B = L8.C, G = -L8/2 - R8. *)
conj[x_List] := Join[{First[x]}, -Rest[x]];
cd[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]];
n = 16; e[i_] := UnitVector[n, i + 1];
L[i_] := Transpose[Table[cd[e[i], e[k]], {k, 0, n - 1}]];
R[i_] := Transpose[Table[cd[e[k], e[i]], {k, 0, n - 1}]];
L8 = L[8]; R8 = R[8]; Id = IdentityMatrix[n];
Cm = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . Cm; JL = Inverse[L8] . R8; G = -L8/2 - R8;
CB = (Id + JB)/2; CL = (Id + JL)/2;
Print["W0 Konstruktion: L8^2+1 = ", Norm[L8 . L8 + Id, "Frobenius"], "; [L8,R8] = ", Norm[L8 . R8 - R8 . L8, "Frobenius"], "; JB^2-1 = ", Norm[JB . JB - Id, "Frobenius"], "; JL^2-1 = ", Norm[JL . JL - Id, "Frobenius"]];
Print["W1 Raenge: rank C_B = ", MatrixRank[CB], ", rank C_L = ", MatrixRank[CL], "; Spur J_B = ", Tr[JB], ", Spur J_L = ", Tr[JL]];
Print["W2 r79.1(b)/(c): J_L - (2 P_Kern - 1) = ", Norm[JL - (2 DiagonalMatrix[Table[If[i == 0 || i == 8, 1, 0], {i, 0, 15}]] - Id), "Frobenius"],
  "; J_B - (2 P_Kern - 1) = ", Norm[JB - (2 DiagonalMatrix[Table[If[i == 0 || i == 8, 1, 0], {i, 0, 15}]] - Id), "Frobenius"]];
Print["W3 r82: -G^2 - (2C + 1/4): C_L: ", Norm[-G . G - (2 CL + Id/4), "Frobenius"], "; C_B: ", Norm[-G . G - (2 CB + Id/4), "Frobenius"]];
Print["W4 Antilinearitaet {J,L8}: J_B ", Norm[JB . L8 + L8 . JB, "Frobenius"], "; J_L ", Norm[JL . L8 + L8 . JL, "Frobenius"], " | Kommutator [J,G]: J_B ", Norm[JB . G - G . JB, "Frobenius"], "; J_L ", Norm[JL . G - G . JL, "Frobenius"]];
Print["W5 Ports-Tausch i C i^-1 = A: J_B ", Norm[L8 . CB . Inverse[L8] - (Id - CB), "Frobenius"], "; J_L ", Norm[L8 . CL . Inverse[L8] - (Id - CL), "Frobenius"]];
(* Doublet, symbolisch: z = E + iB in C^3; J_B z = i conj(z); Fortsetzung J_L|Kern = Einheit *)
Es = {e1, e2, e3}; Bs = {b1, b2, b3}; z = Es + I Bs;
zB = I Conjugate[z] /. Conjugate[x_] :> x; (* alle Symbole reell *)
Assuming[Element[{e1, e2, e3, b1, b2, b3}, Reals],
 Module[{zBc, u, cr, dt, F, G2, CBk, CLk, tr1, tr2, zc, sprime, sBc},
  zBc = I (Es - I Bs); u = (Es . Es + Bs . Bs)/2;
  Print["W6 z x J_B z - 2 E x B = ", Simplify[Cross[z, zBc] - 2 Cross[Es, Bs]], "; z . J_B z - 2 i u = ", Simplify[z . zBc - 2 I u]];
  Print["W6' z x z (J_L-Fortsetzung) - 2 E x B = ", Simplify[Cross[z, z] - 2 Cross[Es, Bs]]];
  F = Transpose[{Es, Bs}]; G2 = Transpose[F] . F; CBk = {{1/2, 1/2}, {1/2, 1/2}}; CLk = IdentityMatrix[2];
  Print["W7 tr(G C_B) - (u + E.B) = ", Simplify[Tr[G2 . CBk] - (u + Es . Bs)], "; tr(G C_L) - (u + E.B) = ", Simplify[Tr[G2 . CLk] - (u + Es . Bs)]];
  zc = (F . CBk)[[All, 1]] + I (F . CBk)[[All, 2]];
  Print["W8 Re s' des Kompensator-Bildes (J_B): ", Simplify[Re[zc . zc]], " ; mit J_L-Einheit: ", Simplify[Re[z . z]]];
 ]];
(* Beltrami-Koeffizient der Kernbloecke (Basis 1, i = L8): f = alpha z + beta zbar *)
bel[M_] := Module[{a = M[[1, 1]], b = M[[1, 2]], c = M[[2, 1]], d = M[[2, 2]]}, {(a + d)/2 + I (c - b)/2, (a - d)/2 + I (c + b)/2}];
Print["W9 Beltrami (alpha, beta) C_B|Kern = ", bel[CB[[{1, 9}, {1, 9}]]], " -> |mu| = ", Abs[bel[CB[[{1, 9}, {1, 9}]]][[2]]/bel[CB[[{1, 9}, {1, 9}]]][[1]]],
  "; C_L|Kern = ", bel[CL[[{1, 9}, {1, 9}]]], " -> |mu| = ", Abs[bel[CL[[{1, 9}, {1, 9}]]][[2]]]/Abs[bel[CL[[{1, 9}, {1, 9}]]][[1]]], "; Soll b_sym^2 = 0.30186"];
