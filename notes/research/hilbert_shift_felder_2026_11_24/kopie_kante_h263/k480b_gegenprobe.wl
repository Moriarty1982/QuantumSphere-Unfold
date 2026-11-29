(* k480b (Gegenprobe H263): Woerterbuch Kopie k <-> Kante gegenueber Ort k, P = s01 Do2 j01 + s12 Do0 j12 + s02 Do1 j02; Umlauf-Anteil und Lage exakt.
   Aufruf: wolframscript -file k480b_gegenprobe.wl > k480b_out.txt *)
E2[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[p_, q_] := I (E2[p, q] - E2[q, p]);
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
ipr[A_, B_] := Re[Tr[ConjugateTranspose[A].B]];
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}]; dlo = o[Pi/6 - x] - o[Pi/6];
PW[s01_, s12_, s02_, v_] := s01 v[[3]] jj[0, 1] + s12 v[[1]] jj[1, 2] + s02 v[[2]] jj[0, 2];
Do[Module[{P = PW[s[[1]], s[[2]], s[[3]], dlo], u, c1, c2},
   u = FullSimplify[ipr[um, P]]; c1 = FullSimplify[ipr[e1, P]/ipr[e1, e1]]; c2 = FullSimplify[ipr[e2, P]/ipr[e2, e2]];
   Print["s = ", s, ": Umlauf-Anteil <U,P> = ", u, "; Lage = ", If[u === 0, FullSimplify[ArcTan[c1, c2], 0 < x < 1/10], "-"], " ; numerisch ", N[ArcTan[c1, c2] /. x -> 0.0395773407`20, 8]/Degree]],
  {s, {{1, 1, 1}, {1, -1, 1}, {-1, -1, -1}}}];
Print["Kontrolle: -Pi/6 - x/2 bei x = phi in Grad: ", N[(-Pi/6 - x/2) /. x -> 0.0395773407`20, 8]/Degree];
