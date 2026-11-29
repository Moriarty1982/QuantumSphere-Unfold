(* k482b (Gegenprobe H265): Kernphasen-Produkt des Ladungssektors exakt; Lagen des Woerterbuchs fuer alle 6 Bijektionen pi (Ort -> Kopie).
   Aufruf: wolframscript -file k482b_gegenprobe.wl > k482b_out.txt *)
T = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}};
Cm = IdentityMatrix[3] + r/Sqrt[2] (Exp[I d] T + Exp[-I d] T.T);
Print["T4: C01 C12 C20 = ", FullSimplify[Cm[[1, 2]] Cm[[2, 3]] Cm[[3, 1]]], "  (also arg = -3 delta fuer r > 0)"];
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[p_, q_] := I (E2[p, q] - E2[q, p]);
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
ipr[A_, B_] := Re[Tr[ConjugateTranspose[A].B]];
o[dd_] := Table[Cos[dd + 2 Pi k/3], {k, 0, 2}]; dlo = o[Pi/6 - x] - o[Pi/6];
JB = {jj[0, 1], jj[1, 2], jj[0, 2]}; opp = {2, 3, 1};
Do[Module[{P = Sum[dlo[[pi[[k]] + 1]] JB[[opp[[k]]]], {k, 3}], c1, c2},
   c1 = ipr[e1, P]/ipr[e1, e1]; c2 = ipr[e2, P]/ipr[e2, e2];
   Print["T1: pi = ", pi, ": Umlauf ", FullSimplify[ipr[um, P]], ", Lage (s=+1) ", N[ArcTan[c1, c2] /. x -> 0.0395773407`20, 8]/Degree, " Grad"]],
  {pi, Permutations[{0, 1, 2}]}];
