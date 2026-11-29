(* k471b (Gegenprobe H254): K2-Term am Spinorfeld der drei Kopien, exakt.
   Eigener Aufbau (Cayley-Dickson in WL, Konvention wie k464: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))), unabhaengig von k471.
   Aufruf: wolframscript -file k471b_gegenprobe.wl > k471b_out.txt *)
cj[v_] := Prepend[-Rest[v], First[v]];
mu[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mu[a, c] - mu[cj[d], b], mu[d, a] + mu[b, cj[c]]]]];
ee[i_] := UnitVector[16, i + 1];
uu[t_, p_] := Join[{0}, Cos[t] p, {0}, Sin[t] p];
kern[v_] := v[[1]] + I v[[9]];
cm[x_, y_] := mu[x, y] - mu[y, x];
Lm[x_] := Transpose[Table[mu[x, ee[k]], {k, 0, 15}]]; Rm[x_] := Transpose[Table[mu[ee[k], x], {k, 0, 15}]];
kap = (ee[0] + ee[8])/Sqrt[2];
psi[d_, p_] := kap + uu[-d, p];
W[p_] := Table[uu[2 Pi k/3, p], {k, 0, 2}];

(* exakt mit p = e1 (Richtungsunabhaengigkeit unten numerisch) *)
p1 = UnitVector[7, 1];
Ps = psi[d, p1]; Am = Transpose[Lm[Ps] - Rm[Ps]].(Lm[Ps] - Rm[Ps]);
o[k_] := Cos[d + 2 Pi k/3]; oh[k_] := Sin[d + 2 Pi k/3];
Print["N1 Jordan-Kern - o_k:            ", FullSimplify[Table[kern[-(mu[Ps, W[p1][[k]]] + mu[W[p1][[k]], Ps])/2] - o[k - 1], {k, 3}]]];
Print["N2 Kommutator-Kern + i oh_k:     ", FullSimplify[Table[kern[cm[Ps, W[p1][[k]]]/2] + I oh[k - 1], {k, 3}]]];
Print["N3 <e8, A w_k> + 4 b o_k (b=1/sqrt2): ", FullSimplify[Table[ee[8].Am.W[p1][[k]] + 4/Sqrt[2] o[k - 1], {k, 3}]]];
Print["N4 K2(Psi,w_k) - (4b^2 + 4(1-o_k^2)): ", FullSimplify[Table[Total[cm[Ps, W[p1][[k]]]^2] - (2 + 4 (1 - o[k - 1]^2)), {k, 3}]]];
Print["N5 Sektor-Sektor: K2(Psi(d1),Psi(d2)) = ", FullSimplify[Total[cm[psi[d1, p1], psi[d2, p1]]^2]]];

(* Kanten und G_anti in der Ortsbasis *)
E2[i_, j_] := Normal[SparseArray[{{i, j} -> 1}, {3, 3}]];
jj[a_, b_] := I (E2[a, b] - E2[b, a]);
K2m = I (-E2[1, 2] + E2[2, 1] + E2[2, 3] - E2[3, 2])/Sqrt[2]; Kp = I (E2[1, 2] - E2[2, 1] + E2[2, 3] - E2[3, 2])/Sqrt[2]; K1 = I (E2[1, 3] - E2[3, 1]);
nrm[A_] := Sqrt[Re[Tr[ConjugateTranspose[A].A]]]; ip[A_, B_] := ComplexExpand[Re[Tr[ConjugateTranspose[A].B]]];
e1 = K2m/nrm[K2m]; e2 = (1/Sqrt[3]) Kp/nrm[Kp] - Sqrt[2/3] K1/nrm[K1];
Print["R1 e1 - (-j01 + j12)/2: ", Max[Abs[e1 - (-jj[1, 2] + jj[2, 3])/2]], ";  e2 - (j01 + j12 - 2 j02)/(2 sqrt3): ", Simplify[Max[Abs[e2 - (jj[1, 2] + jj[2, 3] - 2 jj[1, 3])/(2 Sqrt[3])]]]];
um = jj[1, 2] + jj[2, 3] + jj[1, 3];
Print["R2 <U,e1>, <U,e2>: ", {ip[um, e1], ip[um, e2]}];
edge = <|1 -> {1, 3}, 2 -> {1, 2}, 0 -> {2, 3}|>;     (* Kopie k -> Kante, Gegenueber-Regel (Indizes 1-basiert) *)
place[zs_] := Sum[With[{ij = edge[k]}, zs[[k + 1]] E2 @@ ij + Conjugate[zs[[k + 1]]] E2 @@ Reverse[ij]], {k, 0, 2}];
ang[P_] := {ArcTan[ip[e1, P], ip[e2, P]], Sqrt[ip[e1, P]^2 + ip[e2, P]^2]};

(* Kandidaten als Funktionen von delta (Kernanteile aus N1-N3, nicht neu eingesetzt: direkt aus dem Produkt) *)
zW2[dd_] := Table[I (ee[8].Am.W[p1][[k]])/(4/Sqrt[2]) Sqrt[2], {k, 3}] /. d -> dd;
zW1[dd_] := Table[kern[cm[Ps, W[p1][[k]]]/2] Sqrt[2], {k, 3}] /. d -> dd;
xx = 0.0395773407`30;
dnu = Pi/6 - xx;
res = {};
Do[{nm, zs} = c; {a, k} = ang[place[zs]]; AppendTo[res, {nm, N[a/Degree, 12], N[k, 12]}],
  {c, {{"W2", zW2[dnu]}, {"W1", zW1[dnu]}, {"W2D", zW2[dnu] - zW2[Pi/6]}}}];
Print["B: Kandidat, a_W (Grad), kappa_W"]; Print[TableForm[res]];
Print["   Soll von Hand: W2 = -150 + delta_nu = ", N[-150 + dnu/Degree, 12], ";  W1 = 150 - x = ", N[150 - xx/Degree, 12], " (gegenueber -30 - x = ", N[-30 - xx/Degree, 12], ");  W2D = 150 - x/2 = ", N[150 - xx/2/Degree, 12]];
(* symbolisch in x *)
{aS, kS} = ang[place[zW2[Pi/6 - y] - zW2[Pi/6]]];
Print["   W2D symbolisch: kappa_W(x) = ", FullSimplify[kS, 0 < y < 1/10], ";  tan(a_W) = ", FullSimplify[ComplexExpand[ip[e2, place[zW2[Pi/6 - y] - zW2[Pi/6]]]/ip[e1, place[zW2[Pi/6 - y] - zW2[Pi/6]]]], 0 < y < 1/10],
  ";  tan(150 - y/2) = ", FullSimplify[Tan[5 Pi/6 - y/2]]];
kiii[a_] := Tan[y] Sqrt[2]/Cos[a];
Print["   C: kappa_W2D / kappa_iii(-30 - x/2): Reihe ", Series[FullSimplify[kS/kiii[-Pi/6 - y/2], 0 < y < 1/10], {y, 0, 2}] // Normal // Simplify,
  "; bei x = phi: ", N[(kS/kiii[-Pi/6 - y/2]) /. y -> xx, 10]];
Print["   W1/W2 Betrag: ", FullSimplify[ang[place[zW1[d]]][[2]]], ", ", FullSimplify[ang[place[zW2[d]]][[2]]], " (Ordnung 1, unabhaengig von delta)"];

(* Richtungsunabhaengigkeit: zweite Richtung p *)
p2 = Normalize[{1, 2, 0, 0, -1, 0, 3}];
Ps2 = psi[dnu, p2]; Am2 = Transpose[Lm[Ps2] - Rm[Ps2]].(Lm[Ps2] - Rm[Ps2]);
z2 = Table[I (ee[8].Am2.W[p2][[k]])/(4/Sqrt[2]) Sqrt[2], {k, 3}];
Print["B2: W2 mit p2: a_W = ", N[ang[place[z2]][[1]]/Degree, 12], ";  Abweichung zu p = e1: ", N[Max[Abs[z2 - zW2[dnu]]], 3]];
Print["Ende k471b."];
